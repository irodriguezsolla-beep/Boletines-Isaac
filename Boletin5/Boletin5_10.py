while True:
    base = float(input("Introduce a base do rectángulo: "))
    if base > 0:
        break
    print("A base debe ser positiva.")


while True:
    altura = float(input("Introduce a altura do rectángulo: "))
    if altura > 0:
        break
    print("A altura debe ser positiva.")


area = base * altura
print(" A área do rectángulo é:", area)