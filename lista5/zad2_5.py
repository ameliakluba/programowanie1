import numpy as np

ilosc_produktow = int(input("Podaj ilość produktów: "))
ceny = []

for i in range(ilosc_produktow):
    indeks = i + 1
    cena = int(input(f"Cena {indeks}: "))
    ceny.append(cena)

rabat = int(input("Podaj rabat (%): "))


ceny = np.array(ceny)

print(f"Ceny początkowe: {ceny}")
print(f"Ceny po rabacie: {ceny * (rabat/100)}")
print(f"Suma przed rabatem: {(np.sum(ceny))}")
print(f"Ceny po rabacie: {(np.sum(ceny * (rabat/100)))}")
print(f"Ceny powyżej 100zł: {ceny[ceny > 100]}")