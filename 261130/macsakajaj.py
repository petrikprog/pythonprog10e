import random

def egyeniPontszam():
    joValasz = random.randint(0,5)
    pont = joValasz * 10
    return pont

def csapatPontszam():
    csapatPont = [0]*4
    jatekosokSzama = 4
    for i in range(jatekosokSzama):
        pont = egyeniPontszam()
        csapatPont[i] = pont
    return csapatPont

def pontOsszesites(csapatPont):
    osszPont = 0
    for pont in csapatPont:
        osszPont += pont
    return osszPont

def gyoztes(korSorszam, urmacskak, szuperegerek):
    print(f"{korSorszam}. kör:")
    urmacskakPont = pontOsszesites(urmacskak)
    szuperegerekPont = pontOsszesites(szuperegerek)
    print("űrmacskák: ", end="")
    for pont in urmacskak:
        print(pont, end=" ")
    print(f"-> {urmacskakPont} pont")
    print("szuperegerek: ", end="")
    for pont in szuperegerek:
        print(pont, end=" ")
    print(f"-> {szuperegerekPont} pont")
    if urmacskakPont > szuperegerekPont:
        print(f"A(z) {korSorszam}. kört az űrmacskák nyerték")
        return True
    elif szuperegerekPont > urmacskakPont:
        print(f"A(z) {korSorszam}. kört az szuperegerek nyerték")
        return False
    else:
        print(f"A(z) {korSorszam}. kör döntetlen lett")

def jatek():
    fordulokSzama = 7
    adamCsapata = 0
    dontetlen = 0
    nemAdamCsapata = 0
    for i in range(fordulokSzama):
        urmacskak = csapatPontszam()
        szuperegerek = csapatPontszam()
        nyertes = gyoztes(i+1, urmacskak, szuperegerek)
        if type(nyertes) == None:
            dontetlen += 1
        elif nyertes:
            adamCsapata += 1
        else:
            nemAdamCsapata += 1
    if adamCsapata > nemAdamCsapata:
        print("Ádám csapata nyert")
    elif adamCsapata < nemAdamCsapata:
        print("NemÁdám csapata nyert")
    else:
        print("Döntetlen")

if __name__ == "__main__":
    jatek()