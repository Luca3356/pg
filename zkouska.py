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

# Napiš funkci sum_valid_sales(sales), která sečte platné tržby ze seznamu sales (total = 0):

# Pokud je tržba menší než 0 (sale < 0), přeskoč ji (continue) — jde o chybný záporný záznam.

# Pokud je tržba rovna 0 (sale == 0), ukonči cyklus (break) — narazila jsi na konec směny / prázdný konec seznamu.

# Jinak přičti tržbu k total (total += sale) a vrať total.

# def sum_valid_sales(sales):
#     total = 0
#     for cena in sales:
#         if cena < 0:
#             continue
#         if cena == 0:
#             break
#         total += cena
#     return total
        
# Napiš funkci count_alerts(messages), která projde seznam textových zpráv messages a spočítá důležitá hlášení (alert_count = 0):

# Pokud je zpráva prázdný řetězec (msg == ""), přeskoč ji (continue) — prázdný řádek nic neříká.

# Pokud je zpráva přesně "STOP", ukonči cyklus (break) — dál už se nečte.

# Jinak přičti 1 k alert_count (alert_count += 1) a na konci vrať alert_count.
# def count_alerts(messages):
#     alert_count = 0
#     for zprava in messages:
#         if zprava == "":
#             continue
#         if zprava == "STOP":
#             break
#         alert_count += 1
#     return alert_count

# Napiš funkci count_valid_temperatures(temperatures), která projde seznam naměřených teplot a spočítá platná měření (valid_count = 0):

# Pokud je teplota menší než -50, přeskoč ji.

# Pokud je teplota rovna 999, ukonči cyklus.

# Jinak započti platnou teplotu a na konci vrať valid_count.
# def count_valid_temperatures(temperatures):
#     valid_cound = 0
#     for teplota in temperatures:
#         if teplota < -50:
#             continue
#         if teplota == 999:
#             break
#         valid_cound += 1
#     return valid_cound

# Příklad 1: Práce s podmínkami a cykly
# Zadání:
# Napište funkci `process_numbers`, která přijme seznam celých čísel. 
# Funkce vrátí nový seznam, který obsahuje pouze čísla větší než 5, vynásobená 2.
# Pokud seznam obsahuje číslo 10, ukončete zpracování seznamu a vraťte dosud vytvořený seznam.

def process_numbers(numbers):
    result = []
    for num in numbers:
        if num == 10:
            break
        if num > 5:
            result.append(num * 2)
    return result



# Pytest testy pro Příklad 1
def test_process_numbers():
    assert process_numbers([1, 6, 3, 10, 8]) == [12]
    assert process_numbers([7, 8, 10, 12]) == [14, 16]
    assert process_numbers([1, 2, 3, 4]) == []
    assert process_numbers([5, 6, 7, 15]) == [12, 14, 30]