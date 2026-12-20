from pathlib import Path

categorias = {
    ".jpg":"Imagens",
    ".png":"Imagens", 
    ".pdf":"Documentos",
    ".mp3":"Audios",
    ".py": "Codigo"
      }


def classificar(arquivo):
    return categorias.get(arquivo.suffix, "Outros")


pasta = Path(".")

with open("relatorio.csv", "w") as arquivos_saida:
        arquivos_saida.write("arquivo,categoria\n")
        for arquivo in pasta.iterdir():
             categoria = classificar(arquivo)
             arquivos_saida.write(f"{arquivo.name},{categoria}\n")
             print(f"{arquivo.name} -> {categoria}")
