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
        l_punkty.append(punkty)
        nazwiska.append(nazwisko)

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

        srednia = sum(l_punkty)/ studenci
        l_punkty.sort()

        oceny.append(ocena)

    print("Średnia: ", srednia)
    print("Najwyższy wynik: ", max(l_punkty))
    print("Najniższy wynik: ", min(l_punkty))
    print("Liczba studentów, którzy zaliczyli: ", zaliczyli)
    print("Wyniki rosnąco: ", l_punkty)

    import matplotlib.pyplot as plt

    plt.bar(nazwiska, oceny)
    plt.title("Wyniki egzaminu")
    plt.xlabel("Student")
    plt.ylabel("Ocena")
    plt.ylim(0, 5.5)
    plt.show()


if __name__ == "__main__":
    main()
