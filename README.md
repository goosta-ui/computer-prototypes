# Computer Prototypes

Repositório que organiza, hospeda e documenta protótipos gerados pelo Perplexity Computer.

## Estrutura

- `prototypes/<slug>/`: cada protótipo em sua pasta, com `index.html` e `meta.json`
- `learnings/`: aprendizados e resumos das respostas, um arquivo `.md` por tema
- `templates/`: modelos de `meta.json` e de aprendizado
- `scripts/new_entry.py`: cria a estrutura de um novo protótipo e do resumo
- `scripts/build_site.py`: gera o site (galeria + aprendizados) na pasta `site/`
- `.github/workflows/deploy.yml`: a cada push na `main`, gera o site e publica no GitHub Pages

## Fluxo

1. Peça o protótipo ao Computer e baixe os arquivos.
2. `python scripts/new_entry.py "Nome do protótipo" --tags branding,motion`
3. Coloque os arquivos em `prototypes/<slug>/` e preencha o resumo em `learnings/`.
4. `git push`. O workflow publica a galeria e o índice de aprendizados.

## Ativar o Pages

Settings > Pages > Source: GitHub Actions. Em repositório privado, Pages exige plano pago.
