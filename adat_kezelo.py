def nev_letezik(nev,fajlnev="toplista.txt"):
    with open(fajlnev, "a" , encoding="utf-8"):
        pass
    with open(fajlnev, "r", encoding="utf-8") as fajl:
        for sor in fajl:
            sor = sor.strip()
            if sor != "":
                adatok = sor.split(";")
            if adatok[0].lower() == nev.lower():
                return True
        return False


def kerdesek_betoltese(fajlnev="kerdesek.txt"):
    kerdesek = []
    with open(fajlnev, "r", encoding="utf-8") as fajl:
        sorok = fajl.readlines()[1:] 
        for sor in sorok:
            sor = sor.strip()
            if sor != "":
                adatok = sor.split(";")
                kerdes_obj = {
                    "azonosito": int(adatok[0]),
                    "szint": int(adatok[1]),
                    "kategoria": adatok[2],
                    "kerdes": adatok[3],
                    "opciok": {
                        "A": adatok[4],
                        "B": adatok[5],
                        "C": adatok[6],
                        "D": adatok[7]
                    },
                    "helyes": adatok[8].strip().upper(),
                    "pont": int(adatok[9])
                }
                kerdesek.append(kerdes_obj)
    return kerdesek


def eredmeny_mentese(nev, pontszam, fajlnev="toplista.txt"):
    #Elmenti a játékos nevét és pontszámát a toplista fájl végére.#
    with open(fajlnev, "a", encoding="utf-8") as fajl:
        fajl.write(f"{nev};{pontszam}\n")


def toplista_lekerese(fajlnev="toplista.txt"):
    with open(fajlnev, "a", encoding="utf-8"):
        pass

    eredmenyek = []
    with open(fajlnev, "r", encoding="utf-8") as fajl:
        for sor in fajl:
            sor = sor.strip()
            if sor != "":
                adatok = sor.split(";")
                nev = adatok[0]
                pont = int(adatok[1])
                eredmenyek.append((nev, pont))

    for i in range(len(eredmenyek) - 1):
        for j in range(i + 1, len(eredmenyek)):
            if eredmenyek[i][1] < eredmenyek[j][1]:
                eredmenyek[i], eredmenyek[j] = eredmenyek[j], eredmenyek[i]

    return eredmenyek[:5]