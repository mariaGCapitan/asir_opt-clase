#!/usr/bin/env python3
"""
practica01_usuarios.py

Menú para preparar cuentas de usuario, que se repite hasta elegir salir:

  1. Comprobar nombre de usuario
  2. Generar contraseña
  3. Resumen
  4. Salir

Opción 1: pedir un nombre de usuario, quitarle los espacios de los extremos y
pasarlo a minúsculas. Es válido si tiene entre 3 y 12 caracteres y ningún
espacio. Mostrar «Nombre válido: ana.lopez» con el nombre ya arreglado o, si no
lo es, el motivo: «Debe tener entre 3 y 12 caracteres» o «No puede contener
espacios».

Opción 2: pedir la longitud de la contraseña, entre 8 y 20, y mostrar una
contraseña de esa longitud hecha con letras y dígitos elegidos al azar. Si la
longitud no es válida, avisar y volver al menú.

Opción 3: mostrar cuántos nombres se han comprobado y cuántos eran válidos.

Ningún dato detiene el programa. Ctrl+C lo termina igual que la opción 4, con
el mensaje «Programa terminado».
"""
import random
CARACTERES = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.%$&/()"

try:
  while True:
      tieneEspacios = False
      print()#Imprime una linea en blanco
      print("====MENÚ CUENTAS USUARIO====")#
      print("1. COMPROBAR NOMBRE DE USUARIO")
      print("2. GENERAR CONTRASEÑA")
      print("3. RESUMEN")
      print("4. SALIR")
      opcion = input("Opción: ")#1 lo convierte a "1"

      if opcion == "4":
          break
      if opcion == "1":
          nombre = input("Dame un nombre de usuario: ")
          #strip() quita los espacios de los estremos
          #lower() lo pasa a minúscula
          nombreLimpioMinuscula = nombre.strip().lower()

          tamanno = len(nombreLimpioMinuscula)#guardo el tamaño del nombre sin espacios y minúscula
          if tamanno < 3 or tamanno > 12:
              print("Debe tener entre 3 y 12 caracteres")
              continue
          for c in nombreLimpioMinuscula:
              if c == " ":
                  print("No puede contener espacios")
                  tieneEspacios = True

          if tieneEspacios == False:
            print(f"Nombre váido: {nombreLimpioMinuscula}")
          
      elif opcion == "2":
          clave = ""#Limpiamos la clave anterior
          try:#tengo que comprobar que no pone letras para que el int no me de error
            longitud = int(input("Longitud de la contraseña, entre 8 y 20: "))
            if longitud < 8 or longitud > 20:
                print("La longitud no es válida")
                continue
            #Si es válida, la creo con ese tamaño random
            for l in range(longitud):
                clave += random.choice(CARACTERES)#PONE UNO AL AZAR DE LA CADENA DE CARACTERES QUE HE DEFINIDO

            print(f"Contraseña generada: {clave}")
          except ValueError:
              print("La contraseña tiene que ser un número entero")
              continue
          
      elif opcion == "3":
          print("RESUMEN")
      else:
          print("Opción no válida")
except KeyboardInterrupt:
    print("Has cancelado el programa")
#Fuera del while
print("Programa terminado, hasta pronto!")