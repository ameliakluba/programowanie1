pomiary = []

liczba_pomiarow = int(input("Podaj liczbę pomiarów: "))

for i in range(liczba_pomiarow):
    indeks = i + 1
    pomiar = int(input(f"Pomiar {indeks}: "))
    pomiary.append(pomiar)

pomiary_alarmowe = [p for p in pomiary if p > 50]

pomiary_x2 = [p * 2 for p in pomiary]

czy_wystapil_alarm = "Tak" if any(p > 50 for p in pomiary) else "Nie"

czy_wszystkie_sa_prawidlowe = "Tak" if all(p <= 50 for p in pomiary) else "Nie"

print(f"Pomiary alarmowe: {pomiary_alarmowe}")
print(f"Pomiary pomnożone przez 2: {pomiary_x2}")
print(f"Czy wystąpił alarm? {czy_wystapil_alarm}")
print(f"Czy wszystkie pomiary są prawidłowe? {czy_wszystkie_sa_prawidlowe}")