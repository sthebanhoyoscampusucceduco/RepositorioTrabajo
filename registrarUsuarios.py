__author__="Stheban Danilo Hoyos Villota"
__license__="GPL"
__verion__="1.0.0"
__email__="stheban.hoyos@campusucc.edu.co"

class registrarUsuarios:
    nombre= ""
    apellido= ""
    id= ""
    correoElectronico= ""
    #######################
    # Constructor
    #######################

    __method__= "registrarUsuarios"
    __params__= "ninguno"
    __returns__= "nombre, apellido, id, correoElectronico"
    __description__= "metodo que servi para registrar usuarios del colegio"
    def registrarUsuarios(self):
        self.nombre= input("Ingrese su nombre: ")
        self.apellido= input("Ingrese su apellido: ")
        self.id= input("Ingrese su identificacion: ")
        self.correoElectronico= input("Ingrese su correo electronico: ")
        print("Usuario registrado con exito")
        return self.nombre, self.apellido, self.id, self.correoElectronico