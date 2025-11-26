abecedario = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "Ñ", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
multipos =[]
for Nletra in range(len(abecedario)):
    if 0 == Nletra % 3:
        multipos.append(abecedario[Nletra])
print(multipos)