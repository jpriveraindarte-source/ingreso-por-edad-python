 #Paso 1: Solicitar al usuario que ingrese la edad del cliente

from operator import truediv


edad = int(input("Por favor ingrese la edad: "))

    #Paso 2: Verificar so la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido = True 
if edad >= 18:
    permitido = True
else:
    permitido = False
    #Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

if permitido:
    print("¡Podes ingresr a la discoteca!")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")


