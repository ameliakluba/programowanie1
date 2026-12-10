import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("wydatki_2026.csv", encoding="utf-8-sig")

print(f"Liczba wczytanych transakcji: {len(df)}")

def podstawowe_statystyki(df):
    liczba_wczytanych_transakcji = len(df)
    suma_wydatkow = df["kwota"].sum()
    srednia_kwota = np.mean(df["kwota"])
    najmniejszy_wydatek = np.min(df["kwota"])
    najwiekszy_wydatek = np.max(df["kwota"])

    print("Podstawowe statystyki:")
    print(f"liczba wczytanych transakcji: {liczba_wczytanych_transakcji}")
    print(f"Suma wydatkow: {suma_wydatkow} zł")
    print(f"Średnia kwota: {srednia_kwota:.2f} zł")
    print(f"Najmniejszy wydatek: {najmniejszy_wydatek} zł")
    print(f"Największy wydatek: {najwiekszy_wydatek} zł")

def analiza_kategorii(df):
    suma_wydatkow_w_kat = df.groupby("kategoria")["kwota"].sum().sort_values(ascending = False)
    laczna_suma_w_kat = df["kwota"].sum()

    for kategoria, kwota in suma_wydatkow_w_kat.items():
        procent = (kwota / laczna_suma_w_kat) * 100
        print(f"{kategoria} - {kwota:.2f} zł - ({procent:.2f}%)")

    naj_kwota = suma_wydatkow_w_kat.max()
    naj_kat = suma_wydatkow_w_kat.idxmax()
    print(f"Najwiecej wydano {naj_kwota} zł w kategorii {naj_kat}")

def porownanie_miesiecy(df):
    df["data"] = pd.to_datetime(df["data"])
    df["miesiac"] = df["data"].dt.strftime("%Y-%m")

    suma_wydatkow_w_msc = df.groupby("miesiac")["kwota"].sum().sort_index()

    print("Wydatki w kolejnych miesiącach:")
    for miesiac, kwota in suma_wydatkow_w_msc.items():
        print(f"{miesiac} - {kwota:.2f} zł")
    
    max_wydatek_na_miesiac = suma_wydatkow_w_msc.max()
    max_miesiac = suma_wydatkow_w_msc.idxmax()
    print(f"Najwiecej wydano {max_wydatek_na_miesiac} zł w miesiącu: {max_miesiac}.")

def filtrowanie(df):
    nazwa_kategorii = input("Podaj nazwę kategorii: ")
    min_kwota = input("Podaj minimalną kwotę: ")


def najwieksze_wydatki(df):
    top_5_wydatkow = df.nlargest(5, "kwota").sort_values(ascending = False)
    print(f"Pięć największych wydatków: {top_5_wydatkow}, ")

def wykresy(df):
    suma_wydatkow_kat = df.groupby("kategoria")["kwota"].sum().sort_values(ascending = False)
    plt.bar(suma_wydatkow_kat.index, suma_wydatkow_kat.values)
    plt.title("Sumy wydatków wg kategorii")
    plt.xlabel("kategoria") 
    plt.ylabel("suma wydatków")
    plt.tight_layout()
    plt.show() 

    df["miesiac"] = df["data"].dt.strftime("%Y-%m")
    laczne_wydatki_msc = df.groupby("miesiac")["kwota"].sum().sort_index()
    plt.plot(laczne_wydatki_msc.index, laczne_wydatki_msc.values)
    plt.title("Łączne wydatki w kolejnych miesiącach")
    plt.xlabel("miesiąc")
    plt.ylabel("wydatki w zł")
    plt.tight_layout()
    plt.show() 

def pokaz_menu():
    print("========== MOJ BUDZET ==========")
    print("1. Podstawowe statystyki")
    print("2. Wydatki wedlug kategorii")
    print("3. Wydatki w kolejnych miesiacach")
    print("4. Filtruj transakcje")
    print("5. Najwieksze wydatki")
    print("6. Wykresy")
    print("0. Zakoncz")
    print("================================")

def main():
    while True:
        pokaz_menu()
        opcja = int(input("Wybierz opcje: "))
        
        if opcja == 1:
            podstawowe_statystyki(df)

        elif opcja == 2:
            analiza_kategorii(df)

        elif opcja == 3:
            porownanie_miesiecy(df)


        elif opcja == 6:
            wykresy(df)

        elif opcja < 0 or opcja > 6:
            print("Nieprawidłowa opcja")

        else:
            break        

if __name__ == "__main__":
    main()