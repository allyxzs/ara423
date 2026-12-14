# Changelog

## 2026-12-14 — Correção da estrutura e padronização

- Restaurada a estrutura que o código já esperava: o pacote `app/` passa a
  conter `__init__.py`, `organizer.py` e `server.py`, a interface fica em
  `app/templates/index.html` e os arquivos estáticos em `app/static/`
  (`css/app.css`, `js/app.js`, `favicon.svg` e `ara-423-logo.png`).
  Com isso, `python run.py` volta a subir o servidor em
  `http://127.0.0.1:4230` — antes, `run.py` importava `app.server`, mas
  não havia pacote `app/` no repositório publicado.
- `demo.gif` e `screenshot-suggestions.svg` permanecem na raiz, como
  imagens de apresentação do README.
- README reescrito em pt-BR, com GIF no topo, comandos reais de
  instalação e execução, privacidade, testes, estrutura e limitações.
- LICENSE completada para o texto integral da MIT
  (Copyright (c) 2026 allyxzs).
- Adicionados `.gitattributes` (Python), `.gitignore`,
  `assets/grafico.svg`, testes em `tests/` e CI em
  `.github/workflows/ci.yml` (ubuntu-24.04, instala o `pypdf` de
  `requirements.txt` e roda a suíte).
