import json


def cargar_clientes():
    try:
        with open("clientes.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {}


def guardar_clientes(clientes):
    with open("clientes.json", "w", encoding="utf-8") as archivo:
        json.dump(clientes, archivo, indent=4, ensure_ascii=False)


def agregar_cliente(clientes, nombre, datos):
    clientes[nombre.title()] = datos
    guardar_clientes(clientes)


def buscar_cliente(clientes, nombre):
    return clientes.get(nombre.title())


def eliminar_cliente(clientes, nombre):
    eliminado = clientes.pop(nombre.title(), None)
    if eliminado is not None:
        guardar_clientes(clientes)
    return eliminado

#Aqui guarde la estructura de datos y para guiarme no hay ningun input ni print, esto nunca lo ve el usuario, solo es para guardar y buscar datos de clientes.