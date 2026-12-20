
# Reto semanal 4: Gestor de rutinas del gym


import json
from dataclasses import dataclass
from pathlib import Path

# Ruta del JSON SIEMPRE al lado de este archivo .py,
# sin importar desde qué carpeta se abra la terminal.
#   __file__   -> ruta de este archivo
#   .resolve() -> la vuelve ruta completa (C:\Users\...)
#   .parent    -> la carpeta que lo contiene
#   / "..."    -> le pega el nombre del archivo
ARCHIVO_RUTINA = Path(__file__).resolve().parent / "rutina.json"


# -------------------------------------------------------------
# Funciones de validación (se usan dentro de Ejercicio)
# -------------------------------------------------------------
def validar_entero_positivo(valor, campo):
    # bool se revisa aparte porque True cuenta como int (vale 1)
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError(f"{campo} debe ser un número entero.")
    if valor <= 0:
        raise ValueError(f"{campo} debe ser mayor que 0.")


def validar_numero_positivo(valor, campo):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{campo} debe ser un número.")
    if valor <= 0:
        raise ValueError(f"{campo} debe ser mayor que 0.")


# -------------------------------------------------------------
# Ejercicio: dataclass = clase de datos.
# @dataclass escribe solo el __init__, el __repr__ y el __eq__.
# -------------------------------------------------------------
@dataclass
class Ejercicio:
    nombre: str
    series: int
    repeticiones: int
    peso_kg: float

    # Se ejecuta JUSTO DESPUÉS del __init__ automático.
    # Aquí va la validación (encapsulación: proteger los datos).
    def __post_init__(self):
        if not isinstance(self.nombre, str) or not self.nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self.nombre = self.nombre.strip().title()  # normalizo: "  sentadilla " -> "Sentadilla"

        validar_entero_positivo(self.series, "Las series")
        validar_entero_positivo(self.repeticiones, "Las repeticiones")
        validar_numero_positivo(self.peso_kg, "El peso")
        self.peso_kg = float(self.peso_kg)

    def volumen(self):
        return self.series * self.repeticiones * self.peso_kg

    def a_diccionario(self):
        # JSON no entiende objetos, solo dict, list, str, int, float, bool.
        # Por eso convierto el objeto en diccionario antes de guardar.
        # (Atajo profesional: dataclasses.asdict(self) hace lo mismo).
        return {
            "nombre": self.nombre,
            "series": self.series,
            "repeticiones": self.repeticiones,
            "peso_kg": self.peso_kg,
        }

    def __str__(self):
        return f"{self.nombre} - {self.series}x{self.repeticiones} con {self.peso_kg} kg"


# -------------------------------------------------------------
# Rutina: clase normal. COMPOSICIÓN -> una rutina TIENE ejercicios.
# -------------------------------------------------------------
class Rutina:
    def __init__(self, nombre):
        self.nombre = nombre
        # Lista nueva para CADA rutina. Nunca pongas una lista
        # como valor por defecto en los parámetros (def f(x=[])),
        # porque esa misma lista la compartirían todas las rutinas.
        self.ejercicios = []

    def agregar(self, ejercicio):
        if not isinstance(ejercicio, Ejercicio):
            raise TypeError("Solo se pueden agregar objetos Ejercicio.")
        self.ejercicios.append(ejercicio)

    def deshacer(self):
        # PILA (LIFO): el último que entra es el primero que sale.
        if not self.ejercicios:          # lista vacía = False
            return None                   # None = "no había nada"
        return self.ejercicios.pop()      # pop() saca el ÚLTIMO

    def volumen_total(self):
        total = 0.0                       # acumulador
        for ejercicio in self.ejercicios:
            total += ejercicio.volumen()  # polimorfismo de andar por casa:
        return total                      # solo le pido volumen() a cada uno

    def __str__(self):
        if not self.ejercicios:
            return f"Rutina {self.nombre}: sin ejercicios todavía."

        # Construyo el texto línea por línea en una lista
        # y al final las uno con saltos de línea.
        lineas = [f"Rutina {self.nombre}:"]
        for numero, ejercicio in enumerate(self.ejercicios, start=1):
            lineas.append(f"  {numero}. {ejercicio} | volumen: {ejercicio.volumen():.1f} kg")
        lineas.append(f"  Volumen total: {self.volumen_total():.1f} kg")

        # "\n".join(lista) pega todos los textos de la lista,
        # poniendo un salto de línea entre cada uno.
        return "\n".join(lineas)


