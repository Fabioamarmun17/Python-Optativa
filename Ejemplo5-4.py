nombre = input("Introduce tu nombe: ")

edad = int(input("Dime tu edad: "))

ganancias = int(input("Dime tus ganancias mensuales: "))

if (edad >= 18):
    if ganancias <1000:
        print(nombre + ", si optas al descuento")
    else:
        print(nombre + ", no optas al descuento porque no cumples el maximo de ganancias")
elif ganancias >1000:
    print(nombre + ", no optas al descuento porque no cumples ninguna condicion")

else:
    print(nombre + ", no optas al descuento porque no cumples la edad minima")
    