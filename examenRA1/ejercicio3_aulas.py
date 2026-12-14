#!/usr/bin/env python3
"""Escribe un script ejercicio3_aula.py, parecido a la práctica 3 de la UD2, que muestre los nom‐
bres de los equipos de un aula:
1. Pide cuántos equipos tiene el aula. Si no está entre 1 y 30, avisa y termina.
2. Pide el número del equipo que está averiado, o 0 si no hay ninguno.
3. Muestra los nombres de los equipos, uno por línea (pc-1, pc-2…), sin el averiado, y al final
cuántos equipos quedan disponibles.
Si se teclea un texto donde va un número, el script avisa y termina sin mensaje de error. Ctrl+C lo
termina en cualquier momento con el mensaje «Programa terminado». El script se tiene que poder
ejecutar como un comando: ./ejercicio3_aula.py."""
disponibles = 0
try:

    equipos = int(input("Equipos del aula: "))
    if equipos < 1 or equipos > 30:
        print("Tiene que ser entre 1 y 30")
    else:
        averiado = int(input("Equipo averiado (0 si ninguno)"))
        for numero in range(1, equipos + 1):
            if numero == averiado:
                continue
            print(f"pc-{numero}")
            disponibles +=1

        print(f"Equipos disponibles: {disponibles}")

except ValueError:
    print("Tiene que ser un número entero")
except KeyboardInterrupt:
    print()
    print("Programa terminado")