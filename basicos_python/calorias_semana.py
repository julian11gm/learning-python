#Contador de calorias de la semana usando for y listas
print("Bienvenido al contador de calorias de la semana")
input("presione enter para continuar")
#pedirle al usuarios que ingrese su nombre
name = input("ingrese su nombre : ")
#Crear una lista para almacenar las calorias de cada dia
calorias = []
dias = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
#Usar un ciclo for para pedirle al usuario que ingrese las calorias de cada dia y con try except para validar que el usuario ingrese un numero valido   
for i in range(len(dias)):
    while True:
        try:
            calorias.append(int(input(f"ingrese las calorias para {dias[i]}: ")))
            break
        except ValueError:
            print("por favor, ingrese un numero valido")

#Calcular el promedio de calorias
promedio_calorias = sum(calorias) / len(calorias)



#Mostrar los resultados junto al dia maximo y minimo de calorias consumidas
max_calorias = max(calorias)
min_calorias = min(calorias)
print(f"\n{name}, las calorias consumidas durante la semana son:")
for i in range(len(dias)):
    print(f"{dias[i]}: {calorias[i]} calorias")

print(f"\nTotal de calorias consumidas en la semana: {promedio_calorias * len(calorias)}")
print(f"\nPromedio de calorias consumidas en la semana: {promedio_calorias:.2f}")
print(f"\nDia con mas calorias: {dias[calorias.index(max_calorias)]} con {max_calorias} calorias")
print(f"\nDia con menos calorias: {dias[calorias.index(min_calorias)]} con {min_calorias} calorias")