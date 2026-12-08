import operacje
import raporty
import baza
def main():
    wydatki = baza.wczytaj_wydatki()

    while True:
        print("=== MENEDŻER WYDATKÓW ===")
        print("1. Dodaj wydatek")
        print("2. Pokaż wszystkie wydatki")
        print("3. Suma wszystkich wydatków")
        print("4. Podsumowanie dla kategorii")
        print("5. Wyjdź")

        wybor = input("Wybierz opcję (1-5): ")
        print()

        if wybor == "1":
            operacje.dodaj_wydatek(wydatki)
            baza.zapisz_wydatki(wydatki)
        elif wybor == "2":
            operacje.pokaz_wydatki(wydatki)
        elif wybor == "3":
            suma = raporty.policz_sume(wydatki)
            print(f"Suma wszystkich wydatków: {suma:.2f} zł\n")
        elif wybor == "4":
            kat = input("Podaj nazwę kategorii: ")
            suma_kat = raporty.podsumowanie_kategorii(wydatki, kat)
            print(f"Wydano w kategorii '{kat}': {suma_kat:.2f} zł\n")
        elif wybor == "5":
            print("Do zobaczenia!")
            break
        else:
            print("Nieprawidłowy wybór, spróbuj ponownie.\n")


if __name__ == "__main__":
    main()