import json

clientes = {"Ana": 62.0, "Luis": 80.5}

# Guardar
with open("clientes.json", "w") as archivo:
    json.dump(clientes, archivo)

# Cargar
with open("clientes.json", "r") as archivo:
    clientes = json.load(archivo)