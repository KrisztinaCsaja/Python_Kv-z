import random


def jatek_kerdesek_kivalasztasa(osszes_kerdes):
    kivalasztott = []
    for szint in range(1, 6):
        szint_kerdesei = []
        for kerdes in osszes_kerdes:
            if kerdes["szint"] == szint:
                szint_kerdesei.append(kerdes)

        if len(szint_kerdesei) > 0:
            veletlen_kerdes = random.choice(szint_kerdesei)
            kivalasztott.append(veletlen_kerdes)

    return kivalasztott


def valasz_ellenorzese(kerdes, jatekos_valasza):
    tiszta_valasz = jatekos_valasza.strip().upper()
    return tiszta_valasz == kerdes["helyes"]


def pontszam_szamitasa(kerdes):
    return kerdes["pont"]


def max_pontszam_szamitasa(kivalasztott_kerdesek):
    osszeg = 0
    for kerdes in kivalasztott_kerdesek:
        osszeg += kerdes["pont"]
    return osszeg