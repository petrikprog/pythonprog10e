asvanyok = [12, 5, 8, 20, 3]

def uj_minta(tomeg):
    asvanyok.append(tomeg)

def mintak_kiirasa():
    print(*asvanyok)

def ossz_tomeg():
    osszTomeg = 0
    for asvany in asvanyok:
        osszTomeg += asvany
    print(f"Össztömeg: {osszTomeg}")
    return osszTomeg

def ertekes_mintak(minimum):
    ertekesMintak = 0
    for asvany in asvanyok:
        if asvany > minimum:
            ertekesMintak += 1
    print(f"Értékes minták száma: {ertekesMintak}")

def legnehezebb_minta():
    legnehezebbMinta = 0
    for asvany in asvanyok:
        legnehezebbMinta = max(legnehezebbMinta, asvany)
    print(f"Legnehezebb minta: {legnehezebbMinta}")

def rakomany_ellenorzes(maximum):
    osszTomeg = ossz_tomeg()
    if osszTomeg > maximum:
        print("TÚLTERHELÉS!")

def minta_kidobasa(tomeg):
    if tomeg in asvanyok:
        asvanyok.remove(tomeg)
    else:
        print("Nincs ilyen tömegű minta.")