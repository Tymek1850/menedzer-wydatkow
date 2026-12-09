# Menedżer Wydatków (CLI)

Prosta aplikacja konsolowa napisana w Pythonie służąca do śledzenia codziennych wydatków i podsumowywania budżetu.

## Funkcjonalności
* Dodawanie nowych wydatków (nazwa, kwota, kategoria)
* Wyświetlanie listy wszystkich zapisanych wydatków
* Obliczanie łącznej sumy wydatków
* Filtrowanie i sumowanie wydatków według kategorii

## Struktura projektu
* "main.py" - główny plik zarządzający menu i działaniem programu
* "operacje.py" - funkcje odpowiedzialne za dodawanie i wyświetlanie danych
* "raporty.py" - logika obliczeń i podsumowań
* "baza.py" – zapisywanie i odczytywanie danych w pliku "wydatki.json"

## Jak uruchomić?
1. Upewnij się, że masz zainstalowanego Pythona w wersji 3 lub nowszej.
2. Pobierz pliki projektu do jakiegoś folderu.
3. Otwórz terminal w tym folderze i wpisz:
```bash
py main.py
```
