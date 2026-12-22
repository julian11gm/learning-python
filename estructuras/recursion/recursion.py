def suma_hasta(n):
    if n <= 0:          # Caso base
        return 0
    return n + suma_hasta(n - 1)   # Caso recursivo

#numero 2

def factorial(n):
    if n <= 1:          # Caso base (cubre 0 y 1)
        return 1
    return n * factorial(n - 1)    # Caso recursivo

#numero 3

def sumar_pesos(pesos):
    if not pesos:       # Caso base: lista vacía
        return 0
    return pesos[0] + sumar_pesos(pesos[1:])

#pruebas
print(suma_hasta(5))               # 15
print(factorial(5))                # 120
print(sumar_pesos([80, 120, 60]))  # 260