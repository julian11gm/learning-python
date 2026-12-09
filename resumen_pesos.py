# Programa que recibe un alista de pesos y devuelva tres valores: el mínimo, el máximo y el cambio total. Sin min() ni max()
def resumen_pesos(pesos):
    if not pesos:
        return None, None, 0  # Retorna None para mínimo y máximo si la lista está vacía

    min_peso = pesos[0]
    max_peso = pesos[0]


    for peso in pesos:
        if peso < min_peso:
            min_peso = peso
        if peso > max_peso:
            max_peso = peso
        

    cambio_total = round(pesos[-1] - pesos[0], 1)
    return min_peso, max_peso, cambio_total

semana_ana = [63.0, 62.5, 62.1, 62.3, 61.8]
semana_luis = [81.0, 80.5, 80.9, 80.2, 79.6]

min_ana, max_ana, cambio_ana = resumen_pesos(semana_ana)
min_luis, max_luis, cambio_luis = resumen_pesos(semana_luis)

print(f"Ana - Mínimo: {min_ana}, Máximo: {max_ana}, Cambio total: {cambio_ana}")
print(f"Luis - Mínimo: {min_luis}, Máximo: {max_luis}, Cambio total: {cambio_luis}")