# Apufunktiot Sarjasuosittelija-työpajaan.
# Tätä tiedostoa ei tarvitse muokata.

import pandas as pd
import matplotlib.pyplot as plt


def piirra_palkit(tulokset, otsikko, akselin_nimi):
    """Piirtää vaakapylväskuvaajan. tulokset on pandas Series, jossa nimet ja luvut."""
    tulokset = tulokset.sort_values()          # pienin alas, suurin ylös
    plt.figure(figsize=(8, 0.5 * len(tulokset) + 1))
    plt.barh(tulokset.index, tulokset.values, color="tab:purple")
    plt.xlabel(akselin_nimi)
    plt.title(otsikko)
    plt.show()


def tarkista_samankaltaisuus(funktio):
    """Testaa oppilaan kirjoittamaa samankaltaisuus-funktiota kolmella esimerkillä."""
    elokuvat = ["A", "B", "C"]
    testit = [
        ([5, 4, 0], [5, 4, 3], 1.0, "Sama maku"),
        ([5, 1, 0], [1, 5, 0], 0.0, "Täysin eri maku"),
        ([5, 3, 0], [3, 3, 0], 0.75, "Melkein sama maku"),
    ]
    try:
        for minun, toisen, oikea, kuvaus in testit:
            tulos = funktio(pd.Series(minun, index=elokuvat), pd.Series(toisen, index=elokuvat))
            if round(tulos, 2) != oikea:
                print(f"Ei ihan. Testi '{kuvaus}' antoi {tulos}, mutta oikea vastaus on {oikea}.")
                print("Tarkista ero- ja pisteet-rivit ja aja solu uudelleen.")
                return
        print("Oikein! Funktio toimii.")
    except Exception:
        print("Jotain on vielä pielessä. Korvasitko kaikki kolme pistettä (...)?")
        print("Kysy ohjaajalta apua, jos ongelma ei ratkea.")
