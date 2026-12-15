#!/usr/bin/env python3
"""
LEYENDO FICHERO
Cuentas del sistema real que no pueden abrir sesión

Recorremos el /etc/passwd línea a línea. El último campo de la línea ews el intérprete de comandos: con /usr/sboin/nologin ó /bin/false, la cuenta no puede abrir sesión
"""

# Vamos a definir un array o una lista para guardar las cuentas
cuentasSinSesion = [] #Lo definimos vacío para ir completándolo

#Cómo abrimos un fichero del sistema y lo guardamos en una variable

with open("/etc/passwd") as fichero:
    
    for linea in fichero:#vamos recorriendo lo que contiene la variable fichero que hemos guardado el contenido del /etc/passwd
        #linea="tcpdump:x:986:986:tcpdump:/nonexistent:/usr/sbin/nologin"
        campos = linea.split(":")
        #print(f"Que tiene campos? {campos}")
        #campos["tcpdump", "x", "986","986"......]
        if campos[-1] == "/usr/sbin/nologin\n" or campos[-1] == "/bin/false\n":
            print(f"Esta cuenta no tiene acceso de usuario: {campos[0]}")
            cuentasSinSesion.append(campos[0])#Añadimos elementos a una lista o array

print(f"La lista de cuentas sin sesión {cuentasSinSesion}")