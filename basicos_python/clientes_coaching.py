#Haremos uso de los diccionarios para clientes de coaching, donde guardaremos su nombre, pesos y validaremos su peso en numero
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


# Cargamos los clientes desde el archivo al iniciar
clientes = cargar_clientes()

# Agregar un cliente nuevo: pide el nombre y el peso, y valida que el peso sea un número.
while True:
    try:
        nombre = input("Ingrese el nombre del cliente: ").title()
        peso = float(input("Ingrese el peso del cliente: "))
        clientes[nombre] = peso
        guardar_clientes(clientes)
        break
    except ValueError:
        print("Por favor, ingrese un número válido para el peso.")

# Búsqueda de clientes
nombre_buscar = input("Ingrese el nombre del cliente que desea buscar: ").title()
if clientes.get(nombre_buscar) is not None:
    print("Cliente encontrado.")
    cliente_peso = clientes[nombre_buscar]
    print(f"El peso de {nombre_buscar} es: {cliente_peso}")
else:
    print("Cliente no encontrado.")

# Eliminación de clientes
nombre_eliminar = input("Ingrese el nombre del cliente que desea eliminar: ").title()
if clientes.pop(nombre_eliminar, None) is not None:
    guardar_clientes(clientes)
    print("Cliente eliminado.")
else:
    print("Cliente no existe.")

# Mostramos los clientes del diccionario y sus pesos
for nombre, peso in clientes.items():
    print(f"Cliente: {nombre}, Peso: {peso} kg")
    