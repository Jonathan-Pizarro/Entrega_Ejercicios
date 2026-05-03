
def calcular_edad(año_actual, mes_actual, dia_actual, año_nacimiento, mes_nacimiento, dia_nacimiento):
    '''
    Funcion que recibe la fecha actual y la fecha de nacimiento y retorna la edad de la persona.
    Tiene en cuenta si la persona ya cumplio años en el año actual o no.
    Parametros: anio_actual      (int) - anio actual
                mes_actual       (int) - mes actual
                dia_actual       (int) - dia actual
                anio_nacimiento  (int) - anio de nacimiento
                mes_nacimiento   (int) - mes de nacimiento
                dia_nacimiento   (int) - dia de nacimiento
    Retorna: edad (int) - edad de la persona en años cumplidos
    Ejemplo: fecha actual 03/05/2026, nacimiento 15/05/2000 -> 25
             fecha actual 03/05/2026, nacimiento 01/01/2000 -> 26
    '''
    edad = año_actual - año_nacimiento
    if mes_actual < mes_nacimiento:
        edad = edad - 1

    elif mes_actual == mes_nacimiento:
        if dia_actual < dia_nacimiento:
            edad = edad - 1

    return edad


# =============================================
# PRUEBAS
# =============================================

print("=== calcular_edad ===")
print(calcular_edad(2026, 5, 3, 2000, 5, 15))   # 25 - todavia no cumplio en mayo
print(calcular_edad(2026, 5, 3, 2000, 1, 1))    # 26 - ya cumplio en enero
print(calcular_edad(2026, 5, 3, 2000, 5, 3))    # 26 - hoy es su cumpleaños
print(calcular_edad(2026, 5, 3, 2000, 12, 31))  # 25 - cumple en diciembre


############################################################################

def validar_digito(caracter: str) -> bool:
    '''
    Funcion que recibe un caracter y determina si es un digito numerico (0-9).
    Parametros: caracter (str) - caracter a evaluar
    Retorna: retorno (bool) - True si el caracter es un digito, False en caso contrario
    Ejemplo: "5" -> True | "a" -> False | "!" -> False
    '''
    codigo = ord(caracter)
    resultado = (codigo >= 48 and codigo <= 57)
    return resultado


def validar_patente(patente: str) -> str:
    retorno = "patente invalida"

    if len(patente) == 6:

        es_auto = True
        es_moto = True

        for i in range(0, 6):
            if i < 3:
                if not get_char(patente[i]):
                    es_auto = False
                if not validar_digito(patente[i]):
                    es_moto = False
            else:
                if not validar_digito(patente[i]):
                    es_auto = False
                if not get_char(patente[i]):
                    es_moto = False

        if es_auto:
            retorno = "auto"
        elif es_moto:
            retorno = "moto"

    return retorno

# =============================================
# PRUEBAS
# =============================================

print(validar_patente("ABC123"))   # auto
print(validar_patente("123ABC"))   # moto
print(validar_patente("AB1234"))   # patente invalida
print(validar_patente("123456"))   # patente invalida
print(validar_patente("  #   ")) 


######################################################################

def calcular_cuil(dni, tipo):
    '''
    Funcion que recibe un numero de DNI y el tipo de persona y retorna el CUIL/CUIT.
    El tipo puede ser MASCULINO, FEMENINO o EMPRESA.
    Parametros: dni  (str) - numero de DNI de la persona
                tipo (str) - tipo de persona: MASCULINO, FEMENINO o EMPRESA
    Retorna: retorno (str) - CUIL/CUIT formado por XY-DNI-Z
    Ejemplo: dni "12345678", tipo "MASCULINO" -> "20-12345678-6"
    '''
    # Determino XY segun el tipo
    if tipo == "MASCULINO":
        xy = 20
    elif tipo == "FEMENINO":
        xy = 27
    else:
        xy = 30

  
    x = xy // 10
    y = xy % 10
    suma = x * 5 + y * 4

    factor = 3
    for i in range(len(dni)):
        digito = ord(dni[i]) - 48
        suma = suma + digito * factor
        if factor == 2:
            factor = 7
        elif factor == 7:
            factor = 6
        else:
            factor = factor - 1

    resto = suma % 11

    if resto == 0:
        z = 0
    elif resto == 1:
        if tipo == "MASCULINO":
            z = 9
            xy = 23
        else:
            z = 4
            xy = 23
    else:
        z = 11 - resto

    retorno = str(xy) + "-" + dni + "-" + str(z)

    return retorno


