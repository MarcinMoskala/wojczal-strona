# Strona Krzysztofa Wojczala: cztery propozycje strony głównej

Podgląd: https://marcinmoskala.com/wojczal-strona/

- `zrodla/<styl>.html` – treść i wygląd każdej strony
- `zrodla/grafiki/` – grafiki źródłowe
- `wspolne/` – style i skrypt wspólne dla wszystkich stron
- `zrodla/buduj.py` – składa strony i zmniejsza grafiki: `python3 zrodla/buduj.py` (potrzebny ImageMagick)
- `img/podglad-*.jpg` – zrzuty 1440×900 na stronie wyboru; po zmianie wyglądu trzeba je zrobić od nowa

Plików `index.html` nie zmieniaj ręcznie: budowanie je nadpisze.

Przed uruchomieniem wybranej wersji: podłączyć newsletter (teraz formularz tylko pokazuje komunikat), usunąć `noindex` i pasek wyboru stylu.
