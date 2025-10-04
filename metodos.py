# Clase Producto
class Producto:
    # Método especial constructor
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    # Método especial que devuelve una cadena legible
    def __str__(self):
        return f"""
Producto:
Nombre = {self.nombre}
Precio = S/. {self.precio}
Stock = {self.stock} unidades
"""
    # Método especial que devuelve información técnica
    def __repr__(self):
        return f"""
Nombre = {self.nombre} (str) not null
Precio = {self.precio} (float) not null
Stock = {self.stock} (int) not null
"""
    # Método normal de la clase
    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return f"Venta realizada. Quedan {self.stock} unidades."
        else:
            return "No hay stock suficiente."
# Creando objeto
producto1 = Producto("Laptop Lenovo", 2500.50, 10)
print(producto1)        # Llama a __str__
print(repr(producto1))  # Llama a __repr__
print(producto1.vender(3))
