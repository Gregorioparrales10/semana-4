from modelos.cliente import Cliente
from modelos.producto import Producto

class Restaurante:
    """Administra el menú, los clientes y la asignación de pedidos."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: dict[str, Producto] = {}
        self.clientes: dict[str, Cliente] = {}

    def registrar_producto(self, producto: Producto) -> None:
        """Agrega o actualiza un producto en el catálogo."""
        self.productos[producto.codigo] = producto

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema."""
        self.clientes[cliente.id_cliente] = cliente

    def asignar_pedido(self, id_cliente: str, codigo_producto: str, cantidad: int = 1) -> None:
        """Vincula un producto del menú al consumo de un cliente registrado."""
        if id_cliente not in self.clientes:
            raise KeyError(f"Cliente '{id_cliente}' no encontrado.")
        if codigo_producto not in self.productos:
            raise KeyError(f"Producto '{codigo_producto}' no encontrado.")

        cliente = self.clientes[id_cliente]
        producto = self.productos[codigo_producto]
        cliente.agregar_consumo(producto, cantidad)

    def mostrar_menu(self) -> None:
        """Imprime el catálogo de productos en consola."""
        print(f"\n=== MENÚ - {self.nombre} ===")
        for producto in self.productos.values():
            print(f"  {producto}")

    def mostrar_clientes_y_cuentas(self) -> None:
        """Imprime los clientes registrados y el detalle de sus consumos."""
        print(f"\n=== CLIENTES Y CUENTAS - {self.nombre} ===")
        for cliente in self.clientes.values():
            print(f"  {cliente}")
            for producto, cantidad in cliente.consumos:
                subtotal = producto.precio * cantidad
                print(f"    - {cantidad}x {producto.nombre} (${subtotal:.2f})")