import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("magazyny.csv", encoding="utf-8-sig")
print("Dostepne kolumny:", df.columns)

df_wybrane = df[["magazyn", "miasto","wojewodztwo", "produkty"]].copy()

nazwa_wojewodztwa = input("Podaj nazwę województwa: ").strip().lower()
min_liczba_produktow = int(input("Podaj minimalną liczbę produktów: "))

wynik = df_wybrane[
    (df_wybrane["wojewodztwo"] == nazwa_wojewodztwa) 
    & (df_wybrane["produkty"] >= min_liczba_produktow)
    ]

if wynik.empty:
    print("Nie znaleziono pasujących magazynów")
else:
    posortowane = wynik.sort_values("produkty", ascending=False)
    print(posortowane[["magazyn", "miasto", "produkty"]])

liczba_znalezionych_magazynow = len(posortowane)
suma_produktow = posortowane["produkty"].sum()
print(f"Liczba znalezionych magazynó: {liczba_znalezionych_magazynow}")
print(f"Suma produktów: {suma_produktow}")


top_5_magazynow = posortowane.nlargest(5, "produkty")

plt.barh(top_5_magazynow["magazyn"], top_5_magazynow["produkty"])
plt.gca().invert_yaxis()
plt.title("Magazyny z najwiekszą liczbą produktów")
plt.xlabel("produkty") 
plt.ylabel("magazyn") 
plt.tight_layout()
plt.show()