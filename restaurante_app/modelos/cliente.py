class Cliente:
    """Representa un cliente registrado en el restaurante."""

    def __init__(
        self,
        identificacion: str,
        nombre: str,
        correo: str
    ) -> None:
        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    def mostrar_informacion(self) -> str:
        """Devuelve la información del cliente."""
        return (
            f"Identificación: {self.identificacion} | "
            f"Cliente: {self.nombre} | "
            f"Correo: {self.correo}"
        )
