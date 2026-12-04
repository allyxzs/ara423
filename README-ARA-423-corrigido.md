<div align="center">
  <img src="ara-423-logo.png" width="500" alt="Logo ARA 423">
  <h1>Organize documentos pelo conteúdo.</h1>
  <p>O ARA 423 analisa documentos localmente e sugere nomes e pastas temáticas para você revisar antes de organizar.</p>
  <p>
    <img src="https://img.shields.io/badge/status-v1.0.0-9b7bea?style=for-the-badge" alt="Versão 1.0.0">
    <img src="https://img.shields.io/badge/Python-3.10%2B-8de5ca?style=for-the-badge&logo=python&logoColor=111" alt="Python 3.10 ou superior">
    <img src="https://img.shields.io/badge/processamento-local-344a42?style=for-the-badge" alt="Processamento local">
    <img src="https://img.shields.io/badge/licença-MIT-333746?style=for-the-badge" alt="Licença MIT">
  </p>
</div>

---

## Veja o fluxo

Escolha uma pasta, revise os nomes e temas sugeridos e confirme quais arquivos deseja organizar.

<div align="center">
  <img src="demo.gif" width="880" alt="Demonstração do fluxo de organização no ARA 423">
</div>

### Sugestões de organização

![Prévia da lista de documentos e sugestões de nomes e temas](screenshot-suggestions.svg)

## Recursos

- Analisa arquivos PDF, TXT, Markdown, CSV, HTML e JSON.
- Sugere categorias como Estudos, Trabalho, Finanças, Saúde, Tecnologia e Pessoal.
- Propõe nomes a partir de títulos e palavras encontradas no conteúdo.
- Mostra um trecho do texto para ajudar na revisão.
- Permite editar nomes e temas e selecionar os arquivos antes de movê-los.
- Processa os documentos localmente, sem enviá-los a serviços externos.

A classificação usa regras locais e palavras-chave. Revise as sugestões antes de aplicá-las, principalmente em documentos curtos ou com vários assuntos.

## Formatos aceitos

| Formato | Observação |
| --- | --- |
| PDF | Extrai texto de PDFs pesquisáveis. PDF escaneado como imagem não tem OCR. |
| TXT e Markdown | Lê arquivos de texto simples. |
| CSV | Lê cabeçalhos e linhas da tabela. |
| HTML | Usa o texto da página, removendo tags, scripts e estilos. |
| JSON | Formata o conteúdo para análise. |

Arquivos acima de 30 MB não são analisados. A extração de PDF usa `pypdf`.

## Privacidade

O servidor foi configurado para escutar em `127.0.0.1` por padrão. A análise ocorre na máquina em que o programa está rodando. Ao confirmar a organização, os arquivos selecionados são movidos para subpastas temáticas dentro da pasta escolhida. Conflitos de nome recebem um sufixo numérico para preservar os arquivos existentes.

## Estrutura atual do repositório

```text
.
├── README.md
├── LICENSE
├── __init__.py
├── organizer.py
├── server.py
├── run.py
├── index.html
├── app.css
├── app.js
├── favicon.svg
├── ara-423-logo.png
├── demo.gif
├── screenshot-suggestions.svg
└── requirements.txt
```

## Observação sobre a execução

A estrutura publicada atualmente não corresponde aos caminhos usados pelo servidor: `run.py` importa `app.server`, e `server.py` procura a interface em `app/templates/` e `app/static/`. Esses diretórios não aparecem na raiz atual do repositório. Por isso, os comandos de inicialização não são documentados aqui como se funcionassem; é preciso restaurar essa estrutura ou ajustar os caminhos do código antes de executar o projeto.

## Créditos

Desenvolvido por [allyxzs](https://github.com/allyxzs).

## Licença

Este projeto está sob a licença [MIT](LICENSE).
