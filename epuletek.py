import osztaly
def beolvasas():
    with open("epulet.txt", "r", encoding="utf-8") as file:
        sorok = file.readlines()
    file.close()
    return sorok

def obj_lista(sorok_elso:list) -> list[osztaly.Epulet]:
    adatok = []
    for i in range(1, len(sorok_elso)):
        sor = sorok_elso[i].strip()
        tulajdonsagok = sor.split("$")
        epulet = osztaly.Epulet(
            tulajdonsagok[0],
            tulajdonsagok[1],
            tulajdonsagok[2],
            tulajdonsagok[3].replace(",", "."),
            tulajdonsagok[4],
            tulajdonsagok[5]
        )
        adatok.append(epulet)
    return adatok

def epuletek_szama(epuletek_szam:list[osztaly.Epulet]):
    db = 0
    for i in epuletek_szam:
        db += 1
    return f"Epületek száma: {db}"

def magasabb(magas:list[osztaly.Epulet]):
    meter = 0
    for i in magas:
        if i.magassag > 169:
            meter +=1
    return f"Az 555 lábnál magasabb épületek száma: {meter}"

def legoregebb(epuletek:list[osztaly.Epulet]):
    min_index = 0
    for i in range(len(epuletek)):
        if epuletek[min_index].ev > epuletek[i].ev:
            min_index = i
    return f"A legöregebb épület országa: {epuletek[min_index].orszag}"

def teljes():
    sorok = beolvasas()
    epuletek = obj_lista(sorok)
    epuletek_szam = epuletek_szama(epuletek)
    magas = magasabb(epuletek)
    oreg = legoregebb(epuletek)
    print(epuletek_szam)
    print(magas)
    print(oreg) 