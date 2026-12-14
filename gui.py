import customtkinter as ctk
from baza import zapisz_wydatki, wczytaj_wydatki
from operacje import przygotuj_wydatek
from raporty import policz_sume, podsumowanie_kategorii
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def odswiez_widok(filtr_kategorii=None):
    wydatki = wczytaj_wydatki()
    if filtr_kategorii:
        wydatki = [
            w for w in wydatki if w["kategoria"].lower() == filtr_kategorii.lower()
        ]

    pole_lista.configure(state="normal")
    pole_lista.delete("1.0", "end")

    if not wydatki:
        pole_lista.insert("end", "Brak wydatków do wyświetlenia.\n")
    else:
        for idx, item in enumerate(wydatki, start=1):
            pole_lista.insert(
                "end",
                f"{idx}. {item['nazwa']} | {item['kwota']:.2f} zł | Kategoria: {item['kategoria']}\n",
            )

    pole_lista.configure(state="disabled")
    suma = policz_sume(wydatki)
    etykieta_suma.configure(text=f"Suma widocznych wydatków: {suma:.2f} zł")

def dodaj_klikniete(event=None):
    nazwa = pole_nazwa.get()
    kwota_tekst = pole_kwota.get()
    kategoria = pole_kategoria.get()

    try:
        nowy_wydatek = przygotuj_wydatek(nazwa, kwota_tekst, kategoria)
    except ValueError as err:
        etykieta_status.configure(text=str(err), text_color="salmon")
        return

    wydatki = wczytaj_wydatki()
    wydatki.append(nowy_wydatek)
    zapisz_wydatki(wydatki)

    etykieta_status.configure(text="Zapisano wydatek!", text_color="lightgreen")
    pole_nazwa.delete(0, "end")
    pole_kwota.delete(0, "end")
    pole_kategoria.delete(0, "end")
    odswiez_widok()

def usun_klikniete():
    tekst_nr = pole_usun_nr.get().strip()
    wydatki = wczytaj_wydatki()

    try:
        nr = int(tekst_nr)
    except ValueError:
        etykieta_status.configure(text="Podaj poprawny numer pozycji na liście.", text_color="salmon")
        return

    if nr < 1 or nr > len(wydatki):
        etykieta_status.configure(text="Nie ma wydatku o takim numerze.", text_color="salmon")
        return

    wydatki.pop(nr - 1)
    zapisz_wydatki(wydatki)
    pole_usun_nr.delete(0, "end")
    etykieta_status.configure(text=f"Usunięto pozycję nr {nr}.", text_color="lightgreen")
    odswiez_widok()

def filtruj_klikniete():
    kategoria = pole_filtr.get().strip()
    odswiez_widok(kategoria if kategoria else None)


def pokaz_wszystkie_klikniete():
    pole_filtr.delete(0, "end")
    odswiez_widok()

def zmien_motyw():
    if przelacznik_motywu.get() == 1:
        ctk.set_appearance_mode("light")
    else:
        ctk.set_appearance_mode("dark")

def reset_fabryczny_klikniete():
  potwierdz = messagebox.askyesno(
      title="Reset do ustawień fabrycznych",
      message=(
          "Czy na pewno usunąć wszystkie wydatki i przywrócić ustawienia"
          " fabryczne?"
      ),
  )
  if not potwierdz:
    return

  zapisz_wydatki([])

  pole_nazwa.delete(0, "end")
  pole_kwota.delete(0, "end")
  pole_kategoria.delete(0, "end")
  pole_szukaj_kat.delete(0, "end")
  pole_filtr.delete(0, "end")
  pole_usun_nr.delete(0, "end")

  etykieta_kat.configure(text="")
  etykieta_status.configure(
      text="Przywrócono ustawienia fabryczne.", text_color="lightgreen"
  )

  ctk.set_appearance_mode("dark")
  przelacznik_motywu.deselect()

  odswiez_widok()

def podsumuj_kategorie_klikniete():
    szukana = pole_szukaj_kat.get().strip()
    if not szukana:
        etykieta_kat.configure(text="Wpisz nazwę kategorii, aby sprawdzić sumę.", text_color="salmon")
        return

    wydatki = wczytaj_wydatki()
    suma_kat = podsumowanie_kategorii(wydatki, szukana)
    etykieta_kat.configure(
        text=f"Wydano w kategorii '{szukana}': {suma_kat:.2f} zł",
        text_color="lightblue",
    )

