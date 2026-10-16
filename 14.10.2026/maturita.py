mena = ["Adam", "Beáta", "Cyril", "Dana", "Emil", "Filip", "Gabika", "Hugo"]
body = [72, 45, 88, 91, 60, 77, 88, 39]
pocet = len(mena)
sucet = sum(body)
avg = sucet/pocet
uspesny = []
neuspesny = []
znamky = []

print("Výsledky testu:")
for i in range(0, pocet):
    print(f"1. {mena[i]} - bodov: {body[i]}")

print()

print(f"Súčet bodov:{sucet}")
print(f"Priemer triedy:{avg}")

print()

for i in range(0, pocet):
    if body[i] >= 50:
        uspesny.append(mena[i])

for i in range(0, pocet):
    if body[i] <= 50:
        neuspesny.append(mena[i])

print(f"Úspešní:{uspesny}")
print(f"NeÚspešní:{neuspesny}")

max = body.index(max(body))
print(f"Najlepší žiak: {mena[max]} ({body[max]} bodov)")

print()

for i in range(0, pocet):
    if body[i] >= 90:
        znamky.append(1)
    if body[i] < 90 and body[i] >= 75:
        znamky.append(2)
    if body[i] < 75 and body[i] >= 60:
        znamky.append(3)
    if body[i] < 60 and body[i] >= 50:
        znamky.append(4)
    if body[i] < 50:
        znamky.append(5)

print(znamky)

print()

a = znamky.count(1)
b = znamky.count(2)
c = znamky.count(3)
d = znamky.count(4)
e = znamky.count(5)

print(f"Známka 1: {a}")
print(f"Známka 2: {b}")
print(f"Známka 3: {c}")
print(f"Známka 4: {d}")
print(f"Známka 5: {e}")

print()

pocneu = len(neuspesny)

for x in range(pocneu):
    print(f"Opravný termín:{neuspesny[x]}")

