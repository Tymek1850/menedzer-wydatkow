def dodaj_wydatek(lista_wydatkow):
    nazwa = input("Podaj nazwę produktu: ")
    kwota = float(input("Podaj cenę produktu: "))
    kategoria = input("Podaj kategorię: ")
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