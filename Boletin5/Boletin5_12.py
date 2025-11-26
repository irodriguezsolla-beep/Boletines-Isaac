total_traballadores = 0
entre_1000_1750 = 0
menos_de_1000  = 0
while True:
    soldo = float(input("Introduce o soldo (0 para rematar): "))

    if soldo == 0:
        break
    elif soldo < 0:
        print(" O soldo non pode ser negativo. Inténtao de novo.")
        continue

    total_traballadores += 1

    if 1000 <= soldo <= 1750:
        entre_1000_1750 += 1
    elif soldo < 1000:
        menos_de_1000 += 1
    print("Resultados:")
    print("Número de traballadores entre 1000€ e 1750€:", entre_1000_1750)
    if total_traballadores > 0:
        porcentaxe_menos_1000 = (menos_de_1000 / total_traballadores) * 100
        print("Porcentaxe que ganan menos de 1000€:", porcentaxe_menos_1000)
    else:
        print("Non se introduciron soldos válidos.")
