class Mascota:
    def __init__(self, nombre, edad, salud, precio): #constructor
        self.nombre = nombre
        self.edad = edad
        self.salud = salud
        self.precio = precio
    
    def actualizar_informacion(self,edad=None, salud=None, precio=None):
        if edad:            #para actualizar información de la mascota
            self.edad = edad
        if salud:
            self.salud = salud
        if precio:
            self.precio = precio

    def mostrar_informacion(self): #para mostrar la información de la mascota
        return f"Mascota: {self.nombre}, Edad: {self.edad}, Salud: {self.salud}, Precio: ${self.precio}"
    
class Perro(Mascota): #clase hija de Mascota
    def __init__(self, nombre, edad, salud, precio, 
                 raza, nivel_de_energia): #propios de Perro 
        super().__init__(nombre, edad, salud, precio) #llama al constructor de la clase padre
        self.raza = raza
        self.nivel_de_energia = nivel_de_energia

    def mostrar_caracteristicas(self): #muestra las características del perro
        return f"Raza: {self.raza}, Nivel de Energía: {self.nivel_de_energia}"
    
class Gato(Mascota): #clase hija de Mascota
    def __init__(self, nombre, edad, salud, precio, 
                 raza, independencia): #propios de Gato
        super().__init__(nombre, edad, salud, precio) #llama al constructor de la clase padre
        self.raza = raza
        self.independencia = independencia

    def mostrar_caracteristicas(self): #muestra las características del gato
        return f"Color: {self.raza}, Nivel de Independencia: {self.independencia}"
    
    
