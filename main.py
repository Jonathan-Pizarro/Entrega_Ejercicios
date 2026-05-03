from Funciones import * 

#INICIO validacion de genero
letra = input("Ingrese genero [F|M|X]: ")
valor = validar_genero(letra)

while (valor == False):
    letra = input("Ingrese genero [F|M|X]: ")
    valor = validar_genero(letra)
#FIN validacion de genero

print(valor)

"""
Resolver: Se tiene una cadena de caracteres (str), y utilizando la funcion get_char 
"validar si la cadena es del tipo alpha (solamente letras) o no.
"""

#INICIO validacion cadena alpha
cadena = input("Ingrese una cadena: ")
es_alpha = True
for letra in cadena:
    if get_char(letra) == False:
        es_alpha = False

if es_alpha == True:
    print("La cadena es alpha")
else:
    print("La cadena no es alpha")
#FIN validacion cadena alpha