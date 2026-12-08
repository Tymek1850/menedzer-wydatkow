import json

def zapisz_wydatki(lista_wydatkow, nazwa_pliku="wydatki.json"):
    with open(nazwa_pliku, "w", encoding="utf-8") as plik:
        json.dump(lista_wydatkow, plik, indent=4, ensure_ascii=False)

def wczytaj_wydatki(nazwa_pliku="wydatki.json"):
    try:
        with open(nazwa_pliku, "r", encoding="utf-8") as plik:
            return json.load(plik)
    except FileNotFoundError:
        return []