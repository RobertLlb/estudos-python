Dia 7: vitrine. Vamos transformar seu README na página que conta sua história para quem visitar o repositório.

Abre o README.md no VS Code, apaga o conteúdo atual e cola isto:

markdown
# Estudos de Python — rumo a Engenheiro de IA

Repositório de estudos práticos de Python, construindo um projeto por dia.
Objetivo: migrar para tecnologia e atuar com IA aplicada e automação,
unindo experiência industrial com desenvolvimento de software.

## Projetos

| Arquivo | O que faz | Conceitos |
|---|---|---|
| `main.py` | Primeiro script, com registro de meta | input, print, f-strings |
| `orcamento.py` | Calculadora de orçamento mensal | float, contas, if/elif/else |
| `tarefas.py` | Lista de tarefas que salva em arquivo | listas, while, funções, try/except |
| `relatorio.py` | Relatório de gastos a partir de CSV | csv, dicionários, ordenação |
| `cotacao.py` | Cotações de moedas via API pública | requests, JSON, tratamento de erro |

## Como rodar

```bash
pip install -r requirements.txt
python tarefas.py

Progresso
 - Semana 1: Python essencial, Git/GitHub, arquivos, CSV e primeira API
 - Semana 2: aprofundar Python e começar banco de dados
 - Mês 2: IA aplicada com APIs de modelos de linguagem

O `#` é título, `##` é subtítulo, a tabela usa `|` para separar colunas e `- [x]` é caixinha marcada. O GitHub transforma isso numa página bonita automaticamente.

Salva, publica e me manda o resultado:


git add .
git commit -m "Dia 7: README como vitrine da Semana 1"
git push