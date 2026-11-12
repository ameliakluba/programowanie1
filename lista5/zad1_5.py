import numpy as np

ilosc_pomiarow = int(input("Ile pomiarów chcesz wprowadzić?: "))
pomiary = []

for i in range(ilosc_pomiarow):
    indeks = i + 1
    pomiar = int(input(f"Pomiar {indeks}: "))
    pomiary.append(pomiar)

pomiary = np.array(pomiary)

print(f"Pomiary: {pomiary}")
print(f"Średnia: {(np.mean(pomiary))}")
print(f"Minimum: {(np.min(pomiary))}")
print(f"Maksimum: {(np.max(pomiary))}")
print(f"Rozstęp: {(np.max(pomiary)) - (np.min(pomiary))}")