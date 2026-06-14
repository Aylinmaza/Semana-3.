# registrar informacion de la mascota

def registrar_mascota():
    nombre = input ("Ingrese el nombre de la mascota")
    especie = input ("Ingrese la especie de la mascota")
    edad = input ("Ingrese la edad de la mascota")
    return nombre, especie, edad

# mostrar informacion de la mascota
def mostrar_mascota(nombre, especie, edad):
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad}")
# programa principal

nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)