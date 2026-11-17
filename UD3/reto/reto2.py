#!/usr/bin/env python3
"""
Pedir el porcentaje de ocupación de un disco y mostrar su estado: VERDE si está por debajo del 70 %, AMARILLO si está entre el 70 % y el 90 %, ambos incluidos, y ROJO si supera el 90 %.
"""
while True:
    #Mucho código....
    
    try:
        porcentaje = float(input("Porcentaje de disco ocupado: "))
    except ValueError:
        print("Tiene que ser un número, nada de letras (Ej: 45.8)")
        continue #Vuelve al principio del bucle y no sigue leyendo

    if porcentaje > 100 or porcentaje <= 0:
        print("No puede ser menor que 0 o mayor que 100, no tiene sentido, porque es un %")
        continue
    elif porcentaje > 90:
        print("ROJO")
    elif porcentaje > 70:
        print("AMARILLO")
    elif porcentaje > 0:
        print("VERDE")
        

#Ya se que ha terminado con un color, salgo del while
    break
