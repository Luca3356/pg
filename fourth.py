def je_tah_mozny(figurka, cilova_pozice, obsazene_pozice):
<<<<<<< HEAD
    """
    Ověří, zda se král nebo jezdec může přesunout na danou pozici.

    :param figurka: Slovník s klíči 'typ' a 'pozice' (např. {"typ": "král", "pozice": (4, 4)})
    :param cilova_pozice: N-tice (řádek, sloupec)
    :param obsazene_pozice: Množina obsazených pozic
    :return: True, pokud je tah možný, jinak False
    """
    akt_radek, akt_sloupec = figurka["pozice"]
    cil_radek, cil_sloupec = cilova_pozice
    typ = figurka["typ"]

    # 1. KROK: Je cílová pozice na šachovnici? (řádky i sloupce 1 až 8)
    if not (1 <= cil_radek <= 8 and 1 <= cil_sloupec <= 8):
        return False

    # 2. KROK: Je cílová pozice volná?
    if cilova_pozice in obsazene_pozice:
        return False

    # 3. KROK: Pohyb podle typu figury
=======
    if not (1 <= cil_radek <= 8 and 1 <= cil_sloupec <= 8):
        return False

    if cilova_pozice in obsazene_pozice:
        return False

>>>>>>> ef9b567ca42610dbe8d3fbef26bb7d32c8b7c190
    dr = abs(cil_radek - akt_radek)
    ds = abs(cil_sloupec - akt_sloupec)

    if typ == "král":
        return dr <= 1 and ds <= 1 and (dr + ds > 0)

    elif typ == "jezdec":
        return (dr == 2 and ds == 1) or (dr == 1 and ds == 2)

    return False


if __name__ == "__main__":
    kral = {"typ": "král", "pozice": (4, 4)}
    jezdec = {"typ": "jezdec", "pozice": (3, 3)}
    obsazene_pozice = {(4, 4), (5, 5), (3, 5)}

    # Testy pro krále
    print(je_tah_mozny(kral, (5, 5), obsazene_pozice))   # False (obsazeno)
    print(je_tah_mozny(kral, (5, 4), obsazene_pozice))   # True (o 1 pole dolů)
    print(je_tah_mozny(kral, (6, 6), obsazene_pozice))   # False (příliš daleko - o 2 pole)
    print(je_tah_mozny(kral, (0, 4), obsazene_pozice))   # False (mimo šachovnici)

    # Testy pro jezdce
    print(je_tah_mozny(jezdec, (5, 4), obsazene_pozice)) # True (tvar L: 2 dolů, 1 doprava)
    print(je_tah_mozny(jezdec, (5, 5), obsazene_pozice)) # False (obsazeno)
    print(je_tah_mozny(jezdec, (4, 6), obsazene_pozice)) # False (neni tvar L)
<<<<<<< HEAD
    print(je_tah_mozny(jezdec, (10, 3), obsazene_pozice))# False (mimo šachovnici)
=======
    print(je_tah_mozny(jezdec, (10, 3), obsazene_pozice))# False (mimo šachovnici)
>>>>>>> ef9b567ca42610dbe8d3fbef26bb7d32c8b7c190
