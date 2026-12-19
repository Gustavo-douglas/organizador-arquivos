from pathlib import Path

categorias = {
    ".jpg":"Imagens",
    ".png":"Imagens", 
    ".pdf":"Documentos",
    ".mp3":"Audios",
    ".py": "Codigo"
      }

pasta = Path(".")


for arquivo in pasta.iterdir():
    categoria = categorias.get(arquivo.suffix, "Outros")
    print(f"{arquivo.name} -> {categoria}")
