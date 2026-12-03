class Automovil:
    def __init__(self, marca, modelo, color, velocidad_actual=0):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad_actual = velocidad_actual

    def acelerar(self, incremento):
        if incremento > 0:
            self.velocidad_actual += incremento
            print(
                f"El {self.marca} {self.modelo} ({self.color}) acelero +{incremento} km/h. "
                f"Velocidad actual: {self.velocidad_actual} km/h."
            )
        else:
            print("El incremento de velocidad debe ser mayor que 0 km/h.")

    def frenar(self, decremento):
        if decremento > 0:
            self.velocidad_actual = max(0, self.velocidad_actual - decremento)
            print(
                f"El {self.marca} {self.modelo} ({self.color}) freno -{decremento} km/h. "
                f"Velocidad actual: {self.velocidad_actual} km/h."
            )
        else:
            print("La reduccion de velocidad debe ser mayor que 0 km/h.")

    def mostrar_estado(self):
        print(
            f"Automovil: {self.marca} | Modelo: {self.modelo} | "
            f"Color: {self.color} | Velocidad actual: {self.velocidad_actual} km/h"
        )


def main():
    auto_1 = Automovil(marca="Toyota Corolla", modelo=2022, color="Blanco", velocidad_actual=15)
    auto_2 = Automovil(marca="Hyundai Tucson", modelo=2024, color="Gris", velocidad_actual=0)

    print("=== ESTADO INICIAL DE LOS OBJETOS ===")
    auto_1.mostrar_estado()
    auto_2.mostrar_estado()

    print("\n=== USO DE METODOS EN EL PRIMER OBJETO ===")
    auto_1.acelerar(45)
    auto_1.frenar(20)
    auto_1.mostrar_estado()

    print("\n=== USO DE METODOS EN EL SEGUNDO OBJETO ===")
    auto_2.acelerar(70)
    auto_2.frenar(90)
    auto_2.mostrar_estado()


if __name__ == "__main__":
    main()