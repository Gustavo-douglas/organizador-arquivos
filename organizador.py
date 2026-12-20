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


for arquivo in pasta.iterdir():
    categoria = classificar(arquivo)
    print(f"{arquivo.name} -> {categoria}")
