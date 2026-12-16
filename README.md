# Menedżer Wydatków (CLI)

Prosta aplikacja napisana w pythonie służąca do podliczania i zapisywania wydatków.

## Funkcjonalności
* Dodawanie nowych wydatków (nazwa, kwota, kategoria)
* Wyświetlanie listy wszystkich zapisanych wydatków
* Obliczanie łącznej sumy wydatków
* Filtrowanie i sumowanie wydatków według kategorii

## Struktura projektu
* "operacje.py" - funkcje odpowiedzialne za dodawanie i wyświetlanie danych
* "raporty.py" - logika obliczeń i podsumowań
* "baza.py" - odpowiada za zapisywanie wydatków 
* "gui.py" - tworzy interfejs graficzny i zarządza działaniem programu

## Jak uruchomić?
1. Upewnij się, że masz zainstalowanego Pythona w wersji 3 lub nowszej.
2. Pobierz pliki projektu do jakiegoś folderu.
3. Otwórz terminal w tym folderze i wpisz:
```bash
py gui.py
```
