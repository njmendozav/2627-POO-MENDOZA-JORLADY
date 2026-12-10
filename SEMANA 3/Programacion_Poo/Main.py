# Sistema de gestion de mascotas
# Programa principal utilizando POO

# Importar la clase Mascota
from mascota import Mascota

print("SISTEMA DE REGISTRO DE MASCOTAS")

# Crear el primer objeto
mascota1 = Mascota("Max", "Perro", 3)

# Crear el segundo objeto
mascota2 = Mascota("Michi", "Gato", 2)

# Mostrar informacion de la primera mascota
print("\n===== PRIMERA MASCOTA =====")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostrar informacion de la segunda mascota
print("\n===== SEGUNDA MASCOTA =====")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()