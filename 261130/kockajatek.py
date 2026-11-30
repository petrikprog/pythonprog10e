import random

def dobas():
    dobottSzam = random.randint(1,6)
    return dobottSzam

def pontszamitas(nev, dobasokSzama):
    osszPont = 0
    dobasok = []
    for i in range(dobasokSzama):
        dobottSzam = dobas()
        dobasok.append(dobottSzam)
        osszPont += dobottSzam
    print(f"{nev} dobásai:", *dobasok, sep=" ", end="")
    print(f". Összpontszám: {osszPont}")
           
    return osszPont

def gyoztes():
    dobasokSzama = random.randint(1,6)
    adamPont = pontszamitas("Ádám", dobasokSzama)
    gyorgyPont = pontszamitas("György", dobasokSzama)
    if adamPont > gyorgyPont:
        print("Ádám nyert.")
        return "A"
    elif gyorgyPont > adamPont:
        print("György nyert.")
        return "GY"
    else:
        print("Döntetlen.")
    return "D"

def jatek():
    adam = 0
    gyorgy = 0
    dontetlen = 0
    for i in range(5):
        if gyoztes() == "A":
            adam += 1
        elif gyoztes() == "GY":
            gyorgy += 1
        else:
            adam += 1
            gyorgy += 1
    if adam > gyorgy:
        print(f"A játékot Ádám nyerte {adam}-{gyorgy}-re")
    elif gyorgy > adam:
        print(f"A játékot György nyerte {gyorgy}-{adam}-re")
    else:
        print(f"A játék döntetlen ({adam}-{gyorgy})")


if __name__ == "__main__":
    jatek()