# =============================================
# PRUEBAS
# =============================================

print("=== calcular_cuil ===")
print(calcular_cuil("12345678", "MASCULINO"))   # 20-12345678-6
print(calcular_cuil("12345678", "FEMENINO"))    # 27-12345678-4
print(calcular_cuil("12345678", "EMPRESA"))     # 30-12345678-9

###################################################################

def es_par(numero: int) -> bool:
    '''
    Funcion que recibe un numero entero y determina si es par o impar.
    Parametros: numero (int) - numero entero a evaluar
    Retorna: resultado (bool) - True si el numero es par, False si es impar
    Ejemplo: 4 -> True | 7 -> False
    '''
    resultado = numero % 2 == 0
    return resultado

# =============================================
# PRUEBAS
# =============================================

print("=== es_par ===")
print(es_par(4))    # True
print(es_par(7))    # False
print(es_par(0))    # True
print(es_par(-2))   # True
print(es_par(-3))   # False

###################################################################

def get_char(caracter: str) -> bool:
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


# =============================================
# PRUEBAS
# =============================================

print("=== get_char ===")
print(get_char('a'))    # True
print(get_char('Z'))    # True
print(get_char('3'))    # False
print(get_char('!'))    # False
print(get_char(' '))    # False

##############################################################################

def validar_digito(caracter: str) -> bool:
    '''
    Funcion que recibe un caracter y determina si es un digito numerico (0-9).
    Parametros: caracter (str) - caracter a evaluar
    Retorna: retorno (bool) - True si el caracter es un digito, False en caso contrario
    Ejemplo: "5" -> True | "a" -> False | "!" -> False
    '''
    codigo = ord(caracter)
    resultado = (codigo >= 48 and codigo <= 57)
    return resultado

# =============================================
# PRUEBAS
# =============================================

print("=== validar_digito ===")
print(validar_digito('5'))   # True
print(validar_digito('a'))   # False
print(validar_digito('0'))   # True
print(validar_digito('!'))   # False

#########################################################################

def validar_rango(numero: int, minimo: int, maximo: int) -> bool:
    '''
    Funcion que valida si un numero entero se encuentra dentro de un rango dado.
    Parametros: numero (int) - numero a validar
                minimo (int) - valor minimo del rango permitido
                maximo (int) - valor maximo del rango permitido
    Retorna: retorno (bool) - True si el numero esta dentro del rango, False en caso contrario
    Ejemplo: validar_rango(5, 1, 10) -> True | validar_rango(15, 1, 10) -> False
    '''
    retorno = False
    if numero >= minimo and numero <= maximo:
        retorno = True
    return retorno


# =============================================
# PRUEBAS
# =============================================

print("=== validar_rango ===")
print(validar_rango(5, 1, 10))    # True
print(validar_rango(15, 1, 10))   # False
print(validar_rango(1, 1, 10))    # True
print(validar_rango(10, 1, 10))   # True
print(validar_rango(0, 1, 10))    # False

def pedir_entero(mensaje: str, minimo: int, maximo: int) -> int:
    '''
    Funcion que solicita un numero entero al usuario, lo valida dentro de un rango
    y lo retorna una vez que sea correcto. Reutiliza la funcion validar_rango().
    Parametros: mensaje (str) - mensaje que se le muestra al usuario
                minimo  (int) - valor minimo del rango permitido
                maximo  (int) - valor maximo del rango permitido
    Retorna: numero (int) - numero entero validado dentro del rango indicado
    Ejemplo: pedir_entero("Ingrese edad: ", 0, 120) -> solicita hasta recibir un numero entre 0 y 120
    '''
    numero = int(input(mensaje))
    while validar_rango(numero, minimo, maximo) == False:
        print("Error: el numero debe estar entre", minimo, "y", maximo)
        numero = int(input(mensaje))
    return numero


