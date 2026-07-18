from modelos.producto import Producto


class Bebida(Producto):
    """Representa una bebida del restaurante."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamano: str
    ) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano = tamano

    def mostrar_informacion(self) -> str:
        """Devuelve la información específica de la bebida."""
        return (
            f"Código: {self.codigo} | "
            f"Bebida: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Tamaño: {self.tamano} | "
            f"Precio: ${self.precio:.2f}"
        )
