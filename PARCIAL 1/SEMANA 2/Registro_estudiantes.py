# Programa: Registro de Estudiantes
# Asignatura: Programacion Orientada a Objetos

# Definicion de la clase
class Estudiante:

    # Constructor de la clase
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    # Metodo para presentar al estudiante
    def presentarse(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    # Metodo para mostrar la actividad academica
    def estudiar(self, asignatura):
        print(self.nombre, "esta estudiando", asignatura)


# Creacion de dos objetos
estudiante1 = Estudiante("Ana", 20, "Ingenieria en Sistemas")
estudiante2 = Estudiante("Carlos", 22, "Administracion")

# Utilizacion del primer objeto
print("===== ESTUDIANTE 1 =====")
estudiante1.presentarse()
estudiante1.estudiar("Programacion Orientada a Objetos")

# Utilizacion del segundo objeto
print("\n===== ESTUDIANTE 2 =====")
estudiante2.presentarse()
estudiante2.estudiar("Base de Datos")