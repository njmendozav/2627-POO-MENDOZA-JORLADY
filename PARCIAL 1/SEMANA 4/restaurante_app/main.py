# Importamos las clases necesarias
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos el objeto restaurante
mi_restaurante = Restaurante("Delicias de Casa")

# Creamos los productos
producto1 = Producto("Arroz con pollo", 3.50, "Plato principal")
producto2 = Producto("Jugo de naranja", 1.00, "Bebida")
producto3 = Producto("Hamburguesa", 4.00, "Plato principal")

# Creamos los clientes
cliente1 = Cliente("Maria Lopez", "1234567890")
cliente2 = Cliente("Carlos Perez", "0987654321")

# Agregamos los productos al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Agregamos los clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostramos la informacion del restaurante
mi_restaurante.mostrar_informacion()