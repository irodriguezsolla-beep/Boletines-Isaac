matriz1 = []
matriz2 = []
producto12 = []
filas = int(input("Dime cuantas filas quieres: "))
Contenido = int(input("Dime cuantos datos tiene ca fila: "))
print("_________________________________________________")
for i in range(filas):
    nueva = []
    for r in range(Contenido):
        datos = int(input("Dime los datos de liena de la linea: "))
        nueva.append(datos)
    matriz1.append(nueva)
print("_________________________________________________")

for j in range(filas):
    nueva = []
    for r in range(Contenido):
        datos2 = int(input("Dime los datos de liena de la linea: "))
        nueva.append(datos2)
    matriz2.append(nueva)
print(matriz1)
print(matriz2)
print("_________________________________________________")
for j in range(filas):
    contenido1 = matriz1[j]
    contenido2 = matriz2[j]
    nueva = []
    for u in range(Contenido):
        producto = 0
        producto = contenido1[u] * contenido2[u]
        nueva.append(producto)
    producto12.append(nueva)
print(producto12)
