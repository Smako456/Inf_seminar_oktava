import random

poklady = ['zlato', 'diamant', 'minca', 'pasca', 'prazdna']
skore = 0
kolo = 0
historia = []
c=0

print('================================')
print('         LOVCI POKLADOV')
print('================================')
print('Pred tebou je 5 truhlic.')
print('Niektore ukryvaju poklad, ine pascu.')
print()

# TODO 1: Uprav podmienku tak, aby hrac otvoril maximalne 5 truhlic.
while kolo<5:
    print('----------------------------')
    print('Otvorene truhlice:', kolo)
    volba = input('Chces otvorit truhlicu? (ano/nie): ')
    if volba == "ano":
        kolo = kolo + 1

    elif volba == "nie":
        break
    # TODO 2: Predpokladaj, ze hrac napise iba 'ano' alebo 'nie'.
    # a) Ak napise 'nie', cyklus sa okamzite prerusi.
    # b) Ak napise 'ano', zvys hodnotu premennej kolo o 1.


    # TODO 3: Nahodne vyber predmet zo zoznamu poklady.
    a = random.randint(0,4)
    predmet = poklady[a]
    print('Nasiel si:', predmet)

    # TODO 4: Zmen hodnotu premennej skore podla najdeneho predmetu:
    #   zlato +10, diamant +20, minca +5, pasca -10, prazdna 0
    if a == 0:
        skore =+ 10

    if a == 1:
        skore =+ 20

    if a == 2:
        skore =+ 5

    if a == 3:
        skore =- 10


    # TODO 5: Uloz najdeny predmet do zoznamu historia.
    historia.append(predmet)

    # Tieto vypisy NEMEN. Graficke okno z nich cita skore a pocet truhlic.
    print('Aktualne skore:', skore)
    print('Otvorene truhlice:', kolo, '/5')
    print()

print('================================')
print('          KONIEC HRY')
print('================================')
print('Ziskane body:', skore)

# TODO 6: Vypis presne jeden text hodnotenia podla premennej skore:
#   menej ako 20 bodov (aj zaporne) -> Hodnotenie: zaciatocnik
#   20 az 49 bodov                  -> Hodnotenie: skuseny lovec
#   50 a viac bodov                 -> Hodnotenie: majster lovec
if skore <= 20:
    print("zaciatocnik")
if skore > 20 and skore <= 49:
    print("skuseny lovec")
if skore >= 50:
    print("majster lovec")


print('Historia najdenych predmetov:')
# TODO 7: Pomocou cyklu vypis polozky zoznamu historia.
b=len(historia)
for i in range (0, b-1):
    print(historia[i])



print('Dakujeme za hru!')
