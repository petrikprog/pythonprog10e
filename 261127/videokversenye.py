likeok = [120, 350, 80, 1000, 210, 45, 670]

def uj_video(lajkok):
    likeok.append(lajkok)

def videok_kiirasa():
    print(*likeok, sep="\n")

def ossz_lajk():
    osszLike = 0
    for like in likeok:
        osszLike += like
    print(f"Össz like {osszLike}")

def viral_video(minimum):
    viralSzama = 0
    for like in likeok:
        if like >= minimum:
            viralSzama += 1
    print(f"{viralSzama} viral videó van.")

def legnepszerubb():
    legnepszerubbVideo = 0
    for like in likeok:
        legnepszerubbVideo = max(legnepszerubbVideo, like)
    print(f"Legtöbb like: {legnepszerubbVideo}")

def nepszerusegi_sorrend():
    likeok.sort(reverse=True)

def video_torlese(lajkok):
    if lajkok in likeok:
        likeok.remove(lajkok)
    else:
        print(f"Nem található videó {lajkok} számú like-kal.")
