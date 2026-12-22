def busqueda_lineal(lista, objetivo):
    pasos = 0
    for i, valor in enumerate(lista):
        pasos += 1
        if valor == objetivo:
            return i, pasos
    return -1, pasos


def busqueda_binaria(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    pasos = 0

    while izquierda <= derecha:
        pasos += 1
        medio = (izquierda + derecha) // 2

        if lista[medio] == objetivo:
            return medio, pasos
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return -1, pasos


if __name__ == "__main__":
    numeros = list(range(1, 1001))  
    objetivos = [777, 1000, 5000]

    for objetivo in objetivos:
        pos_lin, pasos_lin = busqueda_lineal(numeros, objetivo)
        pos_bin, pasos_bin = busqueda_binaria(numeros, objetivo)
        print(f"Buscando {objetivo}:")
        print(f"  Lineal  -> posición: {pos_lin}, pasos: {pasos_lin}")
        print(f"  Binaria -> posición: {pos_bin}, pasos: {pasos_bin}")