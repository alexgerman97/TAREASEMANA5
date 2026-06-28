# Sistema de Gestión de Restaurante

## Descripción

Este proyecto fue desarrollado en Python utilizando Programación Orientada a Objetos (POO).

El sistema permite registrar productos y clientes de un restaurante mediante clases, objetos y listas. Además, se aplican conceptos fundamentales como constructores, métodos, importaciones entre módulos y organización modular del código.

## Estructura del Proyecto

restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md

## Clases Implementadas

### Producto
Representa un producto disponible en el restaurante.

Atributos:
- nombre_producto (str)
- precio (float)
- cantidad_disponible (int)
- disponible (bool)

### Cliente
Representa un cliente registrado en el sistema.

Atributos:
- nombre_cliente (str)
- edad (int)
- correo_electronico (str)
- cliente_frecuente (bool)

### Restaurante
Administra las listas de productos y clientes registrados.

Funciones principales:
- Agregar productos.
- Agregar clientes.
- Mostrar información registrada.

## Tecnologías Utilizadas

- Python 3
- Programación Orientada a Objetos (POO)
- Visual Studio Code

## Ejecución

Para ejecutar el programa:

```bash
python main.py
```

## Autor

Alex German Toaquiza Valiente

Universidad Estatal Amazónica