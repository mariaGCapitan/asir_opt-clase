"""
practica03_equipos.py

Pedir equipos de una red, nombre y dirección IP, hasta que se deje el nombre
vacío. Cada equipo se añade al fichero equipos.txt en una línea, con el nombre
en minúsculas y separado de la IP por un punto y coma:

  pc01;192.168.1.11
  srv-web;192.168.1.5

Si la IP no tiene cuatro partes separadas por puntos, avisar y no guardar ese
equipo. Al terminar, mostrar cuántos se han guardado. Los equipos de
ejecuciones anteriores se conservan en el fichero.

Ejemplo de salida:

  Nombre (vacío para terminar): PC01
  IP: 192.168.1.11
  Nombre (vacío para terminar): pc02
  IP: 192.168.1
  La IP no es válida
  Nombre (vacío para terminar):
  Equipos guardados: 1
"""
