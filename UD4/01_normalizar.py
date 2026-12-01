#!/usr/bin/env python3
"""
Limpiar un nombre de equipo tecleado a mano
Quitamos los espacios extremos, pasa a minúscula y cambia espacios y guiones bajos. Después, comprobamos el prefijo.
"""

PREFIJO = "aula"


nombre = input("Nombre del equipo: ") #string o cadena
#strip() quita los espacios antes y después
#lower() pasa a minúsucla todo

nombre = nombre.strip().lower().replace(" ","-").replace("_","-")
print(f"El nombre sin espacios, minúscula, sin espacios dentro:{nombre}")

#Vamos a comprobar si tiene el prefijo
if nombre.startswith(PREFIJO):
    print("Es un equipo de aula")
else:
    print(f"El nombre no empieza por {PREFIJO}")