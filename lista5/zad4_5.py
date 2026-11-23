import pandas as pd

def main():

    studenci = int(input("Podaj liczbę studentów: "))

    nazwiska = []
    oceny = []
    zaliczyli = 0
    l_punkty = []

    for i in range(1, studenci + 1):
        print()

        nazwisko = input(f"Nazwisko studenta {i}: ")
        punkty = int(input("Punkty: "))

        if  punkty < 0 or (punkty > 100):
            print("Nieprawidłowa liczba punktów")
        elif punkty >= 90:
            ocena = 5.0
        elif punkty >= 80:
            ocena = 4.5
        elif punkty >= 70:
            ocena = 4.0
        elif punkty >= 60:
            ocena = 3.5
        elif punkty >= 50:
            ocena = 3.0
        else:
            ocena = 2.0

        if punkty >= 50:
            zaliczyli += 1

        oceny.append(ocena)
        l_punkty.append(punkty)
        nazwiska.append(nazwisko)

    df = pd.DataFrame({
        "Nazwisko": nazwiska,
        "Punkty": l_punkty,
        "Ocena": oceny
    })

    srednia = sum(l_punkty)/ studenci

    print(df)
    print("Średnia: ", srednia)
    print("Liczba studentów, którzy zaliczyli: ", zaliczyli)

    
if __name__ == "__main__":
    main()
