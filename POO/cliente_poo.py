class Cliente:
    def __init__(self, nombre, peso):
        self.nombre = nombre
        self.peso = peso
        self.historial = [self.peso]

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre debe ser un texto válido y no estar vacío.")
        self._nombre = valor.strip()

    @property
    def peso(self):
        return self._peso

    @peso.setter
    def peso(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("El peso debe ser un número mayor a 0.")
        self._peso = float(valor)

    def registrar_peso(self, nuevo_peso):
        self.peso = nuevo_peso
        self.historial.append(self.peso)

    def progreso(self):
        return self.historial[-1] - self.historial[0]

    def __str__(self):
        return f"{self.nombre} - peso actual: {self.peso} kg"
    
    def tarifa(self):
        return 80000
   


# 1. Pruebas normales
ana = Cliente("Ana", 63.0)
ana.registrar_peso(62.5)
ana.registrar_peso(61.8)

print(ana)               # Ana - peso actual: 61.8 kg
print(ana.progreso())    # -1.2000000000000028 (muy cercano a -1.2)
print(ana.historial)     # [63.0, 62.5, 61.8]

# 2. Prueba de protección con try / except
try:
    ana.registrar_peso(-5)
except ValueError as error:
    print(f"Error detectado: {error}")

print(ana.historial)     # [63.0, 62.5, 61.8] -> El -5 no se agregó