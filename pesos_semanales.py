#reto usando lista para mostras el minimo y maximo de pesos semanales pero sin las funciones min y max

name = input("Ingrese su nombre: ")
while True:
    try:
        height = float(input(f"{name}, ingrese su altura en metros: "))
        if height <= 0:
            print("Por favor, ingrese un número válido para la altura.")
            continue
        break
    except ValueError:
        print("Por favor, ingrese un número válido para la altura.")

#Primero los pesos que fueron asignados
pesos = [70.5, 70.1, 69.8, 69.9, 69.4, 69.6, 69.2]

#Calcular el IMC (Índice de Masa Corporal)
promedio_peso = sum(pesos) / len(pesos)
imc = promedio_peso / (height ** 2)
if imc < 18.5:
    salud_peso = "bajo peso" 
elif 18.5 <= imc < 25:
    salud_peso = "peso normal"
elif 25 <= imc < 30:
    salud_peso = "sobrepeso"
else:
    salud_peso = "obesidad"   
# podemos usar un ciclo for para recorrer la lista y encontrar el minimo y maximo
minimo = pesos[0]
maximo = pesos[0]
primero = pesos[0]
ultimo = pesos[-1]
for peso in pesos[1:]:
     if peso < minimo:
       minimo = peso
     if peso > maximo:
      maximo = peso
#Motramos los resultos de su primer peso regresado, su ultimo peso registrado, el promedio de su peso, el minimo y maximo de su peso y su IMC
print(f"\n{name}, tu primer peso registrado fue: {primero} kg")
print(f"\n{name}, tu ultimo peso registrado fue: {ultimo} kg")
print(f"\n{name}, tu peso minimo fue: {minimo} kg")
print(f"\n{name}, tu peso maximo fue: {maximo} kg")
print(f"\n{name}, estas en : {salud_peso} con un IMC de: {imc:.2f}")
# Mostramos el cambio de peso de la semana y si subio o bajo de peso
cambio_peso = ultimo - primero
if cambio_peso > 0:
    print(f"\n{name}, subiste {cambio_peso:.2f} kg esta semana")
elif cambio_peso < 0:
    print(f"\n{name}, bajaste {abs(cambio_peso):.2f} kg esta semana")
else:
    print(f"\n{name}, no hubo cambio de peso esta semana")

