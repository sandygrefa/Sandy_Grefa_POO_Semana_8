from modelos.bebida import Bebida
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    """Muestra las opciones principales del sistema."""
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def solicitar_precio() -> float:
    """Solicita un precio válido mayor que cero."""
    while True:
        try:
            precio = float(input("Precio: "))

            if precio > 0:
                return precio

            print("El precio debe ser mayor que cero.")
        except ValueError:
            print("Ingrese un valor numérico válido.")


def registrar_producto(restaurante: Restaurante) -> None:
    """Solicita los datos y registra un producto."""
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    precio = solicitar_precio()

    producto = Producto(
        codigo,
        nombre,
        categoria,
        precio
    )

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("No se pudo registrar: el código ya existe.")


def registrar_bebida(restaurante: Restaurante) -> None:
    """Solicita los datos y registra una bebida."""
    print("\n--- REGISTRAR BEBIDA ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    precio = solicitar_precio()
    tamano = input("Tamaño: ").strip()

    bebida = Bebida(
        codigo,
        nombre,
        categoria,
        precio,
        tamano
    )

    if restaurante.registrar_producto(bebida):
        print("Bebida registrada correctamente.")
    else:
        print("No se pudo registrar: el código ya existe.")


def registrar_cliente(restaurante: Restaurante) -> None:
    """Solicita los datos y registra un cliente."""
    print("\n--- REGISTRAR CLIENTE ---")

    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    cliente = Cliente(
        identificacion,
        nombre,
        correo
    )

    if restaurante.registrar_cliente(cliente):
        print("Cliente registrado correctamente.")
    else:
        print(
            "No se pudo registrar: "
            "la identificación ya existe."
        )


def listar_productos(restaurante: Restaurante) -> None:
    """Muestra los productos registrados."""
    print("\n--- PRODUCTOS REGISTRADOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for informacion in productos:
        print(informacion)


def listar_clientes(restaurante: Restaurante) -> None:
    """Muestra los clientes registrados."""
    print("\n--- CLIENTES REGISTRADOS ---")

    clientes = restaurante.listar_clientes()

    if not clientes:
        print("No existen clientes registrados.")
        return

    for informacion in clientes:
        print(informacion)


def main() -> None:
    """Ejecuta el menú interactivo del sistema."""
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            registrar_bebida(restaurante)

        elif opcion == "3":
            registrar_cliente(restaurante)

        elif opcion == "4":
            listar_productos(restaurante)

        elif opcion == "5":
            listar_clientes(restaurante)

        elif opcion == "6":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
