def calcular_imc(weight, height):
    if weight <= 0 or height <= 0:
        raise ValueError("El peso y la estatura deben ser mayores a 0.")
    return weight / (height ** 2)


print("Bienvenido a la calculadora de IMC")
name = input("Ingrese su nombre: ")

while True:
    try:
        weight = float(input("Ingrese su peso en kg: "))
        break
    except ValueError:
        print("Por favor ingrese su peso en decimales, no en letras.")

while True:
    try:
        height = float(input("Ingrese su estatura en metros: "))
        break    
    except ValueError:
        print("Por favor ingrese su estatura en decimales, no en letras.")

# Calcular el IMC: peso / estatura al cuadrado.
try:
    imc = calcular_imc(weight, height)
    print(f"{name}, tu IMC es: {imc:.1f}")
        
    # Uso de condicionales para determinar si esta en sobrepeso, obesidad o bajo de peso y mostrar un mensaje al usuario
    if imc < 18.5:
        print("Estas bajo de peso y no es bueno para tu salud")
    elif 18.5 <= imc < 25:
        print("Tu peso es normal y saludable")
    elif 25 <= imc < 30:
        print("Estas en sobrepeso y no es bueno para tu salud")
    else:
        print("Estas en obesidad y no es bueno para tu salud")
except ValueError as e:
    print(e)