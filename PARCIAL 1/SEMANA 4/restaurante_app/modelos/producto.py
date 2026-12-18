# Clase que representa un producto del restaurante
class Producto:

    # Constructor de la clase
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Metodo para mostrar la informacion del producto
    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio} | Categoria: {self.categoria}"