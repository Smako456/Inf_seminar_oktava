import random
cislo = random.randint(1,10)

neviem = int(input("Zadaj cislo od 1-10: "))
pokus=0

while neviem != cislo:
    print("nic si neuhadol")
    pokus = pokus + 1
    print(f"{pokus} pokus")
    neviem = int(input("Zadaj cislo od 1-10: "))

    if neviem == cislo:
        pokus = pokus + 1
        print(f"Uhadol si na {pokus} pokus")


        