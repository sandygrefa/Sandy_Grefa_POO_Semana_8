from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra los productos y clientes del restaurante."""

    def __init__(self) -> None:
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un producto si su código no está repetido."""
        if any(
            producto_registrado.codigo == producto.codigo
            for producto_registrado in self.productos
        ):
            return False

        self.productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registra un cliente si su identificación no está repetida."""
        if any(
            cliente_registrado.identificacion == cliente.identificacion
            for cliente_registrado in self.clientes
        ):
            return False

        self.clientes.append(cliente)
        return True

    def listar_productos(self) -> list[str]:
        """Devuelve la información de todos los productos registrados."""
        return [
            producto.mostrar_informacion()
            for producto in self.productos
        ]

    def listar_clientes(self) -> list[str]:
        """Devuelve la información de todos los clientes registrados."""
        return [
            cliente.mostrar_informacion()
            for cliente in self.clientes
        ]
