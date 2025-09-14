 #Paso 1: Solicitar al usuario que ingrese la edad del cliente

from operator import truediv


edad = int(input("Por favor ingrese la edad: "))

    #Paso 2: Verificar so la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido = True if edad >= 18 else False

if permitido:
    print("¡Podes ingresr a la discoteca!")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")

