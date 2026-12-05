# Příklad 1: Práce s podmínkami a cykly
#
# Napište funkci prevod_na_znamky(body), která přijme seznam bodů z testu
# (celá čísla) a vrátí NOVÝ seznam známek podle této tabulky:
#
#   90 - 100 bodů  -> "A"
#   80 -  89 bodů  -> "B"
#   70 -  79 bodů  -> "C"
#   60 -  69 bodů  -> "D"
#   50 -  59 bodů  -> "E"
#    0 -  49 bodů  -> "F"
#
# Pokud je hodnota mimo rozsah 0 - 100 (např. -5 nebo 120), zapište místo známky
# text "neplatne".
#
# Program spusťte: python zkouska1.py
# Pokud je řešení správné, vypíše se na konci "VSE V PORADKU", jinak program spadne.


def prevod_na_znamky(body):
    znamky = []
    for num in body:
        if num < 0 or num > 100:
            znamky.append("neplatne")
            continue

        if num >= 90:
            znamky.append("A")
        elif num >= 80:
            znamky.append("B")
        elif num >= 70:
            znamky.append("C")
        elif num >= 60:
            znamky.append("D")
        elif num >= 50:
            znamky.append("E")
        else:
            znamky.append("F")

    return znamky


if __name__ == "__main__":
    vysledek = prevod_na_znamky([95, 82, 71, 64, 50, 49])
    print(vysledek)
    assert vysledek == ["A", "B", "C", "D", "E", "F"], "Spatny prevod bodu na znamky"

    vysledek = prevod_na_znamky([100, 90, 89, 0, 59, 60])
    print(vysledek)
    assert vysledek == ["A", "A", "B", "F", "E", "D"], "Spatne osetrene hranicni hodnoty"

    vysledek = prevod_na_znamky([-5, 120, 75])
    print(vysledek)
    assert vysledek == ["neplatne", "neplatne", "C"], "Spatne osetrene neplatne hodnoty"

    vysledek = prevod_na_znamky([])
    print(vysledek)
    assert vysledek == [], "Prazdny seznam ma vratit prazdny seznam"

    print("Funkce prevod_na_znamky() pracuje spravne")

    print("VSE V PORADKU")