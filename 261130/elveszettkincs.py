import random

def tortenetGeneralasa():
    helyszinek = ["wc", "régi templom", "autó", "pince"]
    helyszin = helyszinek[random.randint(0, len(helyszinek)-1)]
    kincsJelzok = ["rejtélyes", "óriás", "kicsi", "nem létező"]
    kincsJelzo = kincsJelzok[random.randint(0, len(kincsJelzok)-1)]
    print(f"A {helyszin} mélyén egy {kincsJelzo} kincs rejlik, amelyről azt tartják, hogy hatalmas erővel rendelkezik. Ahhoz, hogy megszerezd, először meg kell oldanod néhány logikai feladványt és kikerülnöd az ösi csapdákat.")

def szamkitalalos():
    print("Össz 10 pont kaphatsz.")
    pont = 10
    szam = random.randint(1,100)
    while 1:
        tipp = int(input("Találd ki a számot 1 és 100 között: "))
        if tipp > szam:
            print("Kisebb")
        elif tipp < szam:
            print("Nagyobb")
        else:
            print("Gratulálok, tovább haladhatsz a következő szobába.")
            return pont
        pont -= 1

def titkosiras():
    print("Össz 10 pont kaphatsz.")
    pont = 10
    szavak = ["kacsa", "cukor", "kaja", "kincs"]
    szo = szavak[random.randint(0, len(szavak)-1)]
    eltolas = random.randint(1, 25)
    titkosSzo = ""
    for betu in szo:
        #nem jutnak eszembe változónevek
        charKod = ord(betu)
        betuCharKod = charKod - 97
        eltolassal = (betuCharKod + eltolas) % 26
        charKodTitkos = eltolassal + 97
        titkosBetu = chr(charKodTitkos)
        titkosSzo += titkosBetu
    while 1:
        tipp = input(f"Fejtsd meg a titkosírást: {titkosSzo}: ")
        if tipp == szo:
            print("Gratulálok, tovább haladhatsz.")
            return pont
        pont -= 1

def rejtveny():
    print("Össz 10 pontot kaphatsz.")
    pont = 10
    megoldas = "betegség"
    while 1:
        tipp = input("Mi az, el tudod kapni, de nem tudod eldobni? ")
        if tipp.lower() == megoldas:
            print("Gratulálok, tovább haladhatsz.")
            return pont

def jatek():
    tortenetGeneralasa()
    szobakSzama = 5
    pont = 0
    for i in range(szobakSzama):
        print(f"{i+1}. szoba: ")
        feladvany = random.randint(1,3)
        match feladvany:
            case 1:
                pont += szamkitalalos()
            case 2:
                pont += titkosiras()
            case 3:
                pont += rejtveny()
    if pont >= szobakSzama * 5:
        print("Gratulálok, megtaláltad a kincset.")
    else:
        print("Nem sikerült! A kincs elveszett.")

if __name__ == "__main__":
    jatek()

