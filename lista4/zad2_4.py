ceny = []
produkty = []

liczba_produktow = int(input("Podaj liczbę produktów: "))

for i in range(liczba_produktow):
    indeks = i + 1
    produkt = input(f"Produkt {indeks}: ")
    cena = int(input("Cena: "))
    
    produkty.append(produkt)
    ceny.append(cena)

print("\n=== CENNIK ===")
for numer, (produkt, cena) in enumerate(zip(produkty, ceny), start=1):
    print(f"{numer}. {produkt.capitalize()} - {cena} zł")

suma_cen = sum(ceny)
print(f"Suma cen: {suma_cen} zł")

max_cena = max(ceny)
max_indeks = ceny.index(max_cena)
najdrozszy_produkt = produkty[max_indeks]

print(f"Najdroższy produkt: {najdrozszy_produkt.produkt.capitalize()} - {max_cena} zł")