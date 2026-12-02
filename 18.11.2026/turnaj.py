import random

vysledky = []

for i in range(20):
    vysledky.append(random.randint(0,100))
print (vysledky)
print()

for i in range (20):
    print(f"Hráč {i+1}: {vysledky[i]}")

print()
print(f"Celkový počet získaných bodov: {sum(vysledky)}")
print()

maximum = max(vysledky)
najlepsi = vysledky.index(maximum)
print(f"Najlepší hráč: {najlepsi+1}")
print(f"Počet získaných bodov: {maximum}")
print()

minimum = min(vysledky)
najhorsi = vysledky.index(minimum)
print(f"Najslabší hráč: {najhorsi+1}")
print(f"Počet získaných bodov: {minimum}")
print()

postupujuci=[]
nad = 0
pod = 0
for i in range (20):
    a = vysledky[i]
    if a >= 60:
        nad = nad + 1
        postupujuci.append(vysledky[i])
    elif a < 60:
        pod = pod +1

print(f"Počet postupujúcich hráčov: {nad}")
print(f"Počet nepostupujúcich hráčov:  {pod}")
print()

print(f"Výsledky postupujúcich: {postupujuci}")
print()
sucet = sum(vysledky)
avg = sucet/20

print(f"Priemerný počet bodov: {avg}")
b = 0
nadavg = 0
for i in range (20):
    b = vysledky[i]
    if b > avg:
        nadavg= nadavg + 1
print(f"Počet nadpriemerných hráčov: {nadavg}")
print()
print("FINALISTI TURNAJA")

fin=0
final = []
for i in range(20):
    c = vysledky[i]
    if c >= 85:
        final.append(c)
        fin = fin + 1

#if fin == 0:
