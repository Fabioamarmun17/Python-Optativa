numero = int(input("Introduce un numero: "))
resto = numero%2
if numero > 0:
    print("El numero es positivo")
    if resto == 0:
        if numero > 10:
            print("El numero es par y mayor que 10")
        else:
            print("El numero es par y menor que 10")
    else:
        if numero > 10:
            print("El numero es impar y mayor que 10")
        else:
            print("El numero es impar y menor que 10")
else:
    print("El numero es negativo")