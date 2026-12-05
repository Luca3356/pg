# Příklad 2: Práce s externími knihovnami a soubory
# Zadání:
# Napište funkci `fetch_and_save_data`, která:
# 1. Načte data z URL (https://jsonplaceholder.typicode.com/posts).
# 2. Do staženého json souboru přidá klíč `userName` s hodnotou jména uživatele podle klíče `userId` z URL (např. 1 -> "Leanne Graham").
# 3. Data uloží do souboru `data.json` ve formátu JSON.
# Použijte knihovny `requests` a `json`.

import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"
user_names = {
    1: "Leanne Graham",
    2: "Ervin Howell",
    3: "Clementine Bauch",
    4: "Patricia Lebsack",
    5: "Chelsey Dietrich",
    6: "Mrs. Dennis Schulist",
    7: "Kurtis Weissnat",
    8: "Nicholas Runolfsdottir V",
    9: "Glenna Reichert",
    10: "Clementina DuBuque"
}

def fetch_and_save_data():
    # ZDE NAPIŠTE VÁŠ KÓD
    response = requests.get(url)
    data = response.json()
    for post in data:
        user_id = post["userId"]
        post["userName"] = user_names[user_id]
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f)

    return True         
# vysledek = fetch_and_save_data()
# print("Vrátila funkce True?", vysledek)

# with open("data.json", "r", encoding="utf-8") as f:
#     ulozene_data = json.load(f)

# print("Počet záznamů:", len(ulozene_data))
# print("První záznam:", ulozene_data[0])

# Pytest testy pro Příklad 2
from unittest.mock import patch, MagicMock, mock_open

def test_fetch_and_save_data():
    mock_data = [
        {"userId": 1, "id": 1, "title": "Test post", "body": "This is a test."}
    ]
    with patch("requests.get") as mock_get:
        mock_get.return_value = MagicMock(ok=True, status_code=200, json=MagicMock(return_value=mock_data), text=json.dumps(mock_data), content=json.dumps(mock_data))

        with patch("builtins.open", mock_open()) as mock_file:
            assert fetch_and_save_data() == True
            mock_file().write.call_args[0][0] == json.dumps([
                {
                    "userId": 1,
                    "id": 1,
                    "title": "Test post",
                    "body": "This is a test.",
                    "userName": "Leanne Graham"
                }
            ])
import json
import requests

TODOS_URL = "https://jsonplaceholder.typicode.com/todos"

# def save_todo_summaries(url=TODOS_URL, filename="todos_summary.json"):
#     web = requests.get(TODOS_URL)
#     data = web.json()
def save_todo_summaries(url=TODOS_URL, filename="todos_summary.json"):
    web = requests.get(url)
    data = web.json()

    for todo in data:
        if todo["completed"]:
            todo["status_label"] = "Hotovo"
        else:
            todo["status_label"] = "Rozpracováno"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return True
    # 1. Stáhni data přes requests.get(url) a převeď přes .json()
    # 2. V cyklu for doplň do každého záznamu "status_label"
    # 3. Ulož do souboru přes with open(..., "w", encoding="utf-8") a json.dump(...)
    # 4. Vrať True
    pass

# Příklad 2: Práce s externími knihovnami a soubory
# Zadání:
# Napište funkci `fetch_and_save_data`, která:
# 1. Načte data z URL (https://jsonplaceholder.typicode.com/posts).
# 2. Do staženého json souboru přidá klíč `userName` s hodnotou jména uživatele podle klíče `userId` z URL (např. 1 -> "Leanne Graham").
# 3. Data uloží do souboru `data.json` ve formátu JSON.
# Použijte knihovny `requests` a `json`.

import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"
user_names = {
    1: "Leanne Graham",
    2: "Ervin Howell",
    3: "Clementine Bauch",
    4: "Patricia Lebsack",
    5: "Chelsey Dietrich",
    6: "Mrs. Dennis Schulist",
    7: "Kurtis Weissnat",
    8: "Nicholas Runolfsdottir V",
    9: "Glenna Reichert",
    10: "Clementina DuBuque"
}

def fetch_and_save_data():
    web = requests.get(url)
    prepis = web.json()
    for seznam in prepis:
        user_id = seznam["userID"]
        seznam["userName"] = user_names[user_id]
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f)
    return True
    # ZDE NAPIŠTE VÁŠ KÓD
#  Cvičný příklad: Doplnění názvu oddělení k zaměstnancům
# Máš URL [https://jsonplaceholder.typicode.com/users](https://jsonplaceholder.typicode.com/users) a slovník departments (podle id uživatele doplníš název oddělení). Napiš funkci save_users_with_departments(), která:

# Stáhne data z URL přes requests.get(url) a převede je přes .json().

# V cyklu for doplní každému záznamu klíč "department" podle jeho id ze slovníku departments.

# Uloží upravená data do souboru "users_departments.json" přes with open(..., "w", encoding="utf-8") as f: a json.dump(...).

# Vrátí True.       
    import requests
    import json
url = "https://jsonplaceholder.typicode.com/posts"
def save_users_with_departments():
    seznam = requests.get(url)
    data = requests.json()
    for vysledek in data:
        departments= data["department"]
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f)
    return True


