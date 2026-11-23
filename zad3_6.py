import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df_magazyny = pd.read_csv("magazyny.csv", encoding="utf-8-sig")
df_klienci = pd.read_csv("klienci.csv", encoding="utf-8-sig")

df_magazyny_wybrane = df_magazyny[["wojewodztwo", "produkty"]].copy()
df_klienci_wybrane = df_klienci[["wojewodztwo", "zamowienia"]].copy()

produkty_woj = (
df_magazyny_wybrane.groupby("wojewodztwo")["produkty"].sum()
.reset_index()
)

zamowienia_woj = (
df_klienci_wybrane.groupby("wojewodztwo")["zamowienia"].sum()
.reset_index()
)

wynik = pd.merge(produkty_woj, zamowienia_woj, on="wojewodztwo")

wynik["roznica"] = (wynik["produkty"] - wynik["zamowienia"])

posortowane_wojewodztwa = wynik.sort_values("roznica", ascending=True)
print(posortowane_wojewodztwa)

x = np.arange(len(posortowane_wojewodztwa["wojewodztwo"]))
szerokosc = 0.4

plt.bar(x - szerokosc / 2, posortowane_wojewodztwa["produkty"], label="produkty") 
plt.bar(x + szerokosc / 2, posortowane_wojewodztwa["zamowienia"], width=szerokosc, label="zamowienia")
plt.xticks(x, posortowane_wojewodztwa["wojewodztwo"], rotation=45)
plt.title("Ilość produktów i zamówień w województwach") 
plt.xlabel("produkty") 
plt.xlabel("wojewodztwo") 
plt.ylabel("liczba sztuk") 
plt.legend()
plt.tight_layout()
plt.show()

plt.barh(posortowane_wojewodztwa["wojewodztwo"], posortowane_wojewodztwa["roznica"])
plt.gca().invert_yaxis()
plt.xlabel("roznica") 
plt.ylabel("wojewodztwo") 
plt.title("Różnica w województwach")
plt.tight_layout()
plt.show()