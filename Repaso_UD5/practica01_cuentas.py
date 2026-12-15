"""
practica01_cuentas.py

Recorrer /etc/passwd y contar cuántas cuentas son de personas y cuántas del
sistema. El tercer campo de cada línea es el UID: son de personas las cuentas
con un UID de 1000 o más, salvo nobody, que es del sistema.

De cada cuenta de una persona, mostrar el nombre y la carpeta personal, que es
el sexto campo. Al final, mostrar los dos totales.

Ejemplo de salida:

  ubuntu → /home/ubuntu
  Cuentas de personas: 1
  Cuentas del sistema: 30
"""
