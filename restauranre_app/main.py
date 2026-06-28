# Punto de arranque del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear restaurante
restaurante_principal = Restaurante("Restaurante Amazónico")

# Crear productos
producto_1 = Producto("Parrillada Individual", 8.50, 20, True)
producto_2 = Producto("Limonada Rosada", 2.25, 35, True)

# Crear clientes
cliente_1 = Cliente("Alex Toaquiza", 29, "alex@email.com", True)
cliente_2 = Cliente("Fatima Alava", 30, "fatima@email.com", False)

# Agregar productos
restaurante_principal.agregar_producto(producto_1)
restaurante_principal.agregar_producto(producto_2)

# Agregar clientes
restaurante_principal.agregar_cliente(cliente_1)
restaurante_principal.agregar_cliente(cliente_2)

# Mostrar información
print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")
print(f"Nombre del restaurante: {restaurante_principal.nombre_restaurante}")

restaurante_principal.mostrar_productos()
restaurante_principal.mostrar_clientes()