from mascota  import Mascota

if __name__ == "__main__":
    # Crear al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 4)
    mascota2 = Mascota("Leoncio", "Gato", 2)

    # Mostrar información y sonidos
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()