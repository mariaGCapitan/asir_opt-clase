"""
practica02_grupos.py

Cada línea de /etc/group describe un grupo con cuatro campos separados por dos
puntos: nombre, contraseña (una x), GID y usuarios que pertenecen a él,
separados por comas. El último campo puede estar vacío:

  sudo:x:27:ubuntu
  adm:x:4:syslog,ubuntu
  games:x:60:

Pedir el nombre de un usuario y guardar en grupos.txt, uno por línea, los
grupos en cuyo último campo aparece. Mostrar cuántos son. Si no aparece en
ninguno, avisar y no escribir el fichero.

Ejemplos de salida:

  Usuario: ubuntu
  Guardados 2 grupos en grupos.txt

  Usuario: pepito
  pepito no aparece en ningún grupo
"""
