numeroA = input ("Primer número:")
numeroB = input ("Segundo número:")
numeroC = input ("Tercer número:")

resultado1 = int (numeroA)
resultado2 = int (numeroB)
resultado3 = int (numeroC)

if resultado1 < resultado2 < resultado3:
    print (numeroA + " < " + numeroB + " < " + numeroC)
elif resultado1 < resultado3 < resultado2:
    print (numeroA + " < " + numeroC + " < " + numeroB)
elif resultado2 < resultado1 < resultado3:
    print (numeroB + " < " + numeroA + " < " + numeroC)
elif resultado2 < resultado3 < resultado1:
    print (numeroB + " < " + numeroC + " < " + numeroA)
elif resultado3 < resultado2 < resultado1:
    print (numeroC + " < " + numeroB + " < " + numeroA)
elif resultado3 < resultado1 < resultado2:
    print (numeroC + " < " + numeroA + " < " + numeroB)
