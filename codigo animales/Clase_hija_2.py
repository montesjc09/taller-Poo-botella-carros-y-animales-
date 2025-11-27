from Clase_padre import Ser_vivo

class Animal_Aereo(Ser_vivo):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color, tipo_plumas):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.tipo_plumas = tipo_plumas

    def volar(self):
        return f"El {self.nombre} vuela alto hasta  metros "

    def cantar(self):
        return f"El {self.nombre} canta dulcemente entre los árboles "
    
    def mostra_info(self):
        super().mostrar_info()
        print(f"tipo plumas: {self.tipo_plumas}")