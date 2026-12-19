from modelos.producto import Producto

class Cliente:
    """Representa a una persona que realiza o consume pedidos en el restaurante."""

    def __init__(self, cedula_o_id: str, nombre: str, mesa: int | None = None):
        self.id_cliente = cedula_o_id
        self.nombre = nombre
        self.mesa = mesa
        # Lista de tuplas: (Producto, cantidad)
        self.consumos: list[tuple[Producto, int]] = []

    def agregar_consumo(self, producto: Producto, cantidad: int = 1) -> None:
        """Registra un producto consumido por el cliente."""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        if not producto.disponible:
            raise ValueError(f"El producto '{producto.nombre}' no está disponible.")
        self.consumos.append((producto, cantidad))

    def calcular_total(self) -> float:
        """Calcula el subtotal acumulado del cliente."""
        return sum(producto.precio * cantidad for producto, cantidad in self.consumos)

    def __str__(self) -> str:
        mesa_txt = f"Mesa {self.mesa}" if self.mesa is not None else "Para llevar"
        return f"Cliente {self.nombre} (ID: {self.id_cliente}) - {mesa_txt} | Total: ${self.calcular_total():.2f}"