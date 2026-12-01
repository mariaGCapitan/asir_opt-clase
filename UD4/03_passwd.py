#!/usr/bin/env python3
"""
Sacar los campos de una línea de /etc/passwd

Cada línea tiene un usuario con campos separados por : con nombre,contraseña, UID, GID, descripción,carpeta personal e intérprete
"""

LINEA = "tcpdump:x:986:986:tcpdump:/nonexistent:/usr/sbin/nologin"

campos = LINEA.split(":")

print(f"Campos {campos}")
print(f"Número de campos: {len(campos)}")
primerCampo = campos[0]
print(f"El nombre es {primerCampo}")
ultimoCampo = campos[-1]
print(f"El intérprete es {ultimoCampo}")

uid = int(campos[2])

if uid >= 1000:
    print("Es un usuario creado por el administrador")
else:
    print("Es una cuenta del sistema")