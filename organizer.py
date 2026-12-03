from __future__ import annotations

import csv
import html
import json
import re
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

SUPPORTED = {".pdf", ".txt", ".md", ".markdown", ".csv", ".html", ".htm", ".json"}
MAX_BYTES = 30 * 1024 * 1024

THEMES = {
    "Finanças": ["fatura", "boleto", "nota fiscal", "pagamento", "orçamento", "orcamento", "imposto", "banco", "pix", "receita", "despesa", "invoice"],
    "Trabalho": ["projeto", "reunião", "reuniao", "cliente", "relatório", "relatorio", "contrato", "empresa", "trabalho", "equipe", "prazo"],
    "Estudos": ["aula", "curso", "estudo", "prova", "resumo", "capítulo", "capitulo", "universidade", "escola", "pesquisa", "exercício", "exercicio"],
    "Saúde": ["consulta", "exame", "saúde", "saude", "médico", "medico", "receita médica", "tratamento", "clínica", "clinica", "vacina"],
    "Pessoal": ["pessoal", "família", "familia", "viagem", "casa", "documento", "anotação", "anotacao", "ideia", "lembrete"],
    "Tecnologia": ["software", "código", "codigo", "api", "servidor", "programação", "programacao", "computador", "dados", "sistema", "github"],
}
STOP = set("a o os as um uma uns umas de da do das dos em no na nos nas por para com sem sobre e ou que se ao aos à às é foi ser ter tem este esta isso como mais muito sua seu seus suas entre após antes durante arquivo documento texto pdf txt md csv html json conteúdo conteudo página pagina".split())


def _extract(path: Path) -> str:
    ext = path.suffix.lower()
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("Arquivo excede o limite de 30 MB")
    if ext == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise ValueError("Para ler PDFs, instale as dependências com: pip install -r requirements.txt") from exc
        reader = PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages[:80])[:120_000]
    raw = path.read_text(encoding="utf-8", errors="replace")
    if ext in {".html", ".htm"}:
        raw = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", raw)
        raw = re.sub(r"(?s)<[^>]+>", " ", raw)
        raw = html.unescape(raw)
    elif ext == ".csv":
        try:
            rows = list(csv.reader(raw.splitlines()))[:500]
            raw = "\n".join(" ".join(row) for row in rows)
        except csv.Error:
            pass
    elif ext == ".json":
        try:
            raw = json.dumps(json.loads(raw), ensure_ascii=False, indent=1)
        except json.JSONDecodeError:
            pass
    return raw[:120_000]


def _slug(text: str, max_len: int = 64) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[\s_-]+", "-", text).strip("-")
    return (text[:max_len].rstrip("-") or "documento")


def _classify(text: str, filename: str) -> tuple[str, list[str]]:
    combined = f"{filename} {text[:12000]}".lower()
    scores = {theme: sum(combined.count(term) for term in terms) for theme, terms in THEMES.items()}
    theme, score = max(scores.items(), key=lambda item: item[1])
    if score == 0:
        theme = "Sem categoria"
    words = re.findall(r"[\wÀ-ÿ]{4,}", text.lower())
    keywords = [w for w, _ in Counter(w for w in words if w not in STOP and not w.isdigit()).most_common(3)]
    return theme, keywords


def _suggest_name(text: str, path: Path, keywords: list[str]) -> str:
    # Use a clear first line when it looks like a heading; otherwise derive a short title from content.
    lines = [re.sub(r"^[#*\s\-]+", "", line).strip() for line in text.splitlines() if line.strip()]
    title = next((line for line in lines[:8] if len(line) >= 5 and len(line) <= 90), "")
    if title and not title.lower().startswith(("http", "www.")):
        stem = _slug(title, 58)
    elif keywords:
        stem = _slug(" ".join(keywords[:3]), 58)
    else:
        stem = _slug(path.stem, 58)
    return f"{stem}{path.suffix.lower()}"


def scan_folder(folder: str) -> dict[str, Any]:
    root = Path(folder).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError("Escolha uma pasta existente.")
    items = []
    skipped = 0
    for path in sorted(root.iterdir(), key=lambda p: p.name.lower()):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED:
            continue
        try:
            text = _extract(path)
            theme, keywords = _classify(text, path.name)
            name = _suggest_name(text, path, keywords)
            items.append({"id": str(path), "name": path.name, "size": path.stat().st_size, "extension": path.suffix.lower(), "theme": theme, "keywords": keywords, "suggested_name": name, "suggested_folder": theme, "preview": re.sub(r"\s+", " ", text).strip()[:220]})
        except (OSError, ValueError) as exc:
            skipped += 1
            items.append({"id": str(path), "name": path.name, "size": path.stat().st_size if path.exists() else 0, "extension": path.suffix.lower(), "theme": "Não foi possível ler", "keywords": [], "suggested_name": path.name, "suggested_folder": "", "preview": str(exc), "error": True})
    return {"folder": str(root), "items": items, "count": len(items), "skipped": skipped}


def organize(folder: str, selections: list[dict[str, str]]) -> dict[str, Any]:
    root = Path(folder).expanduser().resolve()
    if not root.is_dir():
        raise ValueError("A pasta selecionada não existe mais.")
    results = []
    for entry in selections:
        source = Path(entry.get("id", "")).resolve()
        if source.parent != root or not source.is_file() or source.suffix.lower() not in SUPPORTED:
            raise ValueError("Um dos arquivos selecionados não pertence à pasta analisada.")
        filename = Path(entry.get("name", source.name)).name
        folder_name = _slug(entry.get("folder", "").replace("/", " "), 48)
        if not folder_name or folder_name == "documento":
            folder_name = "Sem categoria"
        dest_dir = root / folder_name
        dest_dir.mkdir(exist_ok=True)
        requested = Path(entry.get("new_name", source.name)).name.strip()
        if not requested or Path(requested).suffix.lower() != source.suffix.lower():
            requested = source.name
        requested = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", requested).strip(" .") or source.name
        dest = dest_dir / requested
        base, ext, index = dest.stem, dest.suffix, 2
        while dest.exists() and dest.resolve() != source:
            dest = dest_dir / f"{base}-{index}{ext}"
            index += 1
        if dest.resolve() == source:
            results.append({"from": source.name, "to": str(dest.relative_to(root)), "status": "unchanged"})
            continue
        shutil.move(str(source), str(dest))
        results.append({"from": filename, "to": str(dest.relative_to(root)), "status": "moved"})
    return {"organized": len(results), "results": results}
