# Clase que representa un producto del restaurante

class Producto:
    def __init__(self, nombre_producto: str, precio: float, cantidad_disponible: int, disponible: bool):
        self.nombre_producto = nombre_producto
        self.precio = precio
        self.cantidad_disponible = cantidad_disponible
        self.disponible = disponible

    def __str__(self):
        return (
            f"Producto: {self.nombre_producto} | "
            f"Precio: ${self.precio:.2f} | "
            f"Cantidad: {self.cantidad_disponible} | "
            f"Disponible: {self.disponible}"
        )