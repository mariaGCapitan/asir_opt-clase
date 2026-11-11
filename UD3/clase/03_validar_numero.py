#!/usr/bin/env python3

"""
El porcentaje de ocupación de un disco, pedido hasta que es un número entre 0 y 100, con los límites en constantes.
"""
MINIMO = 0
MAXIMO = 100

while True:
    try:
        porcentaje = float(input(f"Ocupación del disco {MINIMO}-{MAXIMO} :"))#Input también puede tener texto y valores de variables
            #if porcentaje <= MINIMO and porcentaje >= MAXIMO:
        if MINIMO <= porcentaje <= MAXIMO:
            print("Está dentro del rango")
            break
        else:
            print("Está fuera del rango")
    except ValueError:
        print("Tiene que ser un número")
        continue
    except KeyboardInterrupt:
        print("No quieres seguir, has cancelado.")
        break



print("Ocupación registrada con éxito")