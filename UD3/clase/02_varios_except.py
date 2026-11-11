#!/usr/bin/env python3
"""
Un except por cada tipo de error
- Reparte espacio de un disco a partes iguales entre sus usuarios.
Fallos que pueden ocurrir:
+ Que lo teclea no sea número
+ Que el número de usuarios sea 0
"""

try:
    espacio_gb = float(input("Espacio de dicos en GB: "))#Por si no es un número entero lo convierto a float no a int
    usuarios = int(input("Número de usuarios: "))

    espacio_por_usuario = espacio_gb / usuarios
    print(f"A cada usuario le corresponden {espacio_por_usuario} GB")

except ValueError:
    print("Error por valor equivocado")
except ZeroDivisionError:
    print("El número de usuarios no puede ser 0")
except KeyboardInterrupt:
    print()
    print("Has cancelado la ejecución del programa")
finally:
    print("Hasta luego!")
