class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, disponible: bool = True):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = float(precio)
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza si el producto puede pedirse."""
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"