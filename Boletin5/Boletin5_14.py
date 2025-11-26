suma = 0
contador = 0

while contador < 10:
    numero = int(input("Introduce o número:"))

    if numero == 999:
        print("Número 999 detectado. Detendo a entrada...")
        break

    suma += numero
    contador += 1

print("A suma total é:", suma)