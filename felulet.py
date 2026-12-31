#egységes fejléc
def fejlec(cim, szelesseg=40):
    print()
    print("=" * szelesseg)
    print(cim.center(szelesseg))
    print("=" * szelesseg)

def fomenu():
    fejlec("KVÍZJÁTÉK")
    
    print("1. Játék indítása")
    print("2. Toplista megtekintése")
    print("3. Kilépés")
    print()

    while True:
        valasztas = input("Válassz a menüpontok közül: ").strip()

        if valasztas in ["1", "2", "3"]:
            return valasztas

        print("Érvénytelen választás! Próbáld újra!")

#Új vagy visszatérő játékos meghatározása
def jatszott_mar():
    while True:
        valasz = input("Játszottál már a játékkal? (I/N): ")
        valasz = valasz.strip().upper()

        if valasz == "I":
            return True
        elif valasz == "N":
            return False
        else:
            print("Kérlek, I vagy N betűt adj meg!")
        
#Játékos név bekérése
def nev_bekerese(visszatero):
    while True:
        if visszatero:
            nev = input("Add meg a korábban használt neved: ")
        else:
            nev = input("Válassz magadnak játékosnevet: ")

        nev = nev.strip()

        if nev != "" and ";" not in nev:
            return nev

        print("Adj meg érvényes nevet!")

#Foglalt játékosnév jelzése
def foglalt_nev():
    print("Ez a név már foglalt!")
    print("Kérlek válassz másik nevet!")

#Ismeretlen játékosnév jelzése
def ismeretlen_nev():
    print("A megadott játékosnév nem található a nyilvántartásban!")

#Játékos üdvözlése
def udvozles(nev, visszatero):
    print()

    if visszatero:
        print(f"Üdv újra, {nev}!")
    else:
        print(f"Üdvözlünk a kvízjátékban, {nev}!")

    print("Sok sikert a játékhoz!")

#Kérdés és válasz megjelenítése
def kerdes_megjelenitese(kerdes, sorszam, darab):
    fejlec(f"{sorszam}/{darab}. kérdés")

    print(f"Nehézségi szint: {kerdes['szint']}")
    print(f"Kategória: {kerdes['kategoria']}")
    print(f"Elérhető pont: {kerdes['pont']}")

    print()
    print(kerdes["kerdes"])
    print()

    for betu, valasz in kerdes["opciok"].items():
        print(f"{betu}: {valasz}")

#válasz bekérése
def valasz_bekerese():
    while True:
        valasz = input("Válaszod (A, B, C, D): ")
        valasz = valasz.strip().upper()

        if valasz in ["A", "B", "C", "D"]:
            return valasz

        print("Csak A, B, C, vagy D válasz adható meg!")

#válasz eredményének megjelenítése
def visszajelzes(helyes, kerdes):
    print()

    if helyes:
        print("Helyes válasz")
        print(f"Szerzett pont: {kerdes['pont']}")
    else:
        print("Helytelen válasz!")

        betu = kerdes["helyes"]
        szoveg = kerdes["opciok"][betu]

        print(f"A helyes válasz: {betu}: {szoveg}")
        print("Szerzett pont: 0")

#végeredmény megjelenítése
def eredmeny_megjelenitese(nev, pontszam, max_pont):
    fejlec("JÁTÉK VÉGE")
    
    print(f"Játékos neve: {nev}")
    print(f"Elért pontszám: {pontszam}")
    print(f"Maximális pontszám: {max_pont}")

    print()
    print("Az eredményed mentésre került.")

#toplista megjelenítése
def toplista_megjelenitese(eredmenyek):
    fejlec("TOPLISTA")
    
    if len(eredmenyek) == 0:
        print("Még nincs elmentett eredmény.")
    else:
        helyezes = 1

        for nev, pont in eredmenyek:
            print(f"{helyezes}. {nev} : {pont} pont")
            helyezes +=1  

#elköszönés
def elkoszones():
    fejlec("VISZONTLÁTÁSRA!")

    print("Köszönjük, hogy játszottál!")


