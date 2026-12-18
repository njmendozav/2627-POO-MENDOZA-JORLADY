# Importamos las clases Producto y Cliente
from modelos.producto import Producto
from modelos.cliente import Cliente


# Clase que administra el restaurante
class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Metodo para agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Metodo para agregar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Metodo para mostrar los productos y clientes
    def mostrar_informacion(self):
        print("RESTAURANTE:", self.nombre)

        print("\nPRODUCTOS REGISTRADOS:")
        for producto in self.productos:
            print(producto)

        print("\nCLIENTES REGISTRADOS:")
        for cliente in self.clientes:
            print(cliente)