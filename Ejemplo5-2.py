nombre = input("Introduce tu nombe: ")

edad = int(input("Dime tu edad: "))

ganancias = int(input("Dime tus ganancias mensuales: "))

if (edad >= 18 and ganancias < 1000):
    print(nombre + ", si optas al descuento")
else:
    print(nombre + ", no optas al descuento")