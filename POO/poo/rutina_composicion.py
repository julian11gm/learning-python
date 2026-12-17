from dataclasses import dataclass

#importe el dataclass para poder usarlo en la clase Ejercicio.
@dataclass
class Ejercicio:
    nombre: str
    series: int
    repeticiones: int
    peso_kg: float

    def __post_init__(self) -> None:
        if self.series <= 0 or self.repeticiones <= 0 or self.peso_kg <= 0:
            raise ValueError(
                "Las series, repeticiones y el peso deben ser mayores que 0."
            )

    def volumen(self) -> float:
        return float(self.series * self.repeticiones * self.peso_kg)

#Aqui deini una clase de rutina

class Rutina:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.ejercicios: list[Ejercicio] = []

    def agregar(self, ejercicio: Ejercicio) -> None:
        self.ejercicios.append(ejercicio)

    def volumen_total(self) -> float:
        total = 0.0
        for ejercicio in self.ejercicios:
            total += ejercicio.volumen()
        return total

    def __str__(self) -> str:
        return (
            f"Rutina {self.nombre} - {len(self.ejercicios)} ejercicios "
            f"- volumen total: {self.volumen_total():.1f} kg"
        )


pierna = Rutina("Pierna")
pierna.agregar(Ejercicio("Sentadilla", 4, 10, 80))
pierna.agregar(Ejercicio("Prensa", 3, 12, 120))
print(pierna)
print(pierna.ejercicios[0])

# Hacer la prueba de try
try:
    curl_invalido = Ejercicio("Curl", 0, 10, 15)
except ValueError as e:
    print(f"Error capturado: {e}")

# Hacer la prueba de igualdad
e1 = Ejercicio("Sentadilla", 4, 10, 80)
e2 = Ejercicio("Sentadilla", 4, 10, 80)
print("¿Ejercicio e1 == e2?:", e1 == e2)


class Cliente:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre


c1 = Cliente("Ana")
c2 = Cliente("Ana")
print("¿Cliente c1 == c2?:", c1 == c2)