# Clase que representa un cliente registrado

class Cliente:
    def __init__(self, nombre_cliente: str, edad: int, correo_electronico: str, cliente_frecuente: bool):
        self.nombre_cliente = nombre_cliente
        self.edad = edad
        self.correo_electronico = correo_electronico
        self.cliente_frecuente = cliente_frecuente

    def __str__(self):
        return (
            f"Cliente: {self.nombre_cliente} | "
            f"Edad: {self.edad} años | "
            f"Correo: {self.correo_electronico} | "
            f"Frecuente: {self.cliente_frecuente}"
        )