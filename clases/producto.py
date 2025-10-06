class Producto:
    def __init__(self, nombre, categoria, precio, cantidad): # Inicializa los atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.cantidad = cantidad

    def actualizar_cantidad(self, cantidad): # Permite actualizar la cantidad del producto
        self.cantidad = cantidad # Asigna la nueva cantidad al atributo cantidad, setter    

    def actualizar_precio(self, precio): # Permite actualizar el precio del producto
        self.precio = precio # Asigna el nuevo precio al atributo precio, setter

    def mostrar_informacion(self): # Muestra la información del producto
        return f"Producto: {self.nombre}, Categoría: {self.categoria}, Precio: {self.precio}, Cantidad: {self.cantidad}"
# Devuelve una cadena con la información del producto, getter