# =============================================
# PRUEBAS 
# =============================================

edad = pedir_entero("Ingrese su edad (0-120): ", 0, 120)
print("Edad ingresada:", edad)

opcion = pedir_entero("Ingrese una opcion (1-3): ", 1, 3)
print("Opcion ingresada:", opcion)

###################################################################

def pedir_cadena(mensaje: str, opcion1: str, opcion2: str = "", opcion3: str = "") -> str:
    '''
    Funcion que solicita una cadena al usuario y la valida contra hasta 3 opciones validas.
    Parametros: mensaje  (str) - mensaje que se le muestra al usuario
                opcion1  (str) - primera opcion valida (obligatoria)
                opcion2  (str) - segunda opcion valida (opcional)
                opcion3  (str) - tercera opcion valida (opcional)
    Retorna: cadena (str) - cadena ingresada que coincide con alguna opcion valida
    Ejemplo: pedir_cadena("Ingrese genero: ", "M", "F", "X") -> solicita hasta recibir M, F o X
    '''
    cadena = input(mensaje)
    while cadena != opcion1 and cadena != opcion2 and cadena != opcion3:
        print("Error: las opciones validas son:", opcion1, opcion2, opcion3)
        cadena = input(mensaje)
    return cadena


# =============================================
# PRUEBAS 
# =============================================

genero = pedir_cadena("Ingrese genero (M/F/X): ", "M", "F", "X")
print("Genero ingresado:", genero)

respuesta = pedir_cadena("Ingrese respuesta (SI/NO): ", "SI", "NO")
print("Respuesta ingresada:", respuesta)

#####################################################################

def largo_cadena(cadena: str) -> int:
    '''
    Funcion que mide la longitud de una cadena de caracteres de forma algoritmica,
    sin usar la funcion len() de Python.
    Parametros: cadena (str) - cadena de caracteres a medir
    Retorna: contador (int) - longitud de la cadena recibida
    Ejemplo: "Hola" -> 4 | "Python" -> 6
    '''
    contador = 0
    for caracter in cadena:
        contador = contador + 1
    return contador


# =============================================
# PRUEBAS
# =============================================

print("=== largo_cadena ===")
print(largo_cadena("Hola"))     # 4
print(largo_cadena("Python"))   # 6
print(largo_cadena(""))         # 0
print(largo_cadena("  "))       # 2

###########################################################################

def es_primo(numero: int) -> bool:
    '''
    Funcion que recibe un numero entero y determina si es primo.
    Un numero es primo si es mayor a 1 y solo es divisible por 1 y por si mismo.
    Parametros: numero (int) - numero entero a evaluar
    Retorna: retorno (bool) - True si el numero es primo, False en caso contrario
    Ejemplo: 7 -> True | 9 -> False | 1 -> False
    '''
    retorno = False
    if numero > 1:
        retorno = True
        for divisor in range(2, numero):
            if numero % divisor == 0:
                retorno = False
    return retorno


# =============================================
# PRUEBAS
# =============================================

print("=== es_primo ===")
print(es_primo(7))    # True
print(es_primo(9))    # False
print(es_primo(1))    # False
print(es_primo(2))    # True
print(es_primo(13))   # True
print(es_primo(4))    # False

############################################################

def factorial(numero: int) -> int:
    '''
    Funcion que recibe un numero entero y retorna el resultado de su factorial.
    El factorial de 0 es 1. El factorial de n es n * (n-1) * ... * 1.
    Parametros: numero (int) - numero entero mayor o igual a 0
    Retorna: resultado (int) - factorial del numero recibido
    Ejemplo: 5 -> 120 | 0 -> 1 | 3 -> 6
    '''
    resultado = 1
    for i in range(2, numero + 1):
        resultado = resultado * i
    return resultado


