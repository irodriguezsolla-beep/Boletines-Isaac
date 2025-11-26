palabra = input("Escribe una plabra: ")
lista = list(palabra)
a = lista.count("a")
e = lista.count("e")
i = lista.count("i")
o = lista.count("o")
u = lista.count("u")

if a == 0:
    print ("No hay la letra a")
else:
    print("a = " + str(a))

if e == 0:
    print ("No hay la letra e")
else:
    print("e = " + str(e))

if i == 0:
    print ("No hay la letra i")
else:
    print("i = " + str(i))

if o == 0:
    print ("No hay la letra o")
else:
    print("o = " + str(o))

if u == 0:
    print ("No hay la letra u")
else:
    print("o = " + str(u))