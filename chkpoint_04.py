#ej. 1
from decimal import Decimal

var_lista = ['alfa', 'beta', 'gamma']
print (var_lista)

var_tupla = ('google', 'facebook', 'twitter')
print (var_tupla)

var_float = 163.23
print (var_float)

var_integer = 4955
print (var_integer)

var_decimal = Decimal(97.24) 
print (var_decimal)

var_diccionario = {
      "nombre": "Jorge", 
      "primer_apellido": "del Hoyo",
      "segundo_apellido" : "Ayesta",
      "edad": 57,
      }

print (var_diccionario)

# ej. 2
import math
print (math.ceil(var_float))

#ej. 3
print (math.sqrt(var_float))

#ej. 4
print(var_diccionario ['nombre'])

#ej. 5
print(var_tupla[1])

#ej. 6
var_lista.append('delta')
print (var_lista)

#ej. 7
var_lista[0] = 'omega'
print (var_lista)

#ej. 8
var_lista.sort()
print (var_lista)

#ej. 9
var_tupla += ('instagram',)
print (var_tupla)