#!/usr/bin/env python3
"""
Quedarse solo con los servidores de una lista de equipos

Para que sea un servidor empieza por "srv-"
"""
TODOS_EQUIPOS  = ["srv-web","pc01","srv-dns","impresora_1","pc02","srv-correo"]


servidores = [] #Creo una lista vacía

for equipo in ["srv-web","pc01","srv-dns","impresora_1","pc02","srv-correo"]:
    if equipo.startswith("srv-"):
        servidores.append(equipo) #AÑADE a una lista sin perder lo que tenía

#print(f"Servidores {servidores}")
for servidor in servidores:
    print(f"- {servidor}")
