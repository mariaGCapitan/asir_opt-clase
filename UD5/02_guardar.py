#!/usr/bin/env python3
"""
GUARDAR EN FICHEROS
Guardar en ficheros las cuentas que no pueden abrir sesión
- sin-sesion.txt
"""
# Vamos a definir un array o una lista para guardar las cuentas
cuentasSinSesion = [] #Lo definimos vacío para ir completándolo

#Cómo abrimos un fichero del sistema y lo guardamos en una variable

with open("/etc/passwd") as fichero:#Por defecto se abre para lectura
    for linea in fichero:#vamos recorriendo lo que contiene la variable fichero que hemos guardado el contenido del /etc/passwd
        #linea="tcpdump:x:986:986:tcpdump:/nonexistent:/usr/sbin/nologin"
        campos = linea.split(":")
        #print(f"Que tiene campos? {campos}")
        #campos["tcpdump", "x", "986","986"......]
        if campos[-1] == "/usr/sbin/nologin\n" or campos[-1] == "/bin/false\n":
            #print(f"Esta cuenta no tiene acceso de usuario: {campos[0]}")
            cuentasSinSesion.append(campos[0])#Añadimos elementos a una lista o array

#Vamos a escribir el resultado en un txt
with open("sin_sesion.txt","w") as fichero:
    for cuenta in cuentasSinSesion:
        fichero.write(f"{cuenta}\n")



with open("ficheroParaNada.txt","a") as fichero2:#Añade información al fichero, no sobreescribe lo que tiene
    fichero2.write("Holaaaaaaa\n")