import random
def veletlen_dobas():
    szam = random.randint(0,1)
    return szam

def lista():
    adatok = []
    for i in range(8):
        adatok.append(veletlen_dobas())
    return adatok

def konzol_kiir(x):
    for i in range(len(x)):
        if x[i] == 0:
            x[i] = "ÍRÁS"
        elif x[i] == 1:
            x[i] = "FEJ"
    for i in range(len(x)):
        if i == len(x) -1:
            print(x[i], end="")
        else:
            print(x[i], end="-")

def megszamlalas(y):
    db = 0 
    for i in y:
        if i == "FEJ":
            db += 1
    return f"A fejek száma: {db}"

def teljes():
    dobasok = lista()
    konzol_kiir(dobasok)
    megszam = megszamlalas(dobasok)
    print(f"\n{megszam}")