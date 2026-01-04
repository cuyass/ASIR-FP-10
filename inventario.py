#Ejercicio de POO

class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_info(self):
        print(f"Producto: {self.nombre}")
        print(f"Precio: ${self.precio}")
        print(f"Cantidad: {self.cantidad}")
        print("-" * 30)

    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio
        print(f"Nuevo precio de {self.nombre}: ${self.precio}")

    def vender(self, unidades):
        if self.cantidad >= unidades:
            self.cantidad -= unidades
            print(f"Vendidas {unidades} unidades de {self.nombre}")
        else:
            print("No hay stock suficiente")

    def reponer(self, unidades):
        self.cantidad += unidades
        print(f"Repuestas {unidades} unidades de {self.nombre}")


def main():
    # Crear producto
    lapiz = Producto("Lápiz", 0.5, 100)

    # Mostrar info inicial
    print("=== INVENTARIO INICIAL ===")
    lapiz.mostrar_info()

    # Cambiar precio
    lapiz.actualizar_precio(0.75)

    # Vender
    lapiz.vender(20)

    # Reponer
    lapiz.reponer(50)

    # Info final
    print("=== INVENTARIO FINAL ===")
    lapiz.mostrar_info()

if __name__ == "__main__":
    main()
