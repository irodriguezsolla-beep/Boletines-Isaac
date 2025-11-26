Nomepesoa1 = input("Dime o teu nome:")
Pesopersoa1= input("Dime o teu peso:")
Nomepesoa2 = input("Dime o nome da outra persoa:")
Pesopersoa2= input("Dime o oeso da outra persoa:")

Peso1 = float(Pesopersoa1)
Peso2 = float(Pesopersoa2)
if Peso1 > Peso2:
    Peso = Peso1 - Peso2
    P = str(Peso)
    print("La persona " + Nomepesoa1 + " pesa más que " + Nomepesoa2 + " por una diferencia debb " + P)
elif Peso1 < Peso2:
    Peso = Peso2 - Peso1
    P = str(Peso)
    print("La persona " + Nomepesoa2 + " pesa más que " + Nomepesoa1 + " por una diferencia debb " + P)
elif Peso1 == Peso2:
    print("Las dos pesonas pesan lo mismo")
