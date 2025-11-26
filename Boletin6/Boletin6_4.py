materias= ["Matemáticas", "Física", "Química", "Historia", "Lingua"]
calificaciones = []
copia = materias.copy()
for materia in copia:
    nota = float(input("Dime cual es tu nota en " + materia +":"))
    if nota >= 5 :
        materias.remove(materia)
    else:
        calificaciones.append(nota)
    
for j in range(len(materias)):
    print("Tienes que recuperar la materia de "+ materias[j] + " devido a que has sacado: " + str(calificaciones[j]))