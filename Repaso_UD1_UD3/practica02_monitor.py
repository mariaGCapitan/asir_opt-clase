"""
practica02_monitor.py

Monitor de la CPU de un servidor con lecturas simuladas: cada lectura es un
número entero al azar entre 0 y 100. Menú que se repite hasta elegir salir:

  1. Una lectura
  2. Varias lecturas
  3. Cambiar umbral
  4. Salir

Cada lectura se muestra con su estado, por ejemplo «CPU: 73 % → Normal»:
Crítica si llega a 95, Alta si llega al umbral y Normal en el resto. El umbral
empieza en 80.

Opción 2: preguntar cuántas lecturas hacer, entre 1 y 20, y repetir la
pregunta hasta que el valor sea válido. Mostrar cada lectura y, al final,
cuántas han sido Alta o Crítica.

Opción 3: pedir el nuevo umbral, entre 50 y 90. Si no es válido, avisar y
dejar el que había.

Ningún dato detiene el programa. Ctrl+C lo termina igual que la opción 4, y al
salir se muestra cuántas lecturas se han hecho en total.
"""
