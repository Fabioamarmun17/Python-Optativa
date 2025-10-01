frase = input("Escribe una frase: ")
letra_vieja = input("Escribe una letra que quieras reemplazar: ")
letra_nueva = input("Escribe una letra por la que reemplazas: ")

repeticion = frase.count(letra_nueva)

frase_nueva = frase.replace(letra_nueva, letra_vieja)

print(f"Numero de apariciones de {letra_nueva} es {repeticion}, frase final será: {frase_nueva}")