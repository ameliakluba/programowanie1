import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("magazyny.csv", encoding="utf-8-sig")
print(df.head())

df[["magazyn", "miasto", "wojewodztwo", "produkty"]]
liczba_magazynow = len(df["magazyn"])
print(f"Liczba magazynów: {liczba_magazynow}")

posortowane = df.sort_values("produkty", ascending=False)
print(posortowane.head())

top_5_magazynow = df.nlargest(5, "produkty")
print("top 5 magazynów:")
print(top_5_magazynow[["magazyn", "miasto", "produkty"]])

laczna_liczba_produktow = df["produkty"].sum()
print(f"Łączna liczba produktów: {laczna_liczba_produktow}")

top_10 = df.nlargest(10, "produkty")
plt.barh(top_10["magazyn"], top_10["produkty"])
plt.gca().invert_yaxis()
plt.title("10 magazynów z największą liczbą produktów")
plt.xlabel("produkty") 
plt.ylabel("magazyn")
plt.tight_layout()
plt.show()  

