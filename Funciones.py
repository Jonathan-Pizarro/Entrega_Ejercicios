def es_float(valor):
    '''
    Funcion que analiza una cadena de caracteres y determina si representa un numero real.
    Un numero real valido debe comenzar con un digito, puede contener un punto decimal,
    y no puede tener mas de un punto.
    Parametros: valor (str) - cadena de caracteres a analizar
    Retorna: retorno (bool) - True si la cadena es un numero real, False en caso contrario
    Ejemplo: "3.14" -> True | "abc" -> False | "3.14.15" -> False
    '''
    retorno = False
    contador = 0
    contador_puntos = 0
    for caracteres in valor:
        retorno = False
        caracter = ord(caracteres)
        # Controlo que sea el primer caracter 
        if (contador == 0):
            # Controlo que no sea un numero
            if (caracter < 48 or caracter > 57):
                retorno = False
                break
            # Controlo que sea un numero
            else:
                retorno = True
        # Controlo a partir del segundo caracter en adelante
        if (contador > 0) and ((caracter >= 48 and caracter <= 57) or (caracter == 46)):
            retorno = True
        # Controlo la cantidad de puntos
        if caracter == 46:
            contador_puntos += 1
        # Controlo si hay mas de 1 punto
        if contador_puntos > 1:
            retorno = False
            break
        contador += 1
    return retorno

def es_par(numero: int) -> bool:
    '''
    Funcion que recibe un numero entero y determina si es par o impar.
    Parametros: numero (int) - numero entero a evaluar
    Retorna: resultado (bool) - True si el numero es par, False si es impar
    Ejemplo: 4 -> True | 7 -> False
    '''
    resultado = numero % 2 == 0
    return resultado

def validar_digito(caracter: str) -> bool:
    codigo = ord(caracter)
    resultado = (codigo >= 48 and codigo <= 57)
    return resultado

def convertir_a_mayuscula(caracter):
    '''
    Funcion que recibe un caracter y, si es una letra minuscula, lo convierte a mayuscula.
    Si el caracter no es una letra minuscula, se retorna sin modificaciones.
    Parametros: caracter (str) - caracter a convertir
    Retorna: retorno (str) - caracter en mayuscula, o el mismo caracter si no era minuscula
    Ejemplo: "a" -> "A" | "Z" -> "Z" | "3" -> "3"
    '''
    retorno = caracter
    if ord(caracter) >= 97 and ord(caracter) <= 122:
        valor = ord(caracter) - 32
        retorno = chr(valor)
    return retorno


def convertir_a_minuscula(caracter):
    '''
    Funcion que recibe un caracter y, si es una letra mayuscula, lo convierte a minuscula.
    Si el caracter no es una letra mayuscula, se retorna sin modificaciones.
    Parametros: caracter (str) - caracter a convertir
    Retorna: retorno (str) - caracter en minuscula, o el mismo caracter si no era mayuscula
    Ejemplo: "A" -> "a" | "z" -> "z" | "3" -> "3"
    '''
    retorno = caracter
    if ord(caracter) >= 65 and ord(caracter) <= 90:
        valor = ord(caracter) + 32
        retorno = chr(valor)
    return retorno


def validar_genero(caracter):
    '''
    Funcion que recibe un caracter y valida si corresponde a un genero valido.
    Los valores validos son F (femenino), M (masculino) y X (no binario),
    en mayuscula o minuscula.
    Parametros: caracter (str) - caracter a validar
    Retorna: retorno (bool) - True si el caracter es un genero valido, False en caso contrario
    Ejemplo: "f" -> True | "M" -> True | "x" -> True | "A" -> False
    '''
    retorno = True
    caracter = convertir_a_mayuscula(caracter)
    if caracter != 'F' and caracter != 'M' and caracter != 'X':
        retorno = False
    return retorno


def get_char(caracter):
    '''
    Funcion que recibe un caracter y determina si es una letra del alfabeto,
    ya sea mayuscula (A-Z) o minuscula (a-z).
    Parametros: caracter (str) - caracter a evaluar
    Retorna: retorno (bool) - True si el caracter es una letra, False en caso contrario
    Ejemplo: "a" -> True | "Z" -> True | "3" -> False | "!" -> False
    '''
    retorno = False
    dato = ord(caracter)
    if (dato >= 65 and dato <= 90) or (dato >= 97 and dato <= 122):
        retorno = True
    return retorno

"""
Hacer una funcion que reciba una cadena de caracteres y convierta las iniciales de la misma a mayusculas,  y el resto a minusculas. La funcion debera retornar la misma cadena en formato capitalizado. PÑor ejemplo: Juan Domingo
"""

def capitalizar(cadena):
    '''
    Funcion que recibe una cadena de caracteres y la retorna capitalizada.
    Es decir, la inicial de cada palabra en mayuscula y el resto en minuscula.
    Parametros: cadena (str) - cadena de caracteres a capitalizar
    Retorna: retorno (str) - cadena capitalizada
    Ejemplo: "jUaN dOmInGo" -> "Juan Domingo"
    '''
    retorno = ""
    for letra in cadena:
        if get_char(letra) == True:
            retorno = retorno + convertir_a_minuscula(letra)
        else:
            retorno = retorno + letra
    cadena = retorno
    retorno = convertir_a_mayuscula(cadena[0])
    for i in range(1, len(cadena)):
        if cadena[i - 1] == ' ':
            retorno = retorno + convertir_a_mayuscula(cadena[i])
        else:
            retorno = retorno + cadena[i]
    return retorno

"""
Hacer una funcion que se llame "trim". La misma debe recibir una cadena de caracteres,
recorrer la misma y eliminar todos los espacios en blanco que pudieran estar tanto a la 
izquierda y como a la derecha de la mencionada cadena recibida.
"""

def trim(cadena):
    '''
    Funcion que recibe una cadena de caracteres y elimina los espacios en blanco
    que se encuentren al inicio (izquierda) y al final (derecha) de la misma.
    Parametros: cadena (str) - cadena de caracteres a procesar
    Retorna: retorno (str) - cadena sin espacios al inicio ni al final
    Ejemplo: "  Hola Mundo  " -> "Hola Mundo" | "  Python  " -> "Python"
    '''
    retorno = ""
    pendiente = ""
    encontre_contenido = False

    for i in range(len(cadena)):
        if cadena[i] != ' ':
            encontre_contenido = True
            retorno = retorno + pendiente + cadena[i]
            pendiente = ""
        elif encontre_contenido:
            pendiente = pendiente + cadena[i]

    return retorno

print(trim("  Hola Mundo  "))   # "Hola Mundo"
print(trim("  Python  "))       # "Python"
print(trim("Sin espacios"))     # "Sin espacios"
print(trim("  Hola   Mundo  ")) # "Hola   Mundo"