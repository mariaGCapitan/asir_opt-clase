#!/usr/bin/env python3
"""
Vamos a ver las 4 partes de un try
Comprobación de si el puerto introducido es reservado o no
"""

try:
    puerto = int(input("Introduce puerto: ")) #Necesito que el puerto sea un número entero
except ValueError:
    print("El puerto tiene que ser un número")
except KeyboardInterrupt:
    print()#imprimo una línea en blanco
    print("Consulta cancelada")
else:
    #El puerto será reservado por debajo del 1024
    if puerto < 1024:
        print(f"El {puerto} es un puerto reservado: solo lo abre root")
    else:
        print(f"El {puerto} lo puede abrir cualquier usuario")
finally:
    print("Fin de la consulta")
