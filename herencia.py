# Clase padre
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Persona: {self.nombre}, Edad: {self.edad}"

# Clase hija (hereda de Persona)
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad) # Hereda de Persona
        self.carrera = carrera

    def __str__(self):
        return f"Estudiante: {self.nombre}, Edad: {self.edad}, Carrera: {self.carrera}"

# Objetos
persona1 = Persona("Carlos", 40)
estudiante1 = Estudiante("María", 20, "Diseño Web")

print(persona1)
print(estudiante1)
