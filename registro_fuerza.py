entrenos = {
    "Sentadilla": [80, 82.5, 85],
    "Press banca": [60, 60, 62.5],
    "Peso muerto": [100, 105, 102.5]
}


# 1. Devuelve el peso más alto sin usar max()
def mejor_marca(pesos):
    if not pesos:
        return 0
    mayor = pesos[0]
    for peso in pesos:
        if peso > mayor:
            mayor = peso
    return mayor


# 2. Compara el peso actual con el anterior
def estado_semana(actual, anterior):
    if actual > anterior:
        return "subió"
    elif actual < anterior:
        return "bajó"
    else:
        return "se mantuvo"


# 3. Muestra el progreso semanal y la mejor marca de cada ejercicio
def mostrar_progreso(entrenos):
    if not entrenos:
        print("\nNo hay entrenamientos registrados.")
        return

    print("\n--- PROGRESO DE ENTRENAMIENTOS ---")
    for ejercicio, pesos in entrenos.items():
        print(f"\nEjercicio: {ejercicio}")
        for i, peso in enumerate(pesos):
            if i == 0:
                print(f"  Semana {i + 1}: {peso} kg (registro inicial)")
            else:
                estado = estado_semana(peso, pesos[i - 1])
                print(f"  Semana {i + 1}: {peso} kg ({estado})")

        record = mejor_marca(pesos)
        print(f"Mejor marca: {record} kg")


# 4. Agrega un peso a un ejercicio existente o crea uno nuevo
def agregar_registro(entrenos, ejercicio, peso):
    if ejercicio in entrenos:
        entrenos[ejercicio].append(peso)
    else:
        entrenos[ejercicio] = [peso]


# Menú principal
def menu():
    while True:
        print("\nMENÚ PRINCIPAL")
        print("1. Ver progreso")
        print("2. Agregar registro")
        print("3. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            mostrar_progreso(entrenos)

        elif opcion == "2":
            ejercicio = input("Nombre del ejercicio: ").strip().capitalize()
            if not ejercicio:
                print("El nombre del ejercicio no puede estar vacío.")
                continue

            # Bucle de validación para evitar que el programa se caiga
            while True:
                try:
                    peso = float(input("Peso levantado (kg): "))
                    if peso <= 0:
                        print("El peso debe ser mayor a 0. Intenta de nuevo.")
                        continue
                    break
                except ValueError:
                    print("Entrada inválida: debes ingresar un número (ej. 85 o 82.5).")

            agregar_registro(entrenos, ejercicio, peso)
            print(f"Registro guardado: {ejercicio} -> {peso} kg")

        elif opcion == "3":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida. Por favor elige 1, 2 o 3.")


if __name__ == "__main__":
    menu()