<div align="center">
  <img src="demo.gif" width="880" alt="Demonstração do fluxo de organização no ARA 423">
  <br>
  <img src="app/static/ara-423-logo.png" width="500" alt="Logo ARA 423">
  <h1>ARA 423 — Organizador de Documentos</h1>
  <p><strong>Organize documentos pelo conteúdo.</strong> O ARA 423 analisa documentos localmente e sugere nomes e pastas temáticas para você revisar antes de organizar.</p>
  <p>
    <img src="https://img.shields.io/badge/status-v1.0.0-9b7bea?style=for-the-badge" alt="Versão 1.0.0">
    <img src="https://img.shields.io/badge/Python-3.10%2B-8de5ca?style=for-the-badge&logo=python&logoColor=111" alt="Python 3.10 ou superior">
    <img src="https://img.shields.io/badge/processamento-local-344a42?style=for-the-badge" alt="Processamento local">
    <img src="https://img.shields.io/badge/licença-MIT-333746?style=for-the-badge" alt="Licença MIT">
  </p>
</div>

---

## Como rodar

Requer Python 3.10 ou superior. A única dependência é o `pypdf`
(para extrair texto de PDFs), declarada em `requirements.txt`.

```bash
git clone https://github.com/allyxzs/ara423.git
cd ara423
python3 -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Depois abra <http://127.0.0.1:4230> no navegador, informe o caminho de
uma pasta, revise os nomes e temas sugeridos e confirme quais arquivos
deseja organizar.

O servidor escuta em `127.0.0.1:4230` por padrão. Para mudar, use as
variáveis de ambiente `ARA_HOST` e `ARA_PORT`:

```bash
ARA_PORT=8080 python run.py
```

## O que ele faz

- Analisa arquivos PDF, TXT, Markdown, CSV, HTML e JSON da pasta escolhida.
- Classifica cada documento em Finanças, Trabalho, Estudos, Saúde,
  Pessoal ou Tecnologia (ou “Sem categoria”), por regras locais de
  palavras-chave.
- Propõe um nome a partir do título ou das palavras do conteúdo e mostra
  um trecho do texto para ajudar na revisão.
- Permite editar nomes e temas e selecionar os arquivos antes de movê-los.
- Ao confirmar, move os selecionados para subpastas temáticas dentro da
  pasta escolhida; conflitos de nome recebem um sufixo numérico
  (`conta-2.txt`) em vez de sobrescrever arquivos existentes.

<div align="center">
  <img src="screenshot-suggestions.svg" width="880" alt="Prévia da lista de documentos e sugestões de nomes e temas">
</div>

![Termos de classificação por tema](assets/grafico.svg)

## Formatos aceitos

| Formato | Observação |
| --- | --- |
| PDF | Extrai texto de PDFs pesquisáveis (até 80 páginas). PDF escaneado como imagem não tem OCR. |
| TXT e Markdown | Lê arquivos de texto simples (`.txt`, `.md`, `.markdown`). |
| CSV | Lê cabeçalhos e linhas da tabela. |
| HTML | Usa o texto da página, removendo tags, scripts e estilos (`.html`, `.htm`). |
| JSON | Formata o conteúdo para análise. |

Arquivos acima de 30 MB não são analisados.

## Privacidade

Tudo roda na sua máquina: o servidor escuta apenas em `127.0.0.1` por
padrão, nenhum documento é enviado a serviços externos e a classificação
usa somente regras locais. O programa só acessa a pasta que você
informar, e só move arquivos depois da sua confirmação na tela. Se você
alterar `ARA_HOST` para expor o servidor na rede, quem alcançar esse
endereço poderá analisar e mover arquivos das pastas informadas — faça
isso apenas em rede confiável.

## API local

| Rota | Método | Descrição |
| --- | --- | --- |
| `/` | GET | Interface web (`app/templates/index.html`) |
| `/static/...` | GET | CSS, JavaScript, favicon e logo de `app/static/` |
| `/api/scan` | POST | `{"folder": "..."}` → lista de documentos com tema e nome sugeridos |
| `/api/organize` | POST | `{"folder": "...", "selections": [...]}` → move os selecionados |

## Testes

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

A suíte sobe o servidor numa porta efêmera de `127.0.0.1`, confere a
página inicial e os arquivos estáticos, analisa uma pasta de exemplo
pela API e pelo organizador, e verifica a movimentação com resolução de
conflito de nome. O CI (`.github/workflows/ci.yml`) roda os mesmos
testes em `ubuntu-24.04` a cada push e pull request.

## Estrutura do repositório

```text
.
├── run.py                          # ponto de entrada: from app.server import main
├── requirements.txt                # pypdf>=4.2,<6.0
├── app/
│   ├── __init__.py
│   ├── organizer.py                # extração, classificação e movimentação
│   ├── server.py                   # servidor HTTP local (127.0.0.1:4230)
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/app.css
│       ├── js/app.js
│       ├── favicon.svg
│       └── ara-423-logo.png
├── tests/
│   └── test_ara423.py
├── assets/
│   └── grafico.svg
├── demo.gif                        # demonstração no topo deste README
├── screenshot-suggestions.svg      # prévia das sugestões
├── CHANGELOG.md
├── LICENSE
├── .gitattributes
├── .gitignore
└── .github/workflows/ci.yml
```

## Limitações

- A classificação é por palavras-chave locais: documentos curtos ou com
  vários assuntos podem cair no tema errado. Revise as sugestões antes
  de aplicá-las.
- Só os arquivos do primeiro nível da pasta são analisados; subpastas
  não são varridas.
- PDFs escaneados como imagem não têm OCR e aparecem sem texto útil.
- Organizar **move** os arquivos (não copia) e não há desfazer na
  interface — confira a seleção antes de confirmar.
- A interface carrega as fontes DM Sans e Manrope do Google Fonts
  (`@import` em `app/static/css/app.css`); sem internet, ela usa as
  fontes do sistema. Nenhum documento sai da máquina por causa disso.

## Créditos

Desenvolvido por [allyxzs](https://github.com/allyxzs).

## Licença

Este projeto está sob a licença [MIT](LICENSE).
