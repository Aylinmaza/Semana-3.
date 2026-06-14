class Mascota:
    def __init__(self, nombre, tipo, edad):
        self.nombre = nombre
        self.tipo = tipo
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Tipo: {self.tipo}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        if self.tipo.lower() == "perro":
            print("¡Guau!")
        elif self.tipo.lower() == "gato":
            print("¡Miau!")
        else:
            print("¡Sonido característico!")