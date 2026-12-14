het = ["Hétfő", "Kedd", "Szerda", "Csütörtök", "Péntek", "Szombat", "Vasárnap"]
ajandekokSzama = []
# könnyebb lenne dictionaryval :) 
def ajandekokBekerese():
    for i in range(len(het)):
        ajandekSzama = int(input(f"{het[i]}: "))
        ajandekokSzama.append(ajandekSzama)

def osszAjandek():
    ossz = 0
    for szam in ajandekokSzama:
        ossz += szam
    return ossz

def napiAtlag():
    ossz=osszAjandek()
    napokSzama = 7
    atlag = ossz/napokSzama
    return round(atlag, 2)

def legjobbNap():
    legtobb = 0
    legtobbNap = ""
    for i in range(len(het)):
        szam = ajandekokSzama[i]
        nap = het[i]
        if szam > legtobb:
            legtobb = szam
            legtobbNap = nap
    print(f"Legtöbb ajándék {legtobbNap}-on volt.")

def legalabbAjandek(legalabb=100):
    elerte = 0
    for szam in ajandekokSzama:
        if szam >= legalabb:
            elerte += 1
    return elerte

def minosites(darabszam):
    cel = 700
    if darabszam >= cel:
        print("Értékelés: Szép munka, manók!")
    else:
        lemaradas = cel - darabszam
        print(f"Értékelés: a {lemaradas} ajándék.")

if __name__ == "__main__":
    ajandekokBekerese()
    print()
    ossz = osszAjandek()
    print(f"Elkészült ajándékok: {ossz} db")
    print(f"Napi átlag: {napiAtlag()} db")
    print(f"Legalább 100 ajándék készült: {legalabbAjandek(100)} napon")
    minosites(ossz)
