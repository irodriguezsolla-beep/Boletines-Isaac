Nganadores = []

for i in range(0,10):
    numero = int(input("Dime los números ganadores: "))
    Nganadores.append(numero)
    Nganadores.sort()
print("Los números ganadores son: " , Nganadores)