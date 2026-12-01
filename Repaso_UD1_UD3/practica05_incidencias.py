"""
practica05_incidencias.py

Registro de incidencias del departamento. Cada incidencia tiene una prioridad:
1 (alta), 2 (media) o 3 (baja). Menú que se repite hasta elegir salir:

  1. Abrir incidencia
  2. Cerrar incidencia
  3. Resumen
  4. Salir

Opción 1: pedir el nombre del equipo, que no puede quedar vacío ni ser solo
espacios y se guarda en mayúsculas, y la prioridad, repitiendo la pregunta hasta
que sea 1, 2 o 3. Cada incidencia recibe un número, empezando por 1. Mostrar
«Incidencia 4 abierta: PC-AULA3, prioridad 2».

Opción 2: pedir la prioridad de la incidencia que se cierra. Si no queda
ninguna abierta de esa prioridad, mostrar «No hay incidencias abiertas de
prioridad 2»; si queda alguna, «Cerrada una incidencia de prioridad 2».

Opción 3: mostrar cuántas incidencias quedan abiertas de cada prioridad y el
total.

Ningún dato detiene el programa. Ctrl+C lo termina igual que la opción 4, y al
salir se muestra cuántas incidencias quedan abiertas.
"""
