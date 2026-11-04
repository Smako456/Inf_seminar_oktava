print("Menu:")

print("1. Zobraziť všetky položky")
print("2. Pridať položku")           
print("3. Overiť položku")
print("4. Vymazať všetky položky")              
print("5. Ukončiť program")

menu = int(input("Zadajte číslo operácie: "))

polozky= ["položka1","položka2","položka3","položka4","položka5"]

while menu > 0:
    if menu==1:
        print("Všetky položky:")
        print(polozky)

    if menu==2:
        a = str(input("Zadaj novu polozku: "))
        polozky.append(a)
        print("Položka bola úspešne pridaná.")

    if menu==3:
        b = str(input("Zadajte položku na overenie: "))
        if b in polozky:
            print("Položka sa nachádza v zozname.")
        else:
            print("Položka sa nenachádza v zozname.")

    if menu == 4:
        pocet = len(polozky)
        for i in range(pocet):
            polozky.pop()
        print("Všetky položky boli vymazané.")

    if menu == 5:
        break

    print()

    print("Menu:")

    print("1. Zobraziť všetky položky")
    print("2. Pridať položku")           
    print("3. Overiť položku")
    print("4. Vymazať všetky položky")              
    print("5. Ukončiť program")

    menu = int(input("Zadajte číslo operácie: "))