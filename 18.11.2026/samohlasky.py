vstup = input("Zadaj frazu: ").lower()

hlasky = 0

for pismeno in vstup:
    if pismeno in "aeiyou":
        hlasky+=1

print(f"pocet hlasok:{hlasky}")


