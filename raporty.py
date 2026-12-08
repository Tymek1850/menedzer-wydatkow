def policz_sume(lista_wydatkow):
    suma = 0.0
    for wydatek in lista_wydatkow:
        suma += wydatek["kwota"]
    return suma

def podsumowanie_kategorii(lista_wydatkow, szukana_kategoria):
    suma = 0.0
    for wydatek in lista_wydatkow:
        if wydatek["kategoria"].lower() == szukana_kategoria.lower():
            suma += wydatek["kwota"]
    return suma