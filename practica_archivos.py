import json

with open("no_existe.json", "r") as archivo:
    clientes = json.load(archivo)