from dataclasses import asdict, dataclass
import json
from pathlib import Path

ARCHIVO_RUTINA = Path(__file__).resolve().parent / "rutina.json"


@dataclass
class Ejercicio:
    nombre: str
    series: int
    repeticiones: int
    peso_kg: float

    def __post_init__(self) -> None:
        if not isinstance(self.nombre, str) or not self.nombre.strip():
            raise ValueError("El nombre del ejercicio no puede estar vacío.")
        self.nombre = self.nombre.strip()

        if isinstance(self.series, bool) or not isinstance(self.series, int):
            raise ValueError("Las series deben ser un número entero.")
        if self.series <= 0:
            raise ValueError("Las series deben ser mayores que 0.")

        if isinstance(self.repeticiones, bool) or not isinstance(self.repeticiones, int):
            raise ValueError("Las repeticiones deben ser un número entero.")
        if self.repeticiones <= 0:
            raise ValueError("Las repeticiones deben ser mayores que 0.")

        if isinstance(self.peso_kg, bool) or not isinstance(self.peso_kg, (int, float)):
            raise ValueError("El peso debe ser un número válido.")
        if self.peso_kg <= 0:
            raise ValueError("El peso debe ser mayor que 0.")

    def volumen(self) -> float:
        return self.series * self.repeticiones * self.peso_kg

    def __str__(self) -> str:
        return f"{self.nombre} - {self.series}x{self.repeticiones} @ {self.peso_kg} kg"


class Rutina:
    def __init__(self, nombre: str, ejercicios: list[Ejercicio] | None = None) -> None:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre de la rutina no puede estar vacío.")
        self.nombre = nombre.strip()
        self.ejercicios: list[Ejercicio] = []
        if ejercicios is not None:
            for ejercicio in ejercicios:
                self.agregar(ejercicio)

    def agregar(self, ejercicio: Ejercicio) -> None:
        if not isinstance(ejercicio, Ejercicio):
            raise TypeError("Solo se pueden agregar objetos de tipo Ejercicio.")
        self.ejercicios.append(ejercicio)

    def deshacer(self) -> Ejercicio | None:
        if not self.ejercicios:
            return None
        return self.ejercicios.pop()

    def volumen_total(self) -> float:
        return sum(ejercicio.volumen() for ejercicio in self.ejercicios)

    def __str__(self) -> str:
        if not self.ejercicios:
            return f"Rutina: {self.nombre}\n(Sin ejercicios todavía)\nVolumen total: 0.00 kg"

        lineas = [f"Rutina: {self.nombre}"]
        for i, ejercicio in enumerate(self.ejercicios, start=1):
            lineas.append(f"{i}. {ejercicio} | Volumen: {ejercicio.volumen():.2f} kg")
        lineas.append(f"Volumen total: {self.volumen_total():.2f} kg")
        return "\n".join(lineas)


def guardar_rutina(rutina: Rutina, archivo: str | Path) -> None:
    datos = {
        "nombre": rutina.nombre,
        "ejercicios": [asdict(ejercicio) for ejercicio in rutina.ejercicios],
    }
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


def cargar_rutina(archivo: str | Path) -> Rutina:
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except FileNotFoundError:
        return Rutina("Mi rutina")

    ejercicios = [
        Ejercicio(
            nombre=item["nombre"],
            series=item["series"],
            repeticiones=item["repeticiones"],
            peso_kg=item["peso_kg"],
        )
        for item in datos["ejercicios"]
    ]
    return Rutina(datos["nombre"], ejercicios)


def pedir_ejercicio() -> Ejercicio:
    nombre = input("Nombre del ejercicio: ").strip()

    try:
        series = int(input("Series: ").strip())
    except ValueError:
        raise ValueError("Las series deben ser un número entero.")

    try:
        repeticiones = int(input("Repeticiones: ").strip())
    except ValueError:
        raise ValueError("Las repeticiones deben ser un número entero.")

    try:
        peso_kg = float(input("Peso (kg): ").strip().replace(",", "."))
    except ValueError:
        raise ValueError("El peso debe ser un número válido.")

    return Ejercicio(nombre, series, repeticiones, peso_kg)


def main() -> None:
    rutina = cargar_rutina(ARCHIVO_RUTINA)

    while True:
        print("\n--- Gestor de Rutinas ---")
        print("1. Agregar ejercicio")
        print("2. Ver rutina")
        print("3. Deshacer último ejercicio")
        print("4. Guardar y salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            try:
                ejercicio = pedir_ejercicio()
                rutina.agregar(ejercicio)
                print(f"Agregado: {ejercicio}")
            except (ValueError, TypeError) as error:
                print(f"Error: {error}")

        elif opcion == "2":
            print()
            print(rutina)

        elif opcion == "3":
            eliminado = rutina.deshacer()
            if eliminado is None:
                print("No hay ejercicios para deshacer.")
            else:
                print(f"Se eliminó: {eliminado.nombre}")

        elif opcion == "4":
            guardar_rutina(rutina, ARCHIVO_RUTINA)
            print(f"Rutina guardada en {ARCHIVO_RUTINA.name}. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Elige un número del 1 al 4.")


if __name__ == "__main__":
    main()