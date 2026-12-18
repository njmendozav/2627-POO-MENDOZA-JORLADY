# Clase que representa a un cliente del restaurante
class Cliente:

    # Constructor de la clase
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    # Metodo para mostrar la informacion del cliente
    def __str__(self):
        return f"Cliente: {self.nombre} | Cedula: {self.cedula}"