def wczytaj_nazwe():
    while True:
        nazwa = input("podaj nazwę produktu: ").strip()
        if nazwa == "":
            print("Produkt musi mieć nazwę! Nazwa nie może być pusta!")
            continue
        return nazwa

def wczytaj_kwote():
    while True:
        tekst = input("podaj cenę produktu: ").strip().replace(",", ".")
        try:
            kwota = float(tekst)
        except ValueError:
            print("To nie jest poprawna forma zapisania liczby. Spróbuj ponownie (np. 19.99 albo 19,99).")
            continue
        if kwota <= 0:
            print("Kwota musi być większa od 0")
            continue
        return kwota

def wczytaj_kategorie():
    while True:
        kategoria = input("podaj nazwę kategorii: ").strip()
        if kategoria == "":
            print("Produkt musi mieć kategorię! Kategoria nie może być pusta!")
            continue
        return kategoria

def dodaj_wydatek(lista_wydatkow):
    nazwa = wczytaj_nazwe()
    kwota = wczytaj_kwote()
    kategoria = wczytaj_kategorie()
    nowy_wydatek = {
        "nazwa": nazwa,
        "kwota": kwota,
        "kategoria": kategoria
    }
    lista_wydatkow.append(nowy_wydatek)
    print("Nowy wydatek został dodany!\n")
def pokaz_wydatki(lista_wydatkow):
    if not lista_wydatkow:
        print("Brak zapisanych wydatków.\n")
        return
    print("--- Lista Twoich wydatków ---")
    for wydatek in lista_wydatkow:
        print(f"{wydatek['nazwa']} | {wydatek['kwota']:.2f} zł | Kategoria: {wydatek['kategoria']}")
    print()
def przygotuj_wydatek(nazwa, kwota_tekst, kategoria):
    nazwa_czyszczona = nazwa.strip()
    kategoria_czyszczona = kategoria.strip()
    kwota_czyszczona = kwota_tekst.strip().replace(",", ".")

    if not nazwa_czyszczona:
        raise ValueError("Produkt musi mieć nazwę! Nazwa nie może być pusta!")

    try:
        kwota = float(kwota_czyszczona)
    except ValueError:
        raise ValueError("Niepoprawna kwota (np. wpisz 19.99 albo 19,99).")

    if kwota <= 0:
        raise ValueError("Kwota musi być większa od 0!")

    if not kategoria_czyszczona:
        raise ValueError("Produkt musi mieć kategorię! Kategoria nie może być pusta!")

    return {
        "nazwa": nazwa_czyszczona,
        "kwota": kwota,
        "kategoria": kategoria_czyszczona,
    }