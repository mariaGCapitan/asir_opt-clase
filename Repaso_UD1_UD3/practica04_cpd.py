"""
practica04_cpd.py

Control de acceso a la sala del CPD con un PIN de 4 cifras, que empieza siendo
1234. Menú que se repite hasta elegir salir:

  1. Entrar
  2. Cambiar PIN
  3. Intentos fallidos
  4. Salir

Opción 1: pedir el PIN un máximo de tres veces. Si se acierta, mostrar «Acceso
concedido». Cada fallo muestra los intentos que quedan, y si se fallan los
tres, «Acceso bloqueado». Una vez bloqueado, la opción 1 solo muestra «Acceso
bloqueado», y si ya se ha entrado, «Ya se ha entrado».

Opción 2: solo se puede cambiar el PIN después de haber entrado; si no,
mostrar «Primero hay que entrar». El nuevo PIN tiene que ser un número de
exactamente 4 cifras (vale 0123); si no lo es, avisar y conservar el anterior.

Opción 3: mostrar cuántos intentos fallidos lleva la sesión.

Ningún dato detiene el programa. Ctrl+C lo termina igual que la opción 4, con
el mensaje «Programa terminado».
"""
