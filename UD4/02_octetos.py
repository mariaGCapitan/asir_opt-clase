#!/usr/bin/env python3
"""
Descomponer una dirección IP en sus cuatro octetos
Separamos la dirección por puntos, comprobamos que tiene 4 partes y muestra cada octeto
"""

ip = input("Dirección IP: ").strip() #Limpio los espacios al ppio y al final

octetos = ip.split(".")
print(f"Partes: {octetos} de la ip {ip}")
# lista = ['peras','manzanas','RAM']
# print(f"Mi lista: {lista}")
if len(octetos) != 4:#el tamaño de la lista 'octetos' es distinto de 4?
    print("Una dirección IP tiene cuatro octetos")
else:
    posicion = 1 #para empezar en la posción 1
    for trocito in octetos:
        try:
            trocitoNumero = int(trocito) #Intentar convertir a número ALGO, Me obliga a poner un Try
            if trocitoNumero < 0 or trocitoNumero > 254:
                print("no es IP válida")
        except ValueError:
            print("Lo que has puesto como octtetos no son números")
            break
        
        print(f"Octeto-{posicion}: {trocito} ")
        posicion = posicion + 1
        #posicion +=1
