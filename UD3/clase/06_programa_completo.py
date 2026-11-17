#!/usr/bin/env python3

"""
06_programa_completo.py — Selección, repetición y excepciones juntas.

Menú con dos cálculos de red:
  1. Equipos que caben en una red según su prefijo (/24, /16…).
  2. Tiempo que tarda en copiarse un archivo por la red.
Los datos se validan, ningún error detiene el programa y Ctrl+C lo termina
de forma ordenada.
"""
try:
    while True:#Se ejecuta infinito
        print()#Imprime una linea en blanco
        print("====MENÚ ADMINISTRACIÓN====")#
        print("1. Equipos de una red")
        print("2. Tiempo de copia")
        print("3. Salir")
        opcion = input("Opción: ")

        if opcion == "3":
            print("Hasta luego!")
            break
        if opcion == "1":
            try:
                prefijo = int(input("Prefijo de red (sin barra): "))
                equipos = ( 2 ** (32 - prefijo) ) - 2 #quitamos la dirección de red y de difusión
                print(f"Una red /{prefijo} adminte {equipos} equipos")
            except ValueError:
                print("El prefijo tiene que ser SOLO un número entero")
            except KeyboardInterrupt:
                print()
                break
        elif opcion == "2":
            try:
                tamano_mb = float(input("Tamaño del archivo en MB: "))
                velovidad_mbps = float(input("Velocidad de la red en Mbps: "))
                segundos = tamano_mb * 8 / velovidad_mbps
                print(f"La copia tarda unos {segundos} segundos (aprox)")
            except ValueError:
                print("El tamaño o la velocidad tiene que ser un número entero o con decimales (87.56)")
            except KeyboardInterrupt:
                    print()
                    break
        else:
            print("Opción no válida de mi menú")
except KeyboardInterrupt:
    print()