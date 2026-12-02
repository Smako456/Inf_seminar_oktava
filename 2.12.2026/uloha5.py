slovo = input("Zadaj slovo: ").lower()
a = " "
for znak in slovo:
    if znak in "aäeiyouáéíýóúô":
        a = a + "*"
    else:
        a = a + znak
print(a)