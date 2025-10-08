numero = int(input("Introduce un numero entre el 1 y el 10: "))
numero_adivinar = 4

if (numero >numero_adivinar):

    print(f" El numero {numero} es mayor")

elif (numero == numero_adivinar):
    print(f" Has adivinado el numero!!")

else:
    print(f" El numero {numero} es menor")