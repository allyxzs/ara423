"""Testes do ARA 423: servidor local, análise de pasta e organização."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

from app.organizer import organize, scan_folder
from app.server import Handler


class ServidorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def _get(self, path):
        with urllib.request.urlopen(
            f"http://127.0.0.1:{self.port}{path}", timeout=5
        ) as resp:
            return resp.status, resp.read()

    def test_pagina_inicial(self):
        status, body = self._get("/")
        self.assertEqual(status, 200)
        texto = body.decode("utf-8")
        self.assertIn("ARA 423", texto)
        self.assertIn("/static/css/app.css", texto)
        self.assertIn("/static/js/app.js", texto)

    def test_arquivos_estaticos(self):
        for path in (
            "/static/css/app.css",
            "/static/js/app.js",
            "/static/favicon.svg",
            "/static/ara-423-logo.png",
        ):
            with self.subTest(path=path):
                status, body = self._get(path)
                self.assertEqual(status, 200)
                self.assertTrue(body)

    def test_scan_via_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "conta.txt").write_text(
                "Fatura do banco\nboleto de pagamento da fatura\n",
                encoding="utf-8",
            )
            payload = json.dumps({"folder": tmp}).encode("utf-8")
            req = urllib.request.Request(
                f"http://127.0.0.1:{self.port}/api/scan",
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=5) as resp:
                self.assertEqual(resp.status, 200)
                data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["count"], 1)
            self.assertEqual(data["items"][0]["theme"], "Finanças")


class OrganizadorTest(unittest.TestCase):
    def test_analise_de_exemplo(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "boleto.txt").write_text(
                "Fatura mensal\nboleto e pagamento no banco via pix\n",
                encoding="utf-8",
            )
            (raiz / "aula.md").write_text(
                "# Resumo da aula\ncurso e estudo para a prova da universidade\n",
                encoding="utf-8",
            )
            (raiz / "foto.png").write_bytes(b"\x89PNG")  # formato não suportado

            resultado = scan_folder(tmp)
            self.assertEqual(resultado["count"], 2)
            por_nome = {item["name"]: item for item in resultado["items"]}
            self.assertEqual(por_nome["boleto.txt"]["theme"], "Finanças")
            self.assertEqual(por_nome["boleto.txt"]["suggested_folder"], "Finanças")
            self.assertTrue(por_nome["boleto.txt"]["suggested_name"].endswith(".txt"))
            self.assertEqual(por_nome["aula.md"]["theme"], "Estudos")

    def test_pasta_inexistente(self):
        with self.assertRaises(ValueError):
            scan_folder("/pasta/que/nao/existe-ara423")

    def test_organizar_move_e_resolve_conflito(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            origem = raiz / "conta.txt"
            origem.write_text("fatura boleto pagamento banco\n", encoding="utf-8")
            # A pasta temática é o slug do tema: minúsculas, com acento.
            destino_dir = raiz / "finanças"
            destino_dir.mkdir()
            (destino_dir / "conta.txt").write_text("já existia\n", encoding="utf-8")

            resultado = organize(
                tmp,
                [
                    {
                        "id": str(origem),
                        "name": "conta.txt",
                        "new_name": "conta.txt",
                        "folder": "Finanças",
                    }
                ],
            )
            self.assertEqual(resultado["organized"], 1)
            self.assertEqual(resultado["results"][0]["status"], "moved")
            # Conflito de nome ganha sufixo numérico, sem apagar o existente.
            self.assertTrue((destino_dir / "conta-2.txt").is_file())
            self.assertEqual(
                (destino_dir / "conta.txt").read_text(encoding="utf-8"), "já existia\n"
            )
            self.assertFalse(origem.exists())


if __name__ == "__main__":
    unittest.main()