# =============================================
# PRUEBAS
# =============================================

print("=== factorial ===")
print(factorial(5))   # 120
print(factorial(0))   # 1
print(factorial(3))   # 6
print(factorial(1))   # 1
print(factorial(10))  # 3628800

###########################################################

def verificar_dni(cadena: str) -> bool:
    '''
    Funcion que verifica si una cadena numerica representa un DNI valido.
    Un DNI valido debe tener entre 6 y 8 caracteres.
    Parametros: cadena (str) - cadena numerica que representa el DNI
    Retorna: retorno (bool) - True si la longitud es valida, False en caso contrario
    Ejemplo: "12345678" -> True | "123" -> False | "123456789" -> False
    '''
    retorno = False
    longitud = largo_cadena(cadena)
    if longitud >= 6 and longitud <= 8:
        retorno = True
    return retorno


# =============================================
# PRUEBAS
# =============================================

print("=== verificar_dni ===")
print(verificar_dni("12345678"))    # True
print(verificar_dni("123456"))      # True
print(verificar_dni("123"))         # False
print(verificar_dni("123456789"))   # False

####################################################################

def completar_dni(cadena: str) -> str:
    '''
    Funcion que completa un numero de DNI con ceros a la izquierda hasta
    alcanzar los 8 caracteres requeridos.
    Parametros: cadena (str) - cadena numerica que representa el DNI
    Retorna: retorno (str) - cadena de 8 caracteres completada con ceros a la izquierda
    Ejemplo: "123456" -> "00123456" | "1234567" -> "01234567"
    '''
    retorno = cadena
    while largo_cadena(retorno) < 8:
        retorno = "0" + retorno
    return retorno


# =============================================
# PRUEBAS
# =============================================

print("=== completar_dni ===")
print(completar_dni("123456"))    # 00123456
print(completar_dni("1234567"))   # 01234567
print(completar_dni("12345678"))  # 12345678

################################################################################################
#para este me ayude con la IA porque no supe como encararlo

def digito_a_unidad(digito: int) -> str:
    '''
    Funcion auxiliar que convierte un digito numerico (1-9) a su nombre en letras.
    Parametros: digito (int) - numero entre 1 y 9
    Retorna: retorno (str) - nombre del digito en letras
    Ejemplo: 1 -> "uno" | 9 -> "nueve"
    '''
    retorno = ""
    if digito == 1:
        retorno = "uno"
    elif digito == 2:
        retorno = "dos"
    elif digito == 3:
        retorno = "tres"
    elif digito == 4:
        retorno = "cuatro"
    elif digito == 5:
        retorno = "cinco"
    elif digito == 6:
        retorno = "seis"
    elif digito == 7:
        retorno = "siete"
    elif digito == 8:
        retorno = "ocho"
    elif digito == 9:
        retorno = "nueve"
    return retorno


def digito_a_especial(digito: int) -> str:
    '''
    Funcion auxiliar que convierte los numeros del 10 al 19 a su nombre en letras.
    Parametros: digito (int) - numero entre 10 y 19
    Retorna: retorno (str) - nombre del numero en letras
    Ejemplo: 10 -> "diez" | 15 -> "quince" | 17 -> "diecisiete"
    '''
    retorno = ""
    if digito == 10:
        retorno = "diez"
    elif digito == 11:
        retorno = "once"
    elif digito == 12:
        retorno = "doce"
    elif digito == 13:
        retorno = "trece"
    elif digito == 14:
        retorno = "catorce"
    elif digito == 15:
        retorno = "quince"
    elif digito == 16:
        retorno = "dieciseis"
    elif digito == 17:
        retorno = "diecisiete"
    elif digito == 18:
        retorno = "dieciocho"
    elif digito == 19:
        retorno = "diecinueve"
    return retorno


