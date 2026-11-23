ilosc_pomiarow = int(input("Ile pomiarów chcesz wprowadzić?: "))

pomiary = []

for i in range(ilosc_pomiarow):
    indeks = i + 1
    pomiar = int(input(f"Pomiar {indeks}: "))
    pomiary.append(pomiar)

if not pomiary:
    print("Brak pomiarów.")
else:
    print(f"Pierwszy pomiar: {pomiary[0]}")
    print(f"Ostatni pomiar: {pomiary[-1]}")

    pierwsze_trzy = pomiary[:3]
    print(f"Pierwsze trzy pomiary: {pierwsze_trzy}")

    ostatnie_trzy = pomiary[-3:]
    print(f"Ostatnie trzy pomiary: {ostatnie_trzy}")

    co_drugi = pomiary[::2]
    print(f"Co drugi pomiar: {co_drugi}")

    odwrocona_lista = pomiary[::-1]
    print(f"Odwrócona lista: {odwrocona_lista}")

kopia = pomiary.copy()

kopia[0] = 0

print(f"Oryginał: {pomiary}")
print(f"Kopia po zmianie: {kopia}")