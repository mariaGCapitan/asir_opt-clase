#!/usr/bin/env python3
"""
ejercicio1_temperaturas.py — Media de las lecturas de temperatura de un servidor.

Pide cuántas lecturas se van a introducir y después cada lectura, en grados.
Muestra la media y cuántas lecturas han llegado a 80 grados o más.
Si un dato no es un número o el número de lecturas es 0, avisa y termina sin
mensaje de error.
"""

# --- Constantes ---
LIMITE = 80     # a partir de esta temperatura la lectura es alta

# --- Entrada y cálculo ---
try:
    lecturas = int(input("¿Cuántas lecturas? "))
    total = 0
    altas = 0
    for i in range(1, lecturas + 1): #error 1: faltaban los :
        temperatura = float(input(f"Lectura {i} (grados): "))
        total += temperatura
        if temperatura >= LIMITE: #Error 2: antes era > y no incluye el 80
            altas += 1

    media = total / lecturas
    print(f"Media: {media:.1f} grados")
    print(f"Lecturas de {LIMITE} grados o más: {altas}")
except ValueError:
    print("Los datos tienen que ser números")
except ZeroDivisionError:
    print("Tiene que haber al menos una lectura (>0)") #Error 3: faltaa esta comprobación