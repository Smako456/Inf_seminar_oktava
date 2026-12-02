slovo = input("Zadaj slovo: ")
pocet = len(slovo)
if pocet >=3:
    print(f"Prvé tri znaky: {slovo[:3]}")
    print(f"Posledné tri znaky: {slovo[pocet-3:pocet]}")
    print(f"Slovo odzadu: {slovo[::-1]}")
    print(f"Každý druhý znak: {slovo[::2]}")
else:
    print("Zadané slovo musí obsahovať aspoň tri znaky")