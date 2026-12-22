import json
from dataclasses import dataclass


@dataclass
class Registro:
    fecha: str
    peso: float


class Historial:
    def __init__(self, cliente):
        self.cliente = cliente
        self.registros = []

    def agregar(self, registro):
        self.registros.append(registro)

    def cambio_total(self):
        if len(self.registros) < 2:
            return 0.0
        return self.registros[-1].peso - self.registros[0].peso

    def __str__(self):
        if not self.registros:
            return f"Historial de {self.cliente}: sin registros."

        lineas = [f"Historial de {self.cliente}:"]
        for i, registro in enumerate(self.registros, start=1):
            lineas.append(f"  {i}. {registro.fecha} - {registro.peso} kg")
        lineas.append(f"  Cambio total: {self.cambio_total():.1f} kg")
        return "\n".join(lineas)


def guardar_historial(historial, archivo):
    lista = []
    for registro in historial.registros:
        lista.append({"fecha": registro.fecha, "peso": registro.peso})
    datos = {"cliente": historial.cliente, "registros": lista}
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


def cargar_historial(archivo):
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except FileNotFoundError:
        return Historial("Sin nombre")

    historial = Historial(datos["cliente"])
    for item in datos["registros"]:
        historial.agregar(Registro(item["fecha"], item["peso"]))
    return historial


if __name__ == "__main__":
    ana = Historial("Ana")
    print(ana)                                  

    ana.agregar(Registro("2026-12-01", 63.0))
    ana.agregar(Registro("2026-12-08", 62.4))
    ana.agregar(Registro("2026-12-15", 61.9))
    guardar_historial(ana, "historial.json")

    copia = cargar_historial("historial.json")  
    print(copia)

    print(cargar_historial("no_existe.json"))   