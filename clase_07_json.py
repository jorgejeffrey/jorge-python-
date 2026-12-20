import json
metas = {"curso": "python", "avance": 30}
with open("metas.json", "w", encoding="utf-8") as archivo:
    json.dump(metas, archivo, indent=4, ensure_ascii=False)
try:
    with open("metas.json", "r", encoding="utf-8") as archivo:
        metas_leidas = json.load(archivo)
        print(metas_leidas)
except FileNotFoundError:
    print("El archivo no existe.")
