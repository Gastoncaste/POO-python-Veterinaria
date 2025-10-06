from datetime import datetime


class Venta:
    def __init__(self, cliente, lista_de_productos):
        self.cliente = cliente
        self.lista_de_productos = lista_de_productos
        self.fecha = datetime.now() # Fecha y hora de la venta actual
        self.total = self.calcular_total()


    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_de_productos) # Suma los precios de todos los productos
    
    def registrar_venta(self):
        self.cliente.registrar_compra(self) # Registra la venta en el historial del cliente
        return f"Venta registrada: {self.mostrar_informacion()}" # Retorna la información de la venta
    
    def mostrar_informacion(self):
        productos = ', '.join([producto.nombre for producto in self.lista_de_productos]) # Lista de nombres de productos, unimos los productos con comas
        return f"Cliente: {self.cliente.nombre}, Productos: {productos}, Total: $ {self.total}"

