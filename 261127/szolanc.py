elvartHossz = 6
szavakSzama = 0
utolsoBetu = ""
while 1:
    szo = input(f"{szavakSzama+1}. szó: ")
    szoHossza = len(szo)
    if szoHossza != elvartHossz:
        print("A karakterek száma téves!\n")
        break
    elsoBetu = szo[0]
    if elsoBetu != utolsoBetu and utolsoBetu != "":
        print("Nem illeszkedett!\n")
        break
    utolsoBetu = szo[szoHossza-1]
    szavakSzama += 1

print(f"Helyes lépések száma: {szavakSzama}")
print(f"Szint: ", end="")
if szavakSzama <= 2:
    print("kezdő")
elif szavakSzama <= 5:
    print("közepes")
else:
    print("haladó")
