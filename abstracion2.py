from abc import ABC, abstractmethod

# Clase abstracta
class Figura(ABC):
    @abstractmethod
    def area(self):
        pass

# Clase hija: Rectángulo
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return f"El área del rectángulo es {self.base * self.altura}"

# Clase hija: Círculo
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return f"El área del círculo es {3.14 * self.radio**2}"

# Objetos
rect = Rectangulo(5, 3)
circ = Circulo(4)

print(rect.area())
print(circ.area())
