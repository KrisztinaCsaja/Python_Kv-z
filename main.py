import adat_kezelo
import jatek_logika
import felulet

#játékos azonosítása
def jatekos_azonositasa():
    
    #meghatározzuk, hogy játszott-e már
    visszatero = felulet.jatszott_mar()

    while True:
        nev = felulet.nev_bekerese(visszatero)      #bekérjük a nevét
        letezik = adat_kezelo.nev_letezik(nev)      #ellenőrizzük, hogy létezik-e már a név a toplistában

        if visszatero and not letezik:              #már játszott, de  a neve nem található
            felulet.ismeretlen_nev()
        elif not visszatero and letezik:            #még nem játszott, de a neve már foglalt
            felulet.foglalt_nev()
        else:
            felulet.udvozles(nev, visszatero)
            return nev

#játék indítása
def jatek_inditasa():
    nev = jatekos_azonositasa()

    osszes_kerdes = adat_kezelo.kerdesek_betoltese()    #kérdések betöltése

    kivalasztott_kerdesek = jatek_logika.jatek_kerdesek_kivalasztasa(osszes_kerdes)     #véletlenszerű kérédásek kiválasztása

    darab = len(kivalasztott_kerdesek)      

    pontszam = 0        #kezdeti 0 pontszám meghatározása

    max_pont = jatek_logika.max_pontszam_szamitasa(kivalasztott_kerdesek)   

    sorszam = 1                 #sorszám meghatározása a kérdésekhez

    for kerdes in kivalasztott_kerdesek:        #végigmegy a kiválasztott kérdéseken

        felulet.kerdes_megjelenitese(kerdes, sorszam, darab)        #megjeleníti a kérdést és a válaszlehetőségeket

        valasz = felulet.valasz_bekerese()

        helyes = jatek_logika.valasz_ellenorzese(kerdes, valasz)    #játéklogikai modul meghatározza, hogy helyes-e a válasz

        if helyes:                                                  #növeli a pontszámot, ha helyes a válasz
            pontszam += jatek_logika.pontszam_szamitasa(kerdes)

        felulet.visszajelzes(helyes, kerdes)                        

        sorszam += 1                                                #következő kérdésre lépéshez növeli a sorszámot

    adat_kezelo.eredmeny_mentese(nev, pontszam)                     #eredmény mentése a toplistába

    felulet.eredmeny_megjelenitese(nev, pontszam, max_pont)

#főmenü vezérlése
def menu_vezerlese():
    while True:
        valasztas = felulet.fomenu()

        if valasztas == "1":
            jatek_inditasa()
        elif valasztas == "2":
            eredmenyek = adat_kezelo.toplista_lekerese()
            felulet.toplista_megjelenitese(eredmenyek)
        elif valasztas == "3":
            felulet.elkoszones()
            break

#program indítása
if __name__ == "__main__":
    menu_vezerlese()

#__name__ egy Python által automatikusan létrehozott változó.
#Ha közvetlenül a main.py fájlt futtatjuk, akkor az értéke "__main__" lesz.
#Ez biztosítja, hogy a főprogram csak közvetlen futtatáskor induljon el, ne pedig akkor, ha később egy másik modulból importáljuk.