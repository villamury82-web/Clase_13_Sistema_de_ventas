
import pandas as pd
import os
#Importar todas las funciones necesarias de los otros modulos
from datos import guardar_csv, ingresar_ventas, cargar_ventas, analiza_ventas  

#La lista que funciona como base de datos
VENTAS_DATA = []


def menu():
    global VENTAS_DATA
    while True:
        print("\n---- Menu de Gestion de Ventas -----")
        print("1. Ingresar nuevas ventas")
        print("2. Analisis de ventas todas las ventas")
        print("3. Salir")
        opcion = input("Seleccione una opcion (1-3): ")
        if opcion == '1':
            ingresar_ventas(VENTAS_DATA)
        elif opcion == '2':
            analiza_ventas(VENTAS_DATA)
        elif opcion == '3':
            VENTAS_DATA = cargar_ventas()  #Guardar datos antes de salir
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opcion no valida. Por favor, intente de nuevo.")


if __name__ == "__main__" :
    print("Bienvenido al sistema de Gestion de Ventas!")
    VENTAS_DATA = cargar_ventas()  #Cargar datos existentes si los hay
    ingresar_ventas(VENTAS_DATA) #guardar datos iniciales vacios
