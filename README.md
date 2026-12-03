<div align="center">
  <img src="assets/ara-423-logo.png" width="500" alt="ARA 423">
  <h1>Organize arquivos pelo que eles dizem.</h1>
  <p>Um organizador local que lê documentos, identifica assuntos e propõe nomes e pastas temáticas — com você no controle antes de cada mudança.</p>
  <p>
    <img src="https://img.shields.io/badge/status-v1.0.0-9b7bea?style=for-the-badge" alt="Versão 1.0.0">
    <img src="https://img.shields.io/badge/python-3.10%2B-8de5ca?style=for-the-badge&logo=python&logoColor=111" alt="Python 3.10+">
    <img src="https://img.shields.io/badge/privacidade-local-344a42?style=for-the-badge" alt="Processamento local">
    <img src="https://img.shields.io/badge/license-MIT-333746?style=for-the-badge" alt="Licença MIT">
  </p>
</div>

---

## Uma pasta mais clara, em poucos passos

O ARA 423 transforma uma pasta cheia de arquivos em uma organização que faz sentido pelo conteúdo. Ele identifica temas, sugere nomes legíveis e prepara uma prévia para você revisar antes de organizar.

<div align="center">
  <img src="docs/demo.gif" width="880" alt="Demonstração da análise e revisão de documentos no ARA 423">
</div>

### Prévia das sugestões

![Tela de revisão com arquivos, nomes e temas sugeridos](docs/screenshot-suggestions.svg)

## O que ele faz

- **Entende o conteúdo:** lê PDFs com texto, arquivos TXT e Markdown, CSV, HTML e JSON.
- **Sugere temas:** agrupa documentos em categorias como Estudos, Trabalho, Finanças, Saúde, Tecnologia e Pessoal.
- **Propõe nomes melhores:** aproveita títulos e palavras recorrentes no próprio texto.
- **Mostra uma prévia:** exibe trecho do conteúdo, tema, tamanho e nome proposto.
- **Deixa você decidir:** edite sugestões, desmarque arquivos e confirme quando estiver pronto.
- **Trabalha localmente:** documentos não são enviados para serviços externos.

> A classificação é feita por regras locais e palavras-chave. Revise as sugestões antes de aplicar, especialmente em documentos curtos ou com mais de um assunto.

## Formatos aceitos

| Formato | Leitura |
| --- | --- |
| PDF | Extrai texto de PDFs pesquisáveis; arquivos digitalizados como imagem precisam de OCR externo. |
| TXT, MD | Texto simples e Markdown. |
| CSV | Cabeçalhos e conteúdo das linhas. |
| HTML | Texto da página, sem scripts e estilos. |
| JSON | Conteúdo formatado para leitura. |

## Comece a usar

Requer Python 3.10 ou mais recente. No terminal, dentro da pasta do projeto:

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale as dependências:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
python run.py
```

Abra `http://127.0.0.1:4230` no navegador. Informe o caminho da pasta que deseja analisar. Depois de revisar as sugestões, escolha **Organizar selecionados** para mover os arquivos para subpastas temáticas.

## Privacidade e segurança

O servidor escuta apenas em `127.0.0.1` por padrão e não usa banco de dados, conta ou serviço de IA. A organização cria subpastas na pasta escolhida e move apenas os arquivos selecionados após confirmação. Se já existir um arquivo com o mesmo nome, um sufixo numérico é adicionado para preservar ambos.

O projeto limita a leitura a arquivos de até 30 MB. PDFs são analisados localmente pelo `pypdf`; a extração pode não funcionar em documentos protegidos ou escaneados.

## Estrutura

```text
app/
├── organizer.py       # Extração, classificação e organização local
├── server.py          # Servidor HTTP local e API
├── static/             # Interface, estilos e ícone
└── templates/          # Tela principal
assets/                 # Identidade visual ARA 423
docs/                   # Prévia e demonstração
run.py
requirements.txt
```

## Feito por

**[allyxzs](https://github.com/allyxzs)** · ARA 423

## Licença

Distribuído sob a licença [MIT](LICENSE).
