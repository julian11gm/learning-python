#Haremos uso de los diccionarios para clientes de coaching, donde guardaremos su nombre, pesos y validaremos su peso en numero
clientes = {"Ana": 62.0, 
            "Luis": 80.5, 
            "Licet": 60.0}



#Agregar un cliente nuevo: pide el nombre y el peso, y valida que el peso sea un número.
while True:
    try:
        nombre = input("Ingrese el nombre del cliente: ").title()
        peso = float(input("Ingrese el peso del cliente: "))
        clientes[nombre] = peso
        break
    except ValueError:
        print("Por favor, ingrese un número válido para el peso.")

#Busqueda de clientes y lo guardamos en una variable para mostrar si el cliente existe o no y usammos el title()

nombre_buscar = input("Ingrese el nombre del cliente que desea buscar: ").title()
if clientes.get(nombre_buscar) is not None:
    print("Cliente encontrado.")
    cliente_peso = clientes[nombre_buscar]
    print(f"El peso de {nombre_buscar} es: {cliente_peso}")
else:
    print("Cliente no encontrado.")
    
    
#eliminacion de clientes
nombre_eliminar = input("Ingrese el nombre del cliente que desea eliminar: ").title()
if clientes.pop(nombre_eliminar, None) is not None:
    print("Cliente eliminado.")
else:
    print("Cliente no existe.")
    
#Mostramos los clientes del diccionario y sus pesos
for nombre, peso in clientes.items():
    print(f"Cliente: {nombre}, Peso: {peso} kg")