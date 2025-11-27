from Clase_padre import Botella

class Botella_Vidrio(Botella):
    def __init__(self,material,  capacidad, forma, diseño, tapa, grabados, color):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.color = color

    def esterilizar(self):
        return "La botella de vidrio puede esterilizarse con agua caliente."

    def mostrar_color(self):
        return f"El color del vidrio es {self.color}."
    
    def mostrar_info(self):
         super().mostrar_info()
         print(f"color: {self.color}")
    