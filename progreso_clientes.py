#Haremos un programa donde mezclaremos diccionarios con listas y un contador de semanas para mostrar el progreso de cada cliente en cuanto a su peso, si subio, bajo o se mantuvo igual.

progreso = {
    "Ana": [63.0, 62.5, 62.1, 62.3, 61.8],
    "Luis": [81.0, 80.5, 80.9, 80.2, 79.6],
    "Licet": [60.0, 60.2, 59.8, 59.5, 59.5]
}

for cliente, pesos in progreso.items():
    print(f"Progreso de {cliente}:")
    print(f"  Semana 1: {pesos[0]} kg (inicio)")

    bajadas = 0
    for i in range(1, len(pesos)):
        diferencia = pesos[i] - pesos[i - 1]
        if diferencia < 0:
            estado = "bajó"
            bajadas += 1
        elif diferencia > 0:
            estado = "subió"
        else:
            estado = "se mantuvo"
        print(f"  Semana {i + 1}: {pesos[i]} kg ({estado})")

    cambio_total = pesos[-1] - pesos[0]
    if cambio_total < 0:
        print(f"  En total bajó {abs(cambio_total):.1f} kg")
    elif cambio_total > 0:
        print(f"  En total subió {cambio_total:.1f} kg")
    else:
        print("  En total se mantuvo igual")
    print(f"  Bajó de peso en {bajadas} semanas")
    print()