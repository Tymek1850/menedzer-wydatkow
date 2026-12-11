import customtkinter as ctk
from baza import zapisz_wydatki, wczytaj_wydatki
from operacje import przygotuj_wydatek
from raporty import policz_sume, podsumowanie_kategorii

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def odswiez_widok():
  wydatki = wczytaj_wydatki()
  pole_lista.configure(state="normal")
  pole_lista.delete("1.0", "end")

  if not wydatki:
    pole_lista.insert("end", "Brak zapisanych wydatków.\n")
  else:
    for item in wydatki:
      pole_lista.insert(
          "end",
          (
              f"- {item['nazwa']} | {item['kwota']:.2f} zł | Kategoria:"
              f" {item['kategoria']}\n"
          ),
      )

  pole_lista.configure(state="disabled")
  suma = policz_sume(wydatki)
  etykieta_suma.configure(text=f"Suma wszystkich wydatków: {suma:.2f} zł")


def dodaj_klikniete():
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


def podsumuj_kategorie_klikniete():
  szukana = pole_szukaj_kat.get().strip()
  if not szukana:
    etykieta_kat.configure(
        text="Wpisz nazwę kategorii, aby sprawdzić sumę.", text_color="salmon"
    )
    return

  wydatki = wczytaj_wydatki()
  suma_kat = podsumowanie_kategorii(wydatki, szukana)
  etykieta_kat.configure(
      text=f"Wydano w kategorii '{szukana}': {suma_kat:.2f} zł",
      text_color="lightblue",
  )


app = ctk.CTk()
app.title("Menedżer wydatków v2.0.0")
app.geometry("680x640")

# --- Sekcja 1: Dodawanie wydatku ---
etykieta_tytul = ctk.CTkLabel(
    app, text="Nowy wydatek", font=("Arial", 18, "bold")
)
etykieta_tytul.pack(pady=(16, 6))

pole_nazwa = ctk.CTkEntry(app, placeholder_text="Nazwa produktu", width=340)
pole_nazwa.pack(pady=4)

pole_kwota = ctk.CTkEntry(
    app, placeholder_text="Kwota (np. 19.99 lub 19,99)", width=340
)
pole_kwota.pack(pady=4)

pole_kategoria = ctk.CTkEntry(app, placeholder_text="Kategoria", width=340)
pole_kategoria.pack(pady=4)

przycisk_dodaj = ctk.CTkButton(app, text="Dodaj wydatek", command=dodaj_klikniete)
przycisk_dodaj.pack(pady=8)

etykieta_status = ctk.CTkLabel(app, text="", font=("Arial", 13))
etykieta_status.pack(pady=2)

# --- Sekcja 2: Podsumowanie kategorii ---
etykieta_kat_naglowek = ctk.CTkLabel(
    app, text="Podsumowanie dla kategorii", font=("Arial", 15, "bold")
)
etykieta_kat_naglowek.pack(pady=(10, 4))

pole_szukaj_kat = ctk.CTkEntry(
    app, placeholder_text="Wpisz kategorię do podsumowania", width=340
)
pole_szukaj_kat.pack(pady=4)

przycisk_kat = ctk.CTkButton(
    app, text="Podsumuj kategorię", command=podsumuj_kategorie_klikniete
)
przycisk_kat.pack(pady=6)

etykieta_kat = ctk.CTkLabel(app, text="", font=("Arial", 13))
etykieta_kat.pack(pady=2)

# --- Sekcja 3: Suma i lista wszystkich wydatków ---
etykieta_suma = ctk.CTkLabel(
    app, text="Suma wszystkich wydatków: 0.00 zł", font=("Arial", 15, "bold")
)
etykieta_suma.pack(pady=(10, 4))

pole_lista = ctk.CTkTextbox(app, width=600, height=190, state="disabled")
pole_lista.pack(pady=4)

przycisk_wyjdz = ctk.CTkButton(
    app, text="Wyjdź", fg_color="gray30", hover_color="gray20", command=app.destroy
)
przycisk_wyjdz.pack(pady=(8, 14))

odswiez_widok()
app.mainloop()