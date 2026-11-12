warsztat_python = set()
warsztat_ai = set()

while True:
    print("=== MENU ===")
    print("1. Zapisz na Python")
    print("2. Zapisz na AI")
    print("3. Wyświetl uczestników")
    print("4. Uczestnicy obu warsztatów")
    print("5. Wszyscy unikalni uczestnicy")
    print("0. Zakończ")

    opcja = int(input("Wybierz opcję: "))

    if opcja == 1:
        imie = input("Imię: ")
        nazwisko = input("Nazwisko: ")
        imie_nazwisko = (imie, nazwisko)
        warsztat_python.add(imie_nazwisko)
        print("Dodano uczestnika.")

    elif opcja == 2:
        imie = input("Imię: ")
        nazwisko = input("Nazwisko: ")
        imie_nazwisko = (imie, nazwisko)
        warsztat_ai.add(imie_nazwisko)
        print("Dodano uczestnika.")

    elif opcja == 3:
        print(f"Uczestnicy Python: {warsztat_python}")
        print(f"Uczestnicy AI: {warsztat_ai}")

    elif opcja == 4:
        wspolni = warsztat_python & warsztat_ai
        if wspolni:
            print(f"Uczestnicy obu warsztatów: {wspolni}")
        else:
            print("Brak wspólnych uczestników obu warsztatów.")

    elif opcja == 5:
        wszyscy = warsztat_python | warsztat_ai
        if wszyscy:
            print(f"Wszyscy unikalni uczestnicy: {wszyscy}")
        else:
            print("Brak uczetstników.")

    elif opcja == 0:
        break

    else: 
        print("Błąd.")
