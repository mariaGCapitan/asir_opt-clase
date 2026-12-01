"""
practica03_puertos.py

Menú de consulta de puertos, que se repite hasta elegir salir:

  1. Consultar un puerto
  2. Escaneo simulado
  3. Salir

Los puertos van del 1 al 65535.

Opción 1: pedir un puerto y mostrar su servicio si es uno de estos: 22 SSH,
53 DNS, 80 HTTP, 443 HTTPS, 3306 MySQL. Si no, «Servicio desconocido». Indicar
además si es un puerto privilegiado (menor que 1024).

Opción 2: pedir el puerto inicial y el final. El inicial no puede ser mayor que
el final y el escaneo abarca como máximo 20 puertos. Para cada puerto del
rango, decidir al azar si está abierto o cerrado y mostrarlo
(«Puerto 21: abierto»). Al final, mostrar «Abiertos: N de M».

En las dos opciones, si un dato no es válido se avisa del motivo y se vuelve
al menú. Ningún dato detiene el programa. Ctrl+C lo termina igual que la
opción 3, con el mensaje «Programa terminado».
"""
