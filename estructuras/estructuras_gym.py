# Utilizaremos pilas, colas y listas enlazadas para crear una estructura de gimnasio
from collections import deque


# Pila
class HistorialCambios:
    def __init__(self):
        self.acciones = []

    def hacer(self, accion):
        self.acciones.append(accion)

    def deshacer(self):
        if not self.acciones:
            return "Nada que deshacer"
        return self.acciones.pop()


# Cola
class TurnosMaquina:
    def __init__(self):
        self.fila = deque()

    def llegar(self, nombre):
        self.fila.append(nombre)

    def atender(self):
        if not self.fila:
            return "No hay nadie en la fila"
        return self.fila.popleft()


# Lista enlazada
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None


class ListaEjercicios:
    def __init__(self):
        self.cabeza = None

    def agregar(self, valor):
        nuevo = Nodo(valor)

        if self.cabeza is None:
            self.cabeza = nuevo
            return

        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente

        actual.siguiente = nuevo

    def mostrar(self):
        actual = self.cabeza
        while actual is not None:
            print(actual.valor, end=" -> ")
            actual = actual.siguiente
        print("None")


if __name__ == "__main__":
    print("Pila: HistorialCambios")
    historial = HistorialCambios()
    historial.hacer("Agregar Sentadilla")
    historial.hacer("Subir peso a 80 kg")
    historial.hacer("Cambiar a 4 series")
    for _ in range(4):
        print(historial.deshacer())

    print("\nCola: TurnosMaquina")
    turnos = TurnosMaquina()
    turnos.llegar("Ana")
    turnos.llegar("Luis")
    turnos.llegar("Mateo")
    for _ in range(4):
        print(turnos.atender())

    print("\nLista enlazada: ListaEjercicios")
    rutina = ListaEjercicios()
    rutina.agregar("Sentadilla")
    rutina.agregar("Prensa")
    rutina.agregar("Curl")
    rutina.mostrar()