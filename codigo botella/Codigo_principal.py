from Clase_hija_1 import Botella_Plastica
from Clase_hija_2 import Botella_Vidrio


botella_plastica= Botella_Plastica("plastico", "600 ml", "cilíndrica", "lisa", "rosca", "grabados", "reciclable")
                                  
botella_vidrio = Botella_Vidrio("vidrio ", "750 ml", "recta", "decorada", "corcho", "ninguno", "verde")

botella_plastica.mostrar_info()
botella_plastica.contener_liquido("agua")
botella_plastica.facilitar_vertido()
botella_plastica.cierre_hermetico()
botella_plastica.transportar()
botella_plastica.compatibilidad_bebidas("fria")
botella_plastica.reutilizar()
botella_plastica.mostrar_transparencia()
botella_plastica.almacenar()
botella_plastica.aplastar()
botella_plastica.mostrar_reciclaje()

botella_vidrio.mostrar_info()
botella_vidrio.contener_liquido("cafe")
botella_vidrio.facilitar_vertido()
botella_vidrio.cierre_hermetico()
botella_vidrio.transportar()
botella_vidrio.compatibilidad_bebidas("caliente")
botella_vidrio.reutilizar()
botella_vidrio.mostrar_transparencia()
botella_vidrio.almacenar()
botella_vidrio.esterilizar()
botella_vidrio.mostrar_color()