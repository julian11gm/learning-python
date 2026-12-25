# 1. Búsqueda lineal
def buscar_ejercicio(ejercicios, nombre):
    objetivo = nombre.lower()
    for i, ejercicio in enumerate(ejercicios):
        if ejercicio.lower() == objetivo:
            return i
    return -1


# 2. Búsqueda binaria con texto
def buscar_alfabetico(nombres, objetivo):
    izquierda = 0
    derecha = len(nombres) - 1
    objetivo_lower = objetivo.lower()

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        actual = nombres[medio].lower()

        if actual == objetivo_lower:
            return medio
        elif objetivo_lower < actual:
            derecha = medio - 1
        else:
            izquierda = medio + 1

    return -1


# 3. Recursión: peso máximo
def peso_maximo(pesos):
    if len(pesos) == 1:
        return pesos[0]

    max_del_resto = peso_maximo(pesos[1:])
    if pesos[0] > max_del_resto:
        return pesos[0]
    return max_del_resto


# 4. Recursión: invertir texto
def invertir(texto):
    if len(texto) <= 1:
        return texto
    return invertir(texto[1:]) + texto[0]


if __name__ == "__main__":
    rutina = ["Sentadilla", "Prensa", "Curl", "Remo"]
    print(buscar_ejercicio(rutina, "PRENSA"))       # 1
    print(buscar_ejercicio(rutina, "Dominadas"))    # -1

    ordenados = ["Curl", "Dominadas", "Press", "Remo", "Sentadilla"]
    print(buscar_alfabetico(ordenados, "Remo"))     # 3
    print(buscar_alfabetico(ordenados, "Zancada"))  # -1

    print(peso_maximo([60, 120, 80, 100]))          # 120
    print(peso_maximo([45]))                        # 45

    print(invertir("sentadilla"))                   # allidatnes
    print(invertir(""))                             # (línea vacía)