#Aca guardare la parte donde las funciones que manejan los datos de los clientes, como cargar, guardar, buscar, mostrar y eliminar clientes.

import json


# Capa de datos: trabaja con el diccionario y el archivo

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


#Capa de interfaz: habla con el usuario 

def pedir_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            if numero <= 0:
                print("El número debe ser mayor que 0.")
                continue
            return numero
        except ValueError:
            print("Por favor ingrese un número válido.")


def opcion_agregar(clientes):
    nombre = input("Ingrese el nombre del cliente: ")
    peso = pedir_numero("Ingrese el peso del cliente: ")
    agregar_cliente(clientes, nombre, {"peso": peso})
    print(f"Cliente {nombre.title()} agregado.")


def opcion_buscar(clientes):
    nombre = input("Ingrese el nombre del cliente a buscar: ")
    cliente = buscar_cliente(clientes, nombre)
    if cliente is not None:
        print(f"Cliente encontrado: {nombre.title()}, peso: {cliente['peso']} kg")
    else:
        print("Cliente no encontrado.")


def opcion_eliminar(clientes):
    nombre = input("Ingrese el nombre del cliente a eliminar: ")
    if eliminar_cliente(clientes, nombre) is not None:
        print(f"Cliente {nombre.title()} eliminado.")
    else:
        print("Cliente no encontrado.")


def opcion_mostrar(clientes):
    if not clientes:
        print("No hay clientes registrados.")
        return
    for nombre, datos in clientes.items():
        print(f"- {nombre}: {datos['peso']} kg")


def mostrar_menu():
    print("\n=== Sistema de clientes ===")
    print("1. Agregar cliente")
    print("2. Buscar cliente")
    print("3. Eliminar cliente")
    print("4. Ver todos los clientes")
    print("5. Salir")


#Programa principal 

def main():
    clientes = cargar_clientes()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            opcion_agregar(clientes)
        elif opcion == "2":
            opcion_buscar(clientes)
        elif opcion == "3":
            opcion_eliminar(clientes)
        elif opcion == "4":
            opcion_mostrar(clientes)
        elif opcion == "5":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()