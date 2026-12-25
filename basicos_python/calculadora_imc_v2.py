#Haremos una remasterizacion de codigo de la calculadora de IMC, para que sea mas ordenado y limpio, ademas de que vamos a aprender a utilizar funciones.
#Pedir peso y estatura a la persona
print("Bienvenido a la calculadora de IMC mejorada")

def name_input():
    name = input("Ingrese su nombre: ")
    return name

def pedir_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Por favor ingrese un número válido.")

def calcular_imc(peso, estatura):
    if peso <= 0 or estatura <= 0:
        raise ValueError("El peso y la estatura deben ser mayores a 0.")
    imc = peso / (estatura ** 2)
    return imc

def imc_category(imc):
    if imc < 18.5:
        return "Estas bajo de peso y no es bueno para tu salud"
    elif 18.5 <= imc < 25:
        return "Tu peso es normal y saludable"
    elif 25 <= imc < 30:
        return "Estas en sobrepeso y no es bueno para tu salud"
    else:
        return "Estas en obesidad y no es bueno para tu salud"
    
nombre = name_input()
peso = pedir_numero("Ingrese su peso en kg: ")
estatura = pedir_numero("Ingrese su estatura en metros: ")

try:
    imc = calcular_imc(peso, estatura)
    categoria = imc_category(imc)
    print(f"{nombre}, tu IMC es: {imc:.1f}")
    print(f"{nombre}, tu categoría de IMC es: {categoria}")
except ValueError as e:
    print(e)