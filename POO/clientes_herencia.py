from cliente_poo import Cliente
from cliente_poo import Cliente


class ClientePremium(Cliente):
    def __init__(self, nombre, peso, entrenador):
        # Inicializa nombre y peso usando la lógica de la clase padre
        super().__init__(nombre, peso)
        self.entrenador = entrenador

    def tarifa(self):
        return 150000

    def __str__(self):
        # Reutiliza el texto del padre y le concatena la parte premium
        return f"{super().__str__()} | Premium con {self.entrenador}"


if __name__ == "__main__":
    cliente_normal = Cliente("Mateo", 74.5)
    luis_premium = ClientePremium("Luis", 80.0, "Carlos")

    clientes = [cliente_normal, luis_premium]

    for cliente in clientes:
        print(f"{cliente} | Tarifa: ${cliente.tarifa()}")