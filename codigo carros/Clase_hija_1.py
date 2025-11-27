from Clase_padre import Vehiculo

class Auto(Vehiculo):
    def _init_(self, modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible, tipo_auto):
        super()._init_(modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible)
        self.tipo_auto = tipo_auto  

    def abrir_maletero(self):
        return f"El maletero del {self.modelo} ({self.tipo_auto}) esta abierto."
    
    def mostrar_info(self):
        super().mostrar_info()
        print(f"tipo auto: {self.tipo_auto}")
    
    