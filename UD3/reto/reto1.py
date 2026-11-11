#!/usr/bin/env python3
"""
reto01_cpus.py — Número de CPU válido, también ante texto.

Versión del reto 2 de la UD2 que no se detiene si se teclea algo que no es
un número. Los intentos con texto también cuentan.
"""

intentos = 0

while True:
    intentos = intentos + 1
    try:
        num_cpus = int(input("Número de CPU"))