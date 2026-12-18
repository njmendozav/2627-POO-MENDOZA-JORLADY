# Sistema de Gestion de Restaurante

**Estudiante:** Nicol Jorlady Mendoza Velez

## Descripcion del proyecto

Este proyecto consiste en un sistema basico de gestion de restaurante desarrollado en Python utilizando Programacion Orientada a Objetos (POO).

El programa permite registrar productos como platos y bebidas, registrar clientes y mostrar la informacion almacenada.

## Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
├── main.py
└── README.md
```

## Descripcion de los archivos

- **producto.py:** contiene la clase Producto, con nombre, precio y categoria.
- **cliente.py:** contiene la clase Cliente, con nombre y cedula.
- **restaurante.py:** administra los productos y clientes registrados.
- **main.py:** ejecuta el programa y muestra la informacion del restaurante.

## Conceptos aplicados

- Programacion Orientada a Objetos.
- Clases y objetos.
- Constructores `__init__()`.
- Atributos y metodos.
- Metodo especial `__str__()`.
- Importacion de modulos.
- Organizacion modular.

## Reflexion

La organizacion modular permite dividir un programa en diferentes archivos, facilitando su comprension, mantenimiento y modificacion. Ademas, separar las responsabilidades ayuda a mantener un codigo ordenado y facilita el trabajo con Programacion Orientada a Objetos.