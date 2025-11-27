class Vehiculo:
    
    def _init_(self, modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.numero_puertas = numero_puertas
        self.capacidad_pasajeros = capacidad_pasajeros
        self.tipo_combustible = tipo_combustible

    def arrancar(self):
        return f"El vehiculo {self.modelo} esta arrancando."

    def apagar(self):
        return f"El vehiculo {self.modelo} se ha apagado."

    def acelerar(self):
        return f"El vehiculo {self.modelo} esta acelerando."

    def frenar(self):
        return f"El vehiculo {self.modelo} esta frenando."

    def direccionar(self, direccion):
        return f"El vehiculo {self.modelo} gira hacia la {direccion}."

    def climatizar(self, temperatura):
        return f"El sistema de climatizacion esta ajustado a {temperatura} C."

    def sistema_seguridad(self):
        return "El sistema de seguridad esta activado."

    def encender_luces(self):
        return "Las luces han sido encendidas."

    def abrir_ventanas(self):
        return "Las ventanas se han abierto."

    def ajustar_espejos(self):
        return "Los espejos han sido ajustados."
    
    def mostrar_info(self):
        print(f"modelo: {self.modelo}")
        print(f"color: {self.color}")
        print(f"motor: {self.motor}")
        print(f"numero puertas: {self.numero_puertas}")
        print(f"capacidad pasajeros: {self.capacidad_pasajeros}")
        print(f"tipo combustible: {self.tipo_combustible}")