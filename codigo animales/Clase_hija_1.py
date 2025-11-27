from Clase_padre import Ser_vivo

class Animal_Terrestre(Ser_vivo):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color, velocidad):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.velocidad = velocidad

    def correr(self):
        return f"El {self.nombre} corre con sus patas a una velocidad de {self.velocidad} km/h "

    def rugir(self):
        return f"El {self.nombre} ruge con fuerza "
    
    def mostrar_info(self):
        super().mostrar_info()
        print(f"velocidad: {self.velocidad}")