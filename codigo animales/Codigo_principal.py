from Clase_hija_1 import Animal_Terrestre
from Clase_hija_2 import Animal_Aereo

tigre = Animal_Terrestre("Tigre", 5, "Selva", "Carnívoro", "Grande", "Naranja", 25.00)
aguila = Animal_Aereo("Águila", 3, "Montañas", "Carnívoro", "Mediana", "Café", "resistentes")

tigre.mostrar_info()
tigre.moverse()
tigre.correr()
tigre.rugir()
tigre.comunicacion()
tigre.alimentarse()
tigre.descanso()

aguila.mostrar_info()
aguila.volar()
aguila.cantar()
aguila.moverse()
aguila.comunicacion()
aguila.alimentarse()
aguila.descanso() 