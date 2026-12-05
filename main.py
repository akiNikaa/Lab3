# Wybór struktur danych:
# Słownik (dict) mapuje nazwę kursu (klucz) na zbiór (set) identyfikatorów studentów,
# co pozwala na szybki dostęp do studentów konkretnego kursu po jego nazwie.
# Zbiór (set) przechowuje unikalne ID studentów i umożliwia natychmiastowe wyznaczanie
# części wspólnej (&) oraz różnicy symetrycznej (^) między dwoma kursami.
# Lista (list) byłaby mniej odpowiednia, ponieważ dopuszcza duplikaty ID (wymagałaby
# ręcznego pilnowania unikalności przy dodawaniu/usuwaniu), a operacje części wspólnej
# i różnicy symetrycznej byłyby wolniejsze i wymagałyby dodatkowych pętli lub konwersji.

kursy: dict[str, set[int]] = {
    "Python": {101, 102, 103},
    "Bazy danych": {102, 104},
    "Sieci": {101, 104, 105},
}


def wczytaj_id_studenta() -> int | None:
    raw = input("Podaj ID studenta: ").strip()
    try:
        id_studenta = int(raw)
    except ValueError:
        print("Niepoprawny format ID studenta. Wpisz liczbę całkowitą.")
        return None
    if id_studenta <= 0:
        print("Niepoprawny format ID studenta. ID musi być liczbą dodatnią.")
        return None
    return id_studenta


def wczytaj_istniejacy_kurs(komunikat: str = "Podaj nazwę kursu: ") -> str | None:
    nazwa = input(komunikat).strip()
    if nazwa not in kursy:
        print(f"Kurs '{nazwa}' nie istnieje.")
        return None
    return nazwa


def wyswietl_kursy_i_liczbe() -> None:
    for nazwa, studenci in kursy.items():
        print(f"{nazwa}: {len(studenci)}")


def dodaj_studenta_do_kursu() -> None:
    kurs = wczytaj_istniejacy_kurs("Podaj nazwę kursu: ")
    if kurs is None:
        return
    id_studenta = wczytaj_id_studenta()
    if id_studenta is None:
        return
    kursy[kurs].add(id_studenta)
    print(f"Dodano studenta {id_studenta} do kursu '{kurs}'.")


def usun_studenta_z_kursu() -> None:
    kurs = wczytaj_istniejacy_kurs("Podaj nazwę kursu: ")
    if kurs is None:
        return
    id_studenta = wczytaj_id_studenta()
    if id_studenta is None:
        return
    if id_studenta not in kursy[kurs]:
        print(f"Student {id_studenta} nie jest zapisany na kurs '{kurs}'.")
        return
    kursy[kurs].remove(id_studenta)
    print(f"Usunięto studenta {id_studenta} z kursu '{kurs}'.")


def wyswietl_kursy_studenta() -> None:
    id_studenta = wczytaj_id_studenta()
    if id_studenta is None:
        return
    zapisane = [nazwa for nazwa, studenci in kursy.items() if id_studenta in studenci]
    if zapisane:
        print(f"Kursy studenta {id_studenta}: {', '.join(zapisane)}")
    else:
        print(f"Student {id_studenta} nie jest zapisany na żaden kurs.")


def wyswietl_wspolnych_studentow() -> None:
    kurs1 = wczytaj_istniejacy_kurs("Podaj nazwę pierwszego kursu: ")
    if kurs1 is None:
        return
    kurs2 = wczytaj_istniejacy_kurs("Podaj nazwę drugiego kursu: ")
    if kurs2 is None:
        return
    wspolni = kursy[kurs1] & kursy[kurs2]
    print(f"Studenci zapisani na oba kursy ({kurs1}, {kurs2}): {sorted(wspolni)}")


def wyswietl_rozne_kursy_studentow() -> None:
    kurs1 = wczytaj_istniejacy_kurs("Podaj nazwę pierwszego kursu: ")
    if kurs1 is None:
        return
    kurs2 = wczytaj_istniejacy_kurs("Podaj nazwę drugiego kursu: ")
    if kurs2 is None:
        return
    roznica_sym = kursy[kurs1] ^ kursy[kurs2]
    print(f"Studenci zapisani na dokładnie jeden z kursów ({kurs1}, {kurs2}): {sorted(roznica_sym)}")


def main() -> None:
    while True:
        print("\nMenu:")
        print("1. Wyświetl kursy i liczbę zapisanych studentów.")
        print("2. Dodaj studenta do kursu.")
        print("3. Usuń studenta z kursu.")
        print("4. Wyświetl kursy wybranego studenta.")
        print("5. Wyświetl studentów zapisanych na oba wskazane kursy.")
        print("6. Wyświetl studentów zapisanych na dokładnie jeden z dwóch wskazanych kursów.")
        print("7. Zakończ program.")

        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            wyswietl_kursy_i_liczbe()
        elif wybor == "2":
            dodaj_studenta_do_kursu()
        elif wybor == "3":
            usun_studenta_z_kursu()
        elif wybor == "4":
            wyswietl_kursy_studenta()
        elif wybor == "5":
            wyswietl_wspolnych_studentow()
        elif wybor == "6":
            wyswietl_rozne_kursy_studentow()
        elif wybor == "7":
            break
        else:
            print("Niepoprawny wybór opcji.")


if __name__ == "__main__":
    main()