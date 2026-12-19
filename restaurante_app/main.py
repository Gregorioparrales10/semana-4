from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

def main() -> None:
    restaurante = Restaurante("Sabor del Pacífico")

    # 1. Crear y registrar productos
    ceviche = Producto("P01", "Ceviche mixto", "Entrada", 8.50)
    arroz = Producto("P02", "Arroz con camarón", "Plato fuerte", 11.00)
    limonada = Producto("B01", "Limonada natural", "Bebida", 2.50)

    for prod in (ceviche, arroz, limonada):
        restaurante.registrar_producto(prod)

    # 2. Crear y registrar clientes
    cliente1 = Cliente("0912345678", "Camila Vera", mesa=4)
    cliente2 = Cliente("0987654321", "Mateo Andrade", mesa=None)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # 3. Registrar consumos mediante el servicio
    restaurante.asignar_pedido("0912345678", "P01", 1)
    restaurante.asignar_pedido("0912345678", "B01", 2)
    restaurante.asignar_pedido("0987654321", "P02", 1)

    # 4. Mostrar información organizada
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes_y_cuentas()

if __name__ == "__main__":
    main()