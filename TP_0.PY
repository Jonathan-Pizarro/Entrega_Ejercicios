# ============================================================
# SECCIÓN 1: E/S DE DATOS
# ============================================================
 
# a)
print("Esto funciona de maravilla")
 
# b)
dato = input("Ingrese un dato: ")
print(dato)
 
# c)
nombre = input("Ingrese su nombre: ")
edad = input("Ingrese su edad: ")
print(f"Usted se llama {nombre} y tiene {edad} años.")
 
# d)
numero_uno = int(input("Ingrese el primer número: "))
numero_dos = int(input("Ingrese el segundo número: "))
suma = numero_uno + numero_dos
print(f"La suma es {suma}")
 
# e)
numero_uno = int(input("Ingrese el dividendo: "))
numero_dos = int(input("Ingrese el divisor: "))
resto = numero_uno % numero_dos
print(f"El resto es {resto}.")
 
# f)
importe = float(input("Ingrese un importe: "))
incremento = importe * 0.10
total = importe + incremento
print(f"Importe ingresado:    {importe:.2f}")
print(f"10% del importe:      {incremento:.2f}")
print(f"Importe con aumento:  {total:.2f}")
 
# g)
importe = float(input("Ingrese un importe: "))
descuento = importe * 0.25
total = importe - descuento
print(f"Importe ingresado:     {importe:.2f}")
print(f"25% de descuento:      {descuento:.2f}")
print(f"Importe con descuento: {total:.2f}")
 
 
# ============================================================
# SECCIÓN 2: CONDICIONALES if / elif / else
# ============================================================
 

# a)
numero = int(input("Ingrese un número: "))
if numero == 1980:
    print("Este año se creó del videojuego Pac-Man")
 
# b)
edad = int(input("Ingrese su edad: "))
if edad > 17:
    print("La persona es mayor de edad.")
 
# c)
edad = int(input("Ingrese su edad: "))
if edad > 17:
    print("La persona es mayor de edad.")
else:
    print("La persona es menor de edad.")
 
# d)
edad = int(input("Ingrese su edad: "))
if 13 <= edad <= 17:
    print("La persona es adolescente.")
 
# e)
edad = int(input("Ingrese su edad: "))
if not (13 <= edad <= 17):
    print("La persona NO es adolescente.")
 
# f)
edad = int(input("Ingrese su edad: "))
if edad > 17:
    print("La persona es mayor de edad.")
elif edad > 12:
    print("La persona es adolescente.")
else:
    print("La persona es un niño.")
 
 
# ============================================================
# SECCIÓN 3: CONDICIONALES match
# ============================================================
 
# a)
mes = input("Ingrese un mes: ").capitalize()
match mes:
    case "Enero":
        print("¡Que comiences bien el año!")
    case "Marzo":
        print("¡A clases!")
    case "Julio":
        print("¡Se vienen las vacaciones!")
    case "Diciembre":
        print("¡Felices fiestas!")
 
# b)
mes = input("Ingrese un mes: ").capitalize()
match mes:
    case "Julio" | "Agosto":
        print("Abrigate que hace frio.")
    case "Enero" | "Febrero" | "Marzo" | "Abril" | "Mayo" | "Junio":
        print("Falta para el invierno.")
    case _:
        print("Ya pasamos el frio, ahora calor!")
 
# c)
mes = input("Ingrese un mes: ").capitalize()
match mes:
    case "Febrero":
        print("Este mes no tiene más de 29 días.")
    case _:
        print("Este mes tiene 30 o más días.")
 
# d)
mes = input("Ingrese un mes: ").capitalize()
match mes:
    case "Febrero":
        print("Este mes tiene 28 días (o 29 en año bisiesto).")
    case "Abril" | "Junio" | "Septiembre" | "Noviembre":
        print("Este mes tiene 30 días.")
    case "Enero" | "Marzo" | "Mayo" | "Julio" | "Agosto" | "Octubre" | "Diciembre":
        print("Este mes tiene 31 días.")
    case _:
        print("Mes no reconocido.")
 
