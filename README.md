# semana-4
# restaurante_app

Sistema básico de gestión de restaurante implementado en Python con Programación Orientada a Objetos (POO), enfocado en la separación de responsabilidades y en la comunicación entre módulos mediante importaciones.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

# Responsabilidad de cada módulo
modelos/producto.py: define la clase Producto (código, nombre, categoría, precio, disponibilidad y método __str__), con validación para evitar precios negativos.

modelos/cliente.py: define la clase Cliente (identificador, nombre, mesa opcional, historial de consumos, cálculo de total y método __str__).

servicios/restaurante.py: define la clase Restaurante, que administra el catálogo de productos y clientes mediante diccionarios, asigna pedidos y muestra reportes en consola.

main.py: punto de arranque que instancia el servicio, registra datos de ejemplo, asigna consumos y muestra el menú y las cuentas.
