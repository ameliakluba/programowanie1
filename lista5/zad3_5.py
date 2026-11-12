import pandas as pd

nazwy_produktow = []
ceny = []
liczby_dostepnych_sztuk = []

ilosc_produktow = int(input("Podaj ilość produktów: "))

for i in range(ilosc_produktow):
    nazwa = input(f"Podaj nazwę produktu {i + 1}: ")
    cena = int(input(f"Podaj cenę produktu {i + 1}: "))
    sztuki = int(input(f"Podaj ilość sztuk produktu {i + 1}: "))

    nazwy_produktow.append(nazwa)
    ceny.append(cena)
    liczby_dostepnych_sztuk.append(sztuki)

df = pd.DataFrame({
    "Produkt": nazwy_produktow,
    "Cena": ceny,
    "Ilość": liczby_dostepnych_sztuk
})

df["Wartość"] = df["Cena"] * df["Ilość"]

print("Tabela produktów:")
print(df)
print(f"Produkty droższe niż 100 zł:\n{df[df['Cena'] > 100]}")
print(f"Wartośc magazynu: {df['Wartość'].sum()} zł")
print(f"Średnia cena: {df['Cena'].mean()} zł")