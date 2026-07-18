# Sistema de restaurante — Semana 8

## Estudiante

**Sandy Yarina Grefa Alvarado**

## Descripción del sistema

Este proyecto implementa un sistema de restaurante desarrollado con Programación Orientada a Objetos en Python. Permite registrar productos, bebidas y clientes mediante un menú interactivo, listar la información y evitar códigos e identificaciones repetidos.

## Estructura del proyecto

- `restaurante_app/modelos/producto.py`: clase Producto.
- `restaurante_app/modelos/bebida.py`: clase Bebida que hereda de Producto.
- `restaurante_app/modelos/cliente.py`: clase Cliente.
- `restaurante_app/servicios/restaurante.py`: registro, validación y listado.
- `restaurante_app/main.py`: menú e interacción con el usuario.

## Principios SOLID aplicados

### SRP
Cada clase mantiene una responsabilidad específica.

### OCP
Bebida amplía Producto mediante herencia sin modificar la lógica de Restaurante.

### LSP
Bebida puede utilizarse donde se espera un Producto y ambos se almacenan en la misma lista.

## Ejecución

```bash
cd restaurante_app
python main.py
```

## Reflexión

Los principios SOLID permiten organizar mejor las responsabilidades, reutilizar código y ampliar el sistema sin modificar su funcionamiento general.
