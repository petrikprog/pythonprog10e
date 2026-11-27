tulelok = ["Anna", "Bence", "Csilla", "Dani"]

def uj_tulelo(nev):
    if nev in tulelok:
        print(f"{nev} már jelenleg is a csapat tagja.")
    else:
        tulelok.append(nev)
        print(f"{nev} csatlakozott a csapathoz.")

def csapat_kiirasa():
    print(*tulelok, sep="\n")
    teljesLetszam = len(tulelok)
    print(f"Teljes létszám {teljesLetszam}")

def tulelo_keresese(nev):
    if nev in tulelok:
        print(f"{nev} a csapat tagja.")
    else:
        print(f"{nev} nem a csapat tagja.")

def tulelo_eltavolitasa(nev):
    if nev in tulelok:
        tulelok.remove(nev)
        print(f"{nev} törölve a csapatból.")
    else:
        print(f"Nincs {nev} nevű túlélő.")

def letszamellenorzes(minimum):
    letszam = len(tulelok)
    if letszam < minimum:
        print(f"VESZÉLY! A túlélők száma kevesebb, mint {minimum}.")

def csapat_feloszlatasa():
    tulelok.clear()
    print(tulelok)
