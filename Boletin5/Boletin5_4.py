n1 = int(input("Dime el primer número: "))
n2 = int(input("Dime el segundo número: "))

for número in range(n1, n2 + 1):
    if número % 2 == 0:
        print(número)