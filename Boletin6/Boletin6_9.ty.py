vector1 = []
vector2 = []
escalar = 0
for r in range(3):
    if r == 0:
        datos1 = int(input("Dime el modulo del vector 2: "))
        vector1.append(datos1)
    elif r == 1:
        datos1 = int(input("Dime la direción del vector 2: "))
        vector1.append(datos1)
    elif r == 2:
        datos1 = int(input("Dime el sentido del vector 2: "))
        vector1.append(datos1)
print("_________________________________________________")
for o in range(3):
    if o == 0:
        datos2 = int(input("Dime el modulo del vector 2: "))
        vector2.append(datos2)
    elif o == 1:
        datos2 = int(input("Dime la direción del vector 2: "))
        vector2.append(datos2)
    elif o == 2:
        datos2 = int(input("Dime el sentido del vector 2: "))
        vector2.append(datos2)
print("_________________________________________________")
for j in range(3):
    escalar += vector1[j] * vector2[j]

print("El producto escalar de los vectores " + str(vector1) + " y " + str(vector2) + " es " + str(escalar) )