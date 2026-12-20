from pathlib import Path
import argparse


parser = argparse.ArgumentParser()
parser.add_argument("--pasta", default=".")
parser.add_argument("--simular", action="store_true")
args = parser.parse_args()

categorias = {
    ".jpg":"Imagens",
    ".png":"Imagens", 
    ".pdf":"Documentos",
    ".mp3":"Audios",
    ".py": "Codigo"
      }


def classificar(arquivo):
    return categorias.get(arquivo.suffix, "Outros")


pasta = Path(args.pasta)

with open("relatorio.csv", "w") as arquivos_saida:
        arquivos_saida.write("arquivo,categoria\n")
        for arquivo in pasta.iterdir():
             if arquivo.name == "relatorio.csv":
                   continue
             if not arquivo.is_file():
                   continue
             
             categoria = classificar(arquivo)
             
             destino = pasta / categoria / arquivo.name
             if args.simular:
                   print(f"[SIMULACAO] {arquivo.name} -> {destino}")
                   continue
             
             (pasta / categoria).mkdir(exist_ok=True)
             if destino.exists():
                   print(f"[PULADO] {destino} ja existe")
                   continue
             arquivo.rename(destino)
             print(f"[MOVIDO] {arquivo.name} -> {destino}")
             
             arquivos_saida.write(f"{arquivo.name},{categoria}\n")
