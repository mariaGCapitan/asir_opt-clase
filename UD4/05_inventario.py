#!/usr/bin/env python3
"""
Una tabla de equipos y sus direcciones IP

El diccionario relaciona el nombre de cada equipo con su IP. Se consulta un equipo, se añade, se busca el que se teclea y se recorre la tabla entera
"""
inventario = {
    "pc01": "192.168.1.11",
    "pc02": "192.168.1.12",
    "srv-web": "192.168.1.5",
}
#Consultar un valor
ip = inventario["srv-web"]
print(f"IP de serv-web: {ip}")

#Añadir al diccionario
inventario["pc03"] = "192.168.1.13"

#Recorremos el diccionario
print("--Los equipos del inventario--")
for nombre,ip in inventario.items():
    print(f"El equipo {nombre} tiene {ip} dirección IP")

#Buscar
nombreBuscar = input("Dime el nombre del equipo:").strip().lower()
if nombreBuscar in inventario:
    print(f"{nombreBuscar} tiene la IP {inventario[nombreBuscar]}")
else:
    print("No está en el invetario ese equipo")