app = ctk.CTk()
app.title("Menedżer wydatków v2.2.0")
app.geometry("700x820")

przelacznik_motywu = ctk.CTkSwitch(app, text="Jasny motyw", command=zmien_motyw)
przelacznik_motywu.pack(pady=(12, 2))

etykieta_tytul = ctk.CTkLabel(app, text="Nowy wydatek", font=("Arial", 18, "bold"))
etykieta_tytul.pack(pady=(8, 4))

pole_nazwa = ctk.CTkEntry(app, placeholder_text="Nazwa produktu", width=340)
pole_nazwa.pack(pady=4)

pole_kwota = ctk.CTkEntry(app, placeholder_text="Kwota (np. 19.99 lub 19,99)", width=340)
pole_kwota.pack(pady=4)

pole_kategoria = ctk.CTkEntry(app, placeholder_text="Kategoria", width=340)
pole_kategoria.pack(pady=4)

pole_nazwa.bind("<Return>", dodaj_klikniete)
pole_kwota.bind("<Return>", dodaj_klikniete)
pole_kategoria.bind("<Return>", dodaj_klikniete)

przycisk_dodaj = ctk.CTkButton(app, text="Dodaj wydatek", command=dodaj_klikniete)
przycisk_dodaj.pack(pady=6)

etykieta_status = ctk.CTkLabel(app, text="", font=("Arial", 13))
etykieta_status.pack(pady=2)

etykieta_kat_naglowek = ctk.CTkLabel(app, text="Podsumowanie dla kategorii", font=("Arial", 15, "bold"))
etykieta_kat_naglowek.pack(pady=(8, 4))

pole_szukaj_kat = ctk.CTkEntry(app, placeholder_text="Wpisz kategorię do podsumowania", width=340)
pole_szukaj_kat.pack(pady=4)

przycisk_kat = ctk.CTkButton(app, text="Podsumuj kategorię", command=podsumuj_kategorie_klikniete)
przycisk_kat.pack(pady=4)

etykieta_kat = ctk.CTkLabel(app, text="", font=("Arial", 13))
etykieta_kat.pack(pady=2)

pole_filtr = ctk.CTkEntry(app, placeholder_text="Filtruj listę po kategorii", width=260)
pole_filtr.pack(pady=(8, 4))

przycisk_filtr = ctk.CTkButton(app, text="Filtruj", command=filtruj_klikniete)
przycisk_filtr.pack(pady=2)

przycisk_wszystkie = ctk.CTkButton(
    app,
    text="Pokaż wszystkie",
    fg_color="gray30",
    hover_color="gray20",
    command=pokaz_wszystkie_klikniete,
)
przycisk_wszystkie.pack(pady=(2, 6))

etykieta_suma = ctk.CTkLabel(app, text="Suma widocznych wydatków: 0.00 zł", font=("Arial", 15, "bold"))
etykieta_suma.pack(pady=(6, 4))

pole_lista = ctk.CTkTextbox(app, width=620, height=170, state="disabled")
pole_lista.pack(pady=4)

pole_usun_nr = ctk.CTkEntry(app, placeholder_text="Nr pozycji do usunięcia", width=220)
pole_usun_nr.pack(pady=(6, 4))

przycisk_usun = ctk.CTkButton(app, text="Usuń pozycję", command=usun_klikniete)
przycisk_usun.pack(pady=4)

przycisk_reset = ctk.CTkButton(
    app,
    text="Reset fabryczny",
    fg_color="firebrick",
    hover_color="darkred",
    command=reset_fabryczny_klikniete,
)
przycisk_reset.pack(pady=(6, 2))

przycisk_wyjdz = ctk.CTkButton(
    app, text="Wyjdź", fg_color="gray30", hover_color="gray20", command=app.destroy
)
przycisk_wyjdz.pack(pady=(8, 14))

przycisk_wyjdz = ctk.CTkButton(
    app, text="Wyjdź", fg_color="gray30", hover_color="gray20", command=app.destroy
)
przycisk_wyjdz.pack(pady=(8, 14))

odswiez_widok()
app.mainloop()