def digito_a_decena(digito: int) -> str:
    '''
    Funcion auxiliar que convierte las decenas (2-9) a su nombre en letras.
    Parametros: digito (int) - numero entre 2 y 9 que representa la decena
    Retorna: retorno (str) - nombre de la decena en letras
    Ejemplo: 2 -> "veinte" | 5 -> "cincuenta" | 9 -> "noventa"
    '''
    retorno = ""
    if digito == 2:
        retorno = "veinte"
    elif digito == 3:
        retorno = "treinta"
    elif digito == 4:
        retorno = "cuarenta"
    elif digito == 5:
        retorno = "cincuenta"
    elif digito == 6:
        retorno = "sesenta"
    elif digito == 7:
        retorno = "setenta"
    elif digito == 8:
        retorno = "ochenta"
    elif digito == 9:
        retorno = "noventa"
    return retorno


def digito_a_centena(digito: int) -> str:
    '''
    Funcion auxiliar que convierte las centenas (1-9) a su nombre en letras.
    Parametros: digito (int) - numero entre 1 y 9 que representa la centena
    Retorna: retorno (str) - nombre de la centena en letras
    Ejemplo: 1 -> "cien" | 5 -> "quinientos" | 9 -> "novecientos"
    '''
    retorno = ""
    if digito == 1:
        retorno = "cien"
    elif digito == 2:
        retorno = "doscientos"
    elif digito == 3:
        retorno = "trescientos"
    elif digito == 4:
        retorno = "cuatrocientos"
    elif digito == 5:
        retorno = "quinientos"
    elif digito == 6:
        retorno = "seiscientos"
    elif digito == 7:
        retorno = "setecientos"
    elif digito == 8:
        retorno = "ochocientos"
    elif digito == 9:
        retorno = "novecientos"
    return retorno


def numero_a_letras(cadena: str) -> str:
    '''
    Funcion que transforma una cadena de caracteres numerica a su equivalente en letras.
    Acepta numeros de hasta 3 digitos (0 a 999).
    Parametros: cadena (str) - cadena numerica a transformar (maximo 3 digitos)
    Retorna: retorno (str) - representacion en letras del numero recibido
    Ejemplo: "987" -> "novecientos ochenta y siete" | "42" -> "cuarenta y dos"
    '''
    # Convierto la cadena a numero de forma algoritmica con ord()
    numero = 0
    for i in range(len(cadena)):
        numero = numero * 10 + (ord(cadena[i]) - 48)

    retorno = ""

    if numero == 0:
        retorno = "cero"
    else:
        parte_centenas = numero // 100
        parte_resto    = numero % 100
        parte_decenas  = parte_resto // 10
        parte_unidades = parte_resto % 10

        if parte_centenas > 0:
            if parte_centenas == 1 and parte_resto > 0:
                retorno = "ciento"
            else:
                retorno = digito_a_centena(parte_centenas)

        if parte_resto > 0:
            if len(retorno) > 0:
                retorno = retorno + " "
            if parte_resto >= 10 and parte_resto <= 19:
                retorno = retorno + digito_a_especial(parte_resto)
            elif parte_resto >= 20 and parte_resto <= 29:
                if parte_unidades == 0:
                    retorno = retorno + "veinte"
                else:
                    retorno = retorno + "veinti" + digito_a_unidad(parte_unidades)
            else:
                retorno = retorno + digito_a_decena(parte_decenas)
                if parte_unidades > 0:
                    retorno = retorno + " y " + digito_a_unidad(parte_unidades)

    return retorno


# =============================================
# PRUEBAS
# =============================================

print("=== numero_a_letras ===")
print(numero_a_letras("0"))     # cero
print(numero_a_letras("9"))     # nueve
print(numero_a_letras("15"))    # quince
print(numero_a_letras("21"))    # veintiuno
print(numero_a_letras("42"))    # cuarenta y dos
print(numero_a_letras("100"))   # cien
print(numero_a_letras("115"))   # ciento quince
print(numero_a_letras("500"))   # quinientos
print(numero_a_letras("987"))   # novecientos ochenta y siete