# e)
hora = int(input("Ingrese una hora (0-23): "))
match hora:
    case h if 7 <= h <= 11:
        print("Es de mañana.")
 
# f)
hora = int(input("Ingrese una hora (0-23): "))
match hora:
    case h if 7 <= h <= 11:
        print("Es de mañana.")
    case h if 12 <= h <= 19:
        print("Es de tarde.")
    case h if (20 <= h <= 23) or (0 <= h <= 6):
        print("Es de noche.")
    case _:
        print("La hora no existe.")
 
# g)
numero_uno = int(input("Ingrese el primer número: "))
numero_dos = int(input("Ingrese el segundo número: "))
print("1-Sumar  2-Restar  3-Multiplicar  4-Dividir")
opcion = int(input("Seleccione una opción: "))
match opcion:
    case 1:
        print(f"La suma es {numero_uno + numero_dos}")
    case 2:
        print(f"La resta es {numero_uno - numero_dos}")
    case 3:
        print(f"La multiplicación es {numero_uno * numero_dos}")
    case 4:
        if numero_dos != 0:
            print(f"La división es {numero_uno / numero_dos}")
        else:
            print("No se puede dividir por cero.")
    case _:
        print("Opción no válida.")
 
 
# ============================================================
# SECCIÓN 4: BUCLES for
# ============================================================
 
# a)
for i in range(1, 11):
    print(i)
 
# b)
for i in range(10, 0, -1):
    print(i)
 
# c)
n = int(input("Ingrese un número: "))
for _ in range(n):
    print("Hola UTN FRA")
 
# d)
n = int(input("Ingrese un número: "))
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)
 
# e)
n = int(input("Ingrese un número: "))
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i)
 
# f)
while True:
    numero = int(input("Ingrese un número (0 para terminar): "))
    if numero == 0:
        break
    print(numero)

for _ in range(1000):  # un número grande como "infinito"
    numero = int(input("Ingrese un número (0 para terminar): "))
    if numero == 0:
        break
    print(numero)
 
 
# ============================================================
# SECCIÓN 5: BUCLES while
# ============================================================
 
# a)
i = 1
while i <= 10:
    print(i)
    i += 1
 
# b)
i = 10
while i >= 1:
    print(i)
    i -= 1
 
# c)
numero = int(input("Ingrese un número entre 0 y 9: "))
while not (0 <= numero <= 9):
    numero = int(input("Número inválido. Ingrese un número entre 0 y 9: "))
print(f"Número válido: {numero}")
 
# d)
letra = input("Ingrese F o M: ").upper()
while letra not in ("F", "M"):
    letra = input("Letra inválida. Ingrese F o M: ").upper()
if letra == "F":
    print("FEMENINO")
else:
    print("MASCULINO")
 
# e)
suma = 0
contador = 0
while contador < 5:
    numero = float(input(f"Ingrese el número {contador + 1}: "))
    suma += numero
    contador += 1
promedio = suma / 5
print(f"Suma: {suma}")
print(f"Promedio: {promedio:.2f}")
 
# f)
suma = 0
contador = 0
continuar = "s"
while continuar.lower() == "s":
    numero = float(input("Ingrese un número: "))
    suma += numero
    contador += 1
    continuar = input("¿Desea ingresar otro número? (s/n): ")
if contador > 0:
    promedio = suma / contador
    print(f"Suma: {suma}")
    print(f"Promedio: {promedio:.2f}")
 
# g)
suma_positivos = 0
producto_negativos = 1
hay_negativos = False
continuar = "s"
while continuar.lower() == "s":
    numero = float(input("Ingrese un número: "))
    if numero >= 0:
        suma_positivos += numero
    else:
        producto_negativos *= numero
        hay_negativos = True
    continuar = input("¿Desea ingresar otro número? (s/n): ")
print(f"Suma de positivos: {suma_positivos}")
if hay_negativos:
    print(f"Multiplicación de negativos: {producto_negativos}")
else:
    print("No se ingresaron números negativos.")