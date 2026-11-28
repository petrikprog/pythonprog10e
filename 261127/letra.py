dobasok = [3, 1, 1, 2, 1, 5, 5, 4, 4, 4, 1, 2, 3, 6, 4, 6, 1, 4]
mezo = 0
letrakSzama = 0

print("2. feladat")
for dobas in dobasok:
    mezo += dobas
    if mezo % 10 == 0:
        mezo -= 3
        letrakSzama += 1
    print(mezo, end=" ")

print("\n3. feladat")
print(f"A játék során {letrakSzama} alkalommal lépett létrára.")

print("4. feladat")
if mezo >= 45:
    print("A játékot befejezte.")
else:
    print("A játékot abbahagyta.")