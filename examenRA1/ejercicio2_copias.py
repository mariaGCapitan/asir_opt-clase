#!/usr/bin/env python3
"""
ejercicio2_copias.py — Comprobaciones antes de una copia de seguridad.

Menú que se repite hasta elegir salir:
  1. Comprobar si una copia cabe en el disco de destino.
  2. Salir.
"""
num_comprobaciones = 0
try:
    while True:
        print()
        print("===== COPIAS DE SEGURIDAD =====")
        print("1. ¿Cabe la copia?")
        print("2. Tiempo de copia")
        print("3. Salir")
        opcion = input("Opción: ")

        if opcion == "3":
            break

        if opcion == "1":
            try:
                copia_gb = float(input("Tamaño de la copia en GB: "))#ocho
                libre_gb = float(input("Espacio libre en el destino en GB: "))
                if copia_gb <= libre_gb:
                    print(f"La copia cabe. Sobran {libre_gb - copia_gb:.1f} GB")
                else:
                    print(f"La copia no cabe. Faltan {copia_gb - libre_gb:.1f} GB")
            except ValueError:
                print("Los datos tienen que ser números")
            num_comprobaciones = num_comprobaciones + 1

        elif opcion == "2":
            try:
                copia_gb = float(input("Tamaño de la copia en GB:"))
                velocidad = float(input("Velocidad del disco en GB por minuto: "))
                minutos = copia_gb / velocidad
                print(f"La copia tarda {minutos:.1f} minutos")
            except ValueError:
                print("Los datos tienen que ser números")
            except ZeroDivisionError:
                print("La velocidad no puede ser 0")
        else:
            print("Opción no válida")

    print("Programa terminado")
except KeyboardInterrupt:
    print()

print(f"Comprobaciones de tamaño hechas: {num_comprobaciones}")