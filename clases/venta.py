from datetime import datetime

class Venta:
    def __init__(self, cliente, lista_de_productos):
        self.cliente = cliente
        self.lista_de_productos = lista_de_productos
        self.fecha = datetime.now()         # Atributo privado, se accede por un método público
        self.total = self.calcular_total()  # Atributo privado, se accede por un método público

    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_de_productos)  # Sumatoria de precios # No me quedo muy claro #
    
    def registrar_venta(self):
        self.cliente.registrar_compra(self)  # El método registrar_compra se hereda de la clase Cliente.
        return f"Venta registrada: {self.mostrar_informacion()}"
    
    def mostrar_informacion(self):
        productos = ", ".join([producto.nombre for producto in self.lista_de_productos]) # Devuelve la ista de productos como un string
                                                                                         # Cada producto separado por comas
        return f"Cliente: {self.cliente.nombre}, Productos: {productos}, Total: {self.total}"
    
    