# -------------------------------------------------------------
# CAPA DE DATOS: guardar y cargar. Sin input ni print.
# -------------------------------------------------------------
def guardar_rutina(rutina, archivo):
    lista_ejercicios = []
    for ejercicio in rutina.ejercicios:
        lista_ejercicios.append(ejercicio.a_diccionario())

    datos = {"nombre": rutina.nombre, "ejercicios": lista_ejercicios}

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


def cargar_rutina(archivo):
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except FileNotFoundError:
        # Primera vez que se abre el programa: no hay archivo todavía.
        return Rutina("Mi rutina")
    except json.JSONDecodeError:
        # El archivo existe pero está dañado (alguien lo editó mal).
        print("Aviso: el archivo estaba dañado. Se empieza una rutina nueva.")
        return Rutina("Mi rutina")

    # Reconstruyo los OBJETOS a partir de los diccionarios del JSON.
    rutina = Rutina(datos["nombre"])
    for item in datos["ejercicios"]:
        ejercicio = Ejercicio(
            item["nombre"],
            item["series"],
            item["repeticiones"],
            item["peso_kg"],
        )
        rutina.agregar(ejercicio)
    return rutina


# -------------------------------------------------------------
# CAPA DE INTERFAZ: aquí sí hay input y print.
# -------------------------------------------------------------
def pedir_entero(mensaje):
    # Repite hasta que el usuario escriba un entero.
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Escribe un número entero, por ejemplo 4.")


def pedir_decimal(mensaje):
    while True:
        texto = input(mensaje).replace(",", ".")  # acepta 82,5 y 82.5
        try:
            return float(texto)
        except ValueError:
            print("Escribe un número, por ejemplo 82.5")


def opcion_agregar(rutina):
    nombre = input("Nombre del ejercicio: ")
    series = pedir_entero("Series: ")
    repeticiones = pedir_entero("Repeticiones: ")
    peso = pedir_decimal("Peso (kg): ")

    # La validación de "mayor que 0" la hace Ejercicio.
    # Aquí solo atrapo el error y lo muestro bonito.
    try:
        ejercicio = Ejercicio(nombre, series, repeticiones, peso)
    except ValueError as error:
        print(f"No se agregó: {error}")
        return                            # early return: salgo y ya

    rutina.agregar(ejercicio)
    print(f"Agregado: {ejercicio}")


def opcion_deshacer(rutina):
    eliminado = rutina.deshacer()
    if eliminado is None:
        print("No hay nada que deshacer.")
    else:
        print(f"Se quitó: {eliminado.nombre}")


def mostrar_menu():
    print("\n--- Gestor de rutinas ---")
    print("1. Agregar ejercicio")
    print("2. Ver rutina")
    print("3. Deshacer último ejercicio")
    print("4. Guardar y salir")


def main():
    rutina = cargar_rutina(ARCHIVO_RUTINA)
    print(f"Rutina cargada: {len(rutina.ejercicios)} ejercicio(s).")

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            opcion_agregar(rutina)
        elif opcion == "2":
            print(rutina)
        elif opcion == "3":
            opcion_deshacer(rutina)
        elif opcion == "4":
            guardar_rutina(rutina, ARCHIVO_RUTINA)
            print("Rutina guardada. ¡Buen entreno!")
            break
        else:
            print("Opción no válida. Elige del 1 al 4.")


# Solo se ejecuta si corres ESTE archivo.
# Si otro archivo lo importa, no arranca el menú.
if __name__ == "__main__":
    main()