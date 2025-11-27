from Clase_padre import Vehiculo

class Camioneta(Vehiculo):
    def _init_(self, modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible, capacidad_carga):
        super()._init_(modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible)
        self.capacidad_carga = capacidad_carga 

    def activar_traccion_4x4(self):
        return f"La traccion 4x4 de la camioneta {self.modelo} esta activada."
    
    def mostrar_info(self):
        super().mostrar_info()
        print(f"capacidad carga: {self.capacidad_carga}")
