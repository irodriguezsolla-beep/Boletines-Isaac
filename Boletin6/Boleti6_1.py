materias= ["Matemáticas", "Física", "Química", "Historia", "Lingua"]

calificaciones = []

for i in materias:
    cal = float(input("Dime cual es tu nota en " + i +":"))
    calificaciones.append(cal)

for j in range(len(materias)):
    print("En"+ materias[j] + "has sacado: " + str(calificaciones[j]))

#Tenemos la lista de materias
#despues creo una lista vacia para las notas
#creo un buble que se ba arepetir tantas veces materias alla en la lista en el bcle sera para añadir notas
#creo un segundo buble que me muestre esas notas guardadas en la lista de clificaciones
#El len es para que recora la lista
# str es para que em deal lo le la lista de calificaciones como letras y no como float