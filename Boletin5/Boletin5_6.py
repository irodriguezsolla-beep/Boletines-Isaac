numero = int(input("Cuantos valores quieres ingresar: "))

for i in range(numero):
    n = int(input("Dime el número: "))
    fact = 1
    for k in range(1, n + 1):
        fact *= k
        print("Valor:",n, "Factorial:",fact)