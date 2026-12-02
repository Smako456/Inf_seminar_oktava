text = input("zadaj text: ")
pismena = 0
cislice = 0 
medzery = 0
ostatne = 0
for znak in text.lower():
    if znak in "aáäbcčdďdzdžeéfghchiíjklĺľmnňoóôpqrŕsštťuúvwxyýzž":
        pismena = pismena + 1
    if znak in "0123456789":
        cislice = cislice + 1
    if znak in " ":
        medzery = medzery + 1
    if znak not in "aáäbcčdďdzdžeéfghchiíjklĺľmnňoóôpqrŕsštťuúvwxyýzž0123456789 ":
        ostatne = ostatne + 1

print(f"Písmená: {pismena}")
print(f"Číslice: {cislice}")
print(f"Medzery: {medzery}")
print(f"Ostatné: {ostatne}")
