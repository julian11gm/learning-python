#Importamos la funcion random del modulo random para generar un numero aleatorio
from random import random 
#Hacer un programa que genere un numero aleatorio entre 1 y 100 y le pida al usuario adivinarlo, el programa debe decirle al usuario si el numero es mayor o menor al que ingreso, hasta que adivine el numero.
print("Bienvenido a adivinar tu numero de la suerte del dia de hoy")
input("presione enter para continuar")
name = input("Ingrese su nombre: ")
#Generar un numero aleatorio entre 1 y 100
numero_aleatorio = int(random() * 100) + 1
#generar un contador de intentos para que el usuario sepa cuantos intentos lleva
intentos = 0
#pedirle al usuario que ingrese un numero entre 1 y 100
while True:
    try:
        intentos += 1
        numero_usuario = int(input("Ingrese un numero entre 1 y 100: "))
        if numero_usuario < 1 or numero_usuario > 100:
            print("Por favor ingrese un numero entre 1 y 100")
        elif numero_usuario < numero_aleatorio:
            print(f"El numero es mayor que {numero_usuario} {name} llevas {intentos} intentos")
        elif numero_usuario > numero_aleatorio:
            print(f"El numero es menor que {numero_usuario} {name} llevas {intentos} intentos")
        else:
            print(f"¡Felicidades!, {name} Has adivinado el numero, en tu intento {intentos}.")
            break
    except ValueError:
        print("Por favor ingrese un numero valido")
        
