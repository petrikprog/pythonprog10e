import random
pontok = []
nyeremenyek = [0, 100, 250, 500, 1000, 5000, 10000]

def porgetes():
    porgetettIndex = random.randint(0, len(nyeremenyek)-1)
    porgetettNyeremeny = nyeremenyek[porgetettIndex]
    return porgetettNyeremeny

def uj_porgetes(pont):
    pontok.append(pont)
    print(f"{pont} pontszám sikeresen rögzítve.")

def eredmenyek():
    porgetesekSzama = len(pontok)
    print(f"Eddig {porgetesekSzama} pörgetés volt.")
    return porgetesekSzama

def osszpontszam():
    osszPontszam = 0
    for pont in pontok:
        osszPontszam += pont
    print(f"Az összpontszám {osszPontszam}")
    return osszPontszam

def szerencses_porgetesek(hatar):
    szerencsesPorgetesek = 0
    for pont in pontok:
        if pont >= hatar:
            szerencsesPorgetesek += 1
    print(f"Szerencsés pörgetések száma: {szerencsesPorgetesek}")

def legjobb_porgetes():
    legjobbPorgetes = 0
    for pont in pontok:
        legjobbPorgetes = max(legjobbPorgetes, pont)
    print(f"Legjobb pörgetés: {legjobbPorgetes}")

def nyeremeny(celpont):
    osszPontszam = osszpontszam()
    if osszPontszam >= celpont:
        print("Megnyerted a fődíjat!")

def uj_jatek():
    pontok.clear()


if __name__ == "__main__":
    while 1:
        print("1 - Új játék\n2 - Új pörgetés\n3 - Eredmények\n4 - Összpontszám\n5 - Szerencsés pörgetés\n6 - Legjobb pörgetés\n7 - Nyeremény\n0 - Kilépés")
        valasztas = int(input())
        match valasztas:
            case 0:
                print("KILÉPÉS")
                break
            case 1:
                uj_jatek()
            case 2:
                uj_porgetes(porgetes())
            case 3:
                eredmenyek()
            case 4:
                osszpontszam()
            case 5:
                hatar = int(input("Határ:  "))
                szerencses_porgetesek(hatar)
            case 6:
                legjobb_porgetes()
            case 7:
                celpont = int(input("Célpont: "))
                nyeremeny(celpont)
            case _:
                print("ÉRVÉNYTELEN ÉRTÉK!")