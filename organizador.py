from pathlib import Path

pasta = Path(".")

for arquivo in pasta.iterdir():
    if arquivo.suffix == ".jpg" or arquivo.suffix == ".png":
        categoria = "Imagens"
    elif arquivo.suffix == ".pdf":
        categoria = "Documentos"
    elif arquivo.suffix == ".mp3":
        categoria = "Audios"
    else:
        categoria = "Outros"
    print(f"{arquivo.name} -> {categoria}")
