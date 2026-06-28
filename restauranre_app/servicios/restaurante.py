# Clase que administra productos y clientes

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante = nombre_restaurante
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto):
        self.lista_productos.append(producto)

    def agregar_cliente(self, cliente: Cliente):
        self.lista_clientes.append(cliente)

    def mostrar_productos(self):
        print("\nPRODUCTOS REGISTRADOS")
        for producto in self.lista_productos:
            print(producto)

    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS")
        for cliente in self.lista_clientes:
            print(cliente)