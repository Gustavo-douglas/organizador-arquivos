# Organizador Inteligente de Arquivos 🗂️

Ferramenta de linha de comando (CLI) em Python que lista, classifica e organiza arquivos por tipo — imagens, documentos, áudios e outros.

Projeto 1 do meu bootcamp prático de Python: aprender programando algo real, com código versionado desde o primeiro dia.

## O que faz

- Organiza arquivos em pastas por categoria: Imagens, Documentos, Audios, Codigo e Outros
- Gera um `relatorio.csv` com os arquivos movidos e suas categorias
- Não sobrescreve arquivos existentes: se o destino já existir, o arquivo é pulado

## Como usar

Requer Python 3.10+.

Simule antes para ver o plano, sem mover nada:

```bash
python organizador.py --pasta caminho/da/pasta --simular
```

Depois, organize de verdade:

```bash
python organizador.py --pasta caminho/da/pasta
```

Sem `--pasta`, organiza a pasta atual; `--simular` mostra o plano sem mover nada.

## Tecnologias

Python 3 · pathlib · argparse · CSV

## Status

✅ Projeto concluído:

- [x] Fundamentos: variáveis, tipos, condicionais e loops
- [x] Classificação de arquivos por extensão
- [x] Listagem de pastas com `pathlib`
- [x] Organização em categorias com dicionários
- [x] Relatório em CSV
- [x] Modo seguro (dry-run) antes de mover arquivos
- [x] Interface com `argparse`
