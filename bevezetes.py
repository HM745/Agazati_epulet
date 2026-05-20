def bekeres():
    jatekos = input("Mi a neved?")
    szerep = input("Mi a szereped?")
    hp = 0
    if szerep == "varázsló":
        hp += 2
    elif szerep == "harcos":
        hp += 10
    else:
        hp += 8
    print(f"Jatékos neve:{jatekos}")
    print(f"Szerepkör:{szerep}")
    print(f"Üdvözlünk {jatekos}, {hp} életed van!")