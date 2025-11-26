numero1 = input ("Escribe el primer número:")
numero2 = input ("Escribe el segundo número:")

n1 = int (numero1)
n2 = int (numero2)

if n1 >= n2 :
    n3 = n1 - n2
    print ( numero1 + " - " + numero2 + " = " + str(n3))
else:
    n3 = n1 + n2
    print (numero1 + " + " + numero2 + " = " + str(n3))
