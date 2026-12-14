import random
kod = []
tippek = []

def kodgeneralas(hossz=4):
    for _ in range(hossz):
        while True:
            szam = random.randint(0,9)
            if szam not in kod:
                kod.append(szam)
                break

def szamBekeres(probalkozasSzama, hossz=4):
    tipp = ""
    while True:
        tipp = input(f"{probalkozasSzama}. próbálkozás: ")
        int(tipp) #errornak
        tippHossz = len(tipp)
        if tippHossz != hossz:
            print("HIBÁS MENNYISÉGŰ SZÁMJEGY!")
            continue
        correct = True
        seen = []
        for szam in tipp:
            if szam in seen:
                print("NEM MINDEN SZÁMJEGY KÜLÖNBÖZŐ!")
                correct = False
                break
            seen.append(szam)
        if correct:
            break
    return tipp

def jo_helyen(kod, tipp):
    joHelyen = 0
    for i in range(len(kod)):
        kodSzam = kod[i]
        tippSzam = int(tipp[i])
        if kodSzam == tippSzam:
            joHelyen += 1
    return joHelyen

def rossz_helyen(kod, tipp):
    rosszHelyen = 0
    for i in range(len(kod)):
        kodSzam = kod[i]
        tippSzam = int(tipp[i])
        if tippSzam in kod and kodSzam != tippSzam:
            rosszHelyen += 1
    return rosszHelyen

def nehezsegiSzintValaszto():
    valasztas = 0
    while True:
        valasztas = int(input("Válassz nehézségi szintet (3,4,5): "))
        if valasztas >= 3 and valasztas <= 5:
            break
        print("HELYTELEN VÁLASZTÁS!")
    return valasztas
def main():
    hossz = nehezsegiSzintValaszto()
    kodgeneralas(hossz)
    siker = False
    for i in range(1, 11):
        tipp = szamBekeres(i, hossz)
        tippek.append(tipp)
        joHelyen = jo_helyen(kod, tipp)
        rosszHelyen = rossz_helyen(kod, tipp)
        hibas = hossz - joHelyen - rosszHelyen
        if joHelyen == hossz:
            print("Gratulálok! Kinyitottad a ládát!")
            siker = True
            break
        print(f"Jó helyen: {joHelyen}; rossz helyen: {rosszHelyen}; hibás: {hibas}")
    if not siker:
        print(f"Sajnos ez nem sikerült. Kód: ", end="")
        print(*kod,sep="")

if __name__ == "__main__":
    main()
        