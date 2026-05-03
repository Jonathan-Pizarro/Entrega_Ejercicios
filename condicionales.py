# nombre = input("Ingresa nombre")
# apellido = input("Ingrese apellido")

# print(f"nombre: {nombre} apellido {apellido}")

####################################################

# numero = int(input("Ingrese un numero: "))

# if numero < 0:
#     print("Es numero negativo")
# else:
#     if numero > 0:
#         print("El numero es positivo ")
#     else:
#         print("El numero es 0")

#####################################################

# numero = int(input("Ingrese un numero: "))

# if numero < 0:
#     print("El numero es negativo")
# elif numero > 0:
#     print("El numero es positivo")
# else:
#     print("El numero es 0")

#######################################################

# numero = int(input("Ingrese tu edad: "))

# if numero < 13:
#     print("Sos niño")
# elif numero > 17:
#     print("sos adulto")
# else:
#     print("Sos adolescente")

########################################################

mes = input("Ingresa un mes ")

match mes:
    case "Enero" | "Febrero" | "Marzo":
        print("VERANO")
    case "Abril" | "Mayo" | "Junio":
        print("OTOÑO")
    case "Julio" | "Agosto" | "Septiembre":
        print("Invierno")
    case "Octubre" | "Noviembre" | "Diciembre":
        print("PRIMAVERA")
    case _:
        print("Mes no existe")

#########################################################

#Ingresar importe con un descuento del 25% y calcularlo

importe = input("Ingrese un valor: ")
importe = float(importe)

descuento = (importe * 0.25)
importe_total = (importe - descuento )
print(importe_total)

#########################################################

