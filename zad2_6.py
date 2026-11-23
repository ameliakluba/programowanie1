import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("klienci.csv", encoding="utf-8-sig")
print("Nazwy kolumn:", df.columns)
print(f"Liczba klientów: {len(df)}")

df_do_analizy = df[["klient", "miasto", "wojewodztwo", "zamowienia"]].copy()

posortowani = df_do_analizy.sort_values("zamowienia", ascending=False)

laczna_liczba_zamowionych_sztuk = df_do_analizy["zamowienia"].sum()
print(f"Łączna liczba zamówionych sztuk: {laczna_liczba_zamowionych_sztuk}")

df_do_analizy["udzial_procent"] = ((df_do_analizy["zamowienia"] / laczna_liczba_zamowionych_sztuk) * 100).round(2)

top_5_klientow = df_do_analizy.nlargest(5, "zamowienia") 
print("TOP 5 klientów:")
print(top_5_klientow[["klient", "miasto", "zamowienia", "udzial_procent"]])

top_10_klientow = df_do_analizy.nlargest(10, "zamowienia")
plt.bar(top_10_klientow["klient"], top_10_klientow["zamowienia"]) 
plt.title("TOP 10 klientów") 
plt.xlabel("klient")
plt.ylabel("zamowienia") 
plt.xticks(rotation=45)
plt.tight_layout() 
plt.show() 

top_10_suma = top_10_klientow["zamowienia"].sum()
pozostali_suma = laczna_liczba_zamowionych_sztuk - top_10_suma

plt.figure()
plt.pie(
    [top_10_suma, pozostali_suma],
    labels=["TOP 10 klientów", "Pozostali"],
    autopct="%1.1f%%"
)
plt.title("Udział procentowy klientów")
plt.tight_layout()
plt.show()