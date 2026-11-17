#!/usr/bin/env python3
"""
reto01_cpus.py — Número de CPU válido, también ante texto.

Versión del reto 2 de la UD2 que no se detiene si se teclea algo que no es
un número. Los intentos con texto también cuentan.
"""

intentos = 0
num_cpus = -1

while True:
    intentos = intentos + 1
    try:
        num_cpus = int(input("Número de CPU (entre 1 y 128): "))#Si no es un número que pueda convertir a entero, salta la excepción Ej: ocho
    except ValueError:
        print("Tiene que ser un número entero")
        continue #Volvemos al principio del while
    except KeyboardInterrupt:
        print("Has cancelado el programa")
        break #Salimos del while 
        
    if num_cpus < 1 or num_cpus > 128:
        print("Valor de CPUs fuera del rango")
    else: #Si ha dado un número correcto, que se salga del bucle while
        break
if(num_cpus != "-1"):
    print(f"Registradas {num_cpus} CPUs en {intentos} intento(s)")