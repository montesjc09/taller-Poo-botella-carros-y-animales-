class Botella:

    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseño = diseño
        self.tapa = tapa
        self.grabados = grabados
        self.contenido = None

    def contener_liquido(self, liquido):
        self.contenido = liquido
        return f"La botella ahora contiene {liquido}."

    def facilitar_vertido(self):
        if self.contenido:
            return f"Vertiendo {self.contenido}"
        else:
            return "La botella está vacía."

    def cierre_hermetico(self):
        return "La botella tiene un cierre hermético."

    def transportar(self):
        return "La botella es fácil de transportar."

    def compatibilidad_bebidas(self, tipo):
        if tipo.lower() in ["caliente", "fría"]:
            return f"Compatible con bebidas {tipo}."
        else:
            return "Tipo de bebida no reconocido."

    def reutilizar(self):
        return "La botella puede ser reutilizada."

    def mostrar_transparencia(self):
        return f"La botella es {'transparente' if self.material == 'plástico' else 'opaca'}."

    def almacenar(self):
        if self.contenido:
            return f"El contenido ({self.contenido}) está almacenado correctamente."
        else:
            return "No hay nada almacenado."
        
    def mostrar_info(self):
        print(f"material: {self.material}")
        print(f"capacidad: {self.capacidad}")
        print(f"forma: {self.forma}")
        print(f"diseño: {self.diseño}") 
        print(f"tapa: {self.tapa}")
        print(f"grabados: {self.grabados}")
        print(f"contenido: {self.contenido}")