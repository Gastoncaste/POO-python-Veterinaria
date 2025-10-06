class Cliente:
    def __init__(self, nombre, direccion, telefono): # Inicializa los atributos del cliente
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.historial_compras = []

    def actualizar_informacion(self, direccion=None, telefono=None): # Permite actualizar la información del cliente
        if direccion:
            self.direccion = direccion
        if telefono:
            self.telefono = telefono

    def registrar_compra(self, compra): # Registra una nueva compra en el historial
        self.historial_compras.append(compra) # Agrega la compra al historial, append es un método de listas en Python

    def mostrar_informacion(self): # Muestra la información del cliente
        return f"Cliente: {self.nombre}, Dirección: {self.direccion}, Teléfono: {self.telefono}"