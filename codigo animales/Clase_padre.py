class Ser_vivo:
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    def moverse(self):
        return f"{self.nombre} se está moviendo "

    def comunicacion(self):
        return f"{self.nombre} está comunicándose con otros seres vivos "

    def alimentarse(self):
        return f"{self.nombre} está comiendo su dieta {self.dieta} "

    def descanso(self):
        return f"{self.nombre} está descansando "

    def mostrar_info(self):
        print(f"nombre: {self.nombre}")
        print (f"edad: {self.edad}")
        print (f"habitat: {self.habitat}")
        print (f"Dieta: {self.dieta}")
        print (f"Tamaño: {self.tamaño}")
        print (f"Color: {self.color}")
       