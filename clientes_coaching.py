#Haremos uso de los diccionarios para clientes de coaching, donde guardaremos su nombre, pesos y validaremos su peso en numero
clientes = {"Ana": 62.0, 
            "Luis": 80.5, 
            "Licet": 60.0}



#while True:
    #try:
    # clientes.update(input("Ingrese el nombre del cliente y su peso separados por dos puntos (ejemplo: Juan: 75.5): ").split(":"))
   # except ValueError:
    #    print("Por favor, ingrese un número válido para el peso.")

#Busqueda de clientes

if clientes.get(input("Ingrese el nombre del cliente que desea buscar: ")) is not None:
    print("Cliente encontrado.")
else:
    print("Cliente no encontrado.")
    
#eliminacion de clientes
if clientes.pop(input("Ingrese el nombre del cliente que desea eliminar: ")) is not None:
    print("Cliente eliminado.")
else:
    print("Cliente no existe.")

#Mostramos los clientes del diccionario y sus pesos
for key, value in clientes.items():
    print(f"Cliente: {key}, Peso: {value} kg")