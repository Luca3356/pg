# Cvičný příklad: Počítání platných cen
# Napiš funkci count_valid_prices(prices), která dostane seznam cen (prices) a vrátí počet (int, na začátku count = 0) platných cen podle těchto pravidel:

# Pokud je cena menší nebo rovna nule (price <= 0), přeskoč ji (continue) — neplatná cena.

# Pokud je cena větší než 1000, ukonči cyklus (break) — dál už se ceny nepočítají.

# Jinak započítej platnou cenu (count += 1).

# def count_valid_prices(prices):
#     count = 0
#     for cena in prices:
#         if cena <= 0:
#             continue
#         if cena > 1000:
#             break
#         count += 1
#     return count
# print(count_valid_prices([150, 0, -20, 490, 1200, 80]))

# Cvičný příklad: Kontrola zůstatku na účtu
# Napiš funkci check_transactions(transactions), která dostane seznam celých čísel (transactions) — kladná čísla znamenají příjmy, záporná čísla výdaje.

# Pravidla:

# Začni s počátečním zůstatkem 0.

# Procházej seznam postupně po jednotlivých položkách.

# Pokud narazíš na nulu (0), přeskoč ji a pokračuj dál.

# Pokud by aktuální zůstatek po přičtení položky klesl pod -500, do zůstatku už tuto položku nepřičítej a okamžitě ukonči zpracování celého seznamu.

# Jinak položku přičti k zůstatku.

# Na konci vrať výsledný zůstatek.

#
# input ("Napiš body: ") 

# def collect_points(events):
#     num = 0
#     for pocet in events:
#         if pocet < 0:
#             continue
#         if pocet + num > 50:
#             break
#         else:
#             num += pocet
       
#     return num
# print(collect_points([20, -10, 25, 15, 5])) 





