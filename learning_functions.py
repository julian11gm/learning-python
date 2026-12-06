def calcular_imc(peso, estatura):    # def + nombre + parámetros
    imc = peso / estatura ** 2
    print(imc)                       # devuelve el resultado

resultado = calcular_imc(66, 1.75)   # la llamas con argumentos
print(f"Tu IMC es {resultado:.1f}")