__author__="Stheban Danilo Hoyos Villota"
__license__="GPL"
__verion__="1.0.0"
__email__="stheban.hoyos@campusucc.edu.co"

class Clases:
    nombreClase= ""
    horario= ""
    docente= ""
    #######################
    # Constructor
    #######################

    __method__= "crearClase"
    __params__= "ninguno"
    __returns__= "nombreClase, horario, docente"
    __description__= "metodo que servi para crear clases del colegio"
    def crearClase(self):
        self.nombreClase= input("Ingrese el nombre de la clase: ")
        self.horario= input("Ingrese el horario de la clase: ")
        self.docente= input("Ingrese el nombre del docente: ")
        print("Clase creada con exito")
        return self.nombreClase, self.horario, self.docente 