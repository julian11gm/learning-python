def calcular_imc(peso, estatura):       # def + nombre + parámetros
    imc = peso / estatura ** 2
    return imc                          # lo que la función devuelve

resultado = calcular_imc(66, 1.75)      # la llamas con argumentos
print(f"Tu IMC es {resultado:.1f}")

#predicciones 
def dividir(a, b):
    cociente = a // b
    residuo = a % b
    return cociente, residuo

c, r = dividir(17, 5)
print(c, r)   # 3 2

x = 10

def cambiar():
    x = 5
    print("dentro:", x)

cambiar()
print("fuera:", x)