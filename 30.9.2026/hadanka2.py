import random

cislo = random.randint(1,10)
print(cislo)
neviem = int(input("Zadaj cislo od 1-10: "))
pokus=0

while pokus<2:
    if cislo == neviem:
        print("uhadol si")
        pokus = pokus + 1
        break
    else:
        print("neuhadol si")
        neviem = int(input("Zadaj cislo od 1-10: "))
        pokus = pokus + 1
    if pokus == 2 and neviem != cislo:
        print(f"cislo bolo: {cislo}")
    if pokus == 2 and neviem == cislo:
            print(f"uhadol si")
        
