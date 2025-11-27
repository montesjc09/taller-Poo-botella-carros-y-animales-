from Clase_padre import Botella
 
class Botella_Plastica(Botella):
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados, reciclable):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.reciclable = reciclable

    def aplastar(self):
        return "La botella plástica puede ser aplastada para reciclar."

    def mostrar_reciclaje(self):
        return f"¿Es reciclable?: {'Sí' if self.reciclable else 'No'}"
    
    def mostrar_info(self):
        super().mostrar_info()
        print(f"reciclabe: {self.reciclable}")
 