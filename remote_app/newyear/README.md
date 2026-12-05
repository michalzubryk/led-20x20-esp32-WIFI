# Nowy Rok 2027 — odliczanie i fajerwerki

Pakiet zawiera cztery motywy:

| Motyw | Przebieg |
|---|---|
| 10 → 0 · 2027 · fajerwerki | 11 cyfr po 1 s, napis 2027 przez 2 s, 20 klatek fajerwerków po 200 ms; pętla 17 s |
| 2027 — fajerwerki | Napis 2027 z animowanymi wybuchami, pętla 4 s |
| Fajerwerki | Kolorowe rakiety i rozbłyski bez napisu, pętla 4 s |
| 2027 | Stały napis |

**Play uruchamia odliczanie od 10.** Nie jest to zegar odliczający czas kalendarzowy do północy. Zatrzymanie animacji pokazuje pierwszą klatkę. Po zakończeniu pełnej sekwencji odliczanie zaczyna się ponownie. Harmonogram i ustawiona jasność nadal obowiązują.

## Uruchomienie

Najpierw zaktualizuj aplikację Docker — potrzebna jest obsługa `durationsMs`. Firmware ESP32 pozostaje bez zmian. Następnie z katalogu projektu:

```bash
python3 remote_app/newyear/import_shapes.py --url https://led.example.com:18443
```

Importer pyta o login i hasło, pomija istniejące nazwy i nie zmienia aktywnej sceny. W panelu wybierz **Moje kształty → Nowy Rok → Play**. Edytor pozwala zmieniać czas każdej klatki osobno w zakresie 50–2000 ms; dla cyfr ustawiono 1000 ms, roku 2000 ms, a dla ruchu 200 ms.

![Wszystkie klatki pełnego odliczania](frames.png)

[Zrzut panelu mobilnego](../../docs/screenshots/newyear.png).

## Źródła i kolory

Grafiki są generowane przez `prepare.py` z własnych wzorów cyfr 3×5 oraz prostych torów rakiet i promieni eksplozji. Brak zewnętrznych grafik. Kod i powstałe motywy: MIT, jak kod projektu. Do odtworzenia JSON i planszy podglądu potrzebny jest Pillow.

Czerwone cyfry mają RGB 255/0/0, złote 255/166/0. Czarne tło pozostaje wygaszone; kolory fajerwerków i jasność iskier są celowe. Są to palety dekoracyjne, nie automatyczna kalibracja konkretnego modelu diod.

## Weryfikacja

Sprawdzono wszystkie 72 klatki wcześniej wdrożonych animacji i pokazu świątecznego, w tym 8 klatek choinki. W wersji noworocznej przeszły 34 testy backendu, obejmujące granice czasów cyfr, przejście do 2027, fajerwerki, pętlę oraz zatrzymanie na pierwszej klatce. Test mobilnej przeglądarki sprawdził filtr Nowy Rok, zmianę cyfr, zachowanie czasów podczas edycji, usuwania/cofania i zapisu oraz brak przewijania strony w poziomie.
