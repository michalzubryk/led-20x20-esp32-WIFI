# Grafiki świąteczne

Źródło: [OpenMoji](https://openmoji.org/), autorzy: [OpenMoji contributors](https://github.com/hfg-gmuend/openmoji). Grafiki udostępniono na [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Pełny tekst w `LICENSE.txt`; adresy plików źródłowych i sumy SHA-256 w `sources.json`.

Modyfikacje w tym projekcie: przycięcie przezroczystego marginesu, skalowanie do pola 18×18 i osadzenie w 20×20 na czarnym tle, biała śnieżynka oraz dodatkowe klatki migania i ruchu. Zmodyfikowane grafiki, animacje i ich wizualizacje na zrzutach ekranu zachowują CC BY-SA 4.0.

`originals/` zawiera obrazy źródłowe; `shapes.json` — 10 motywów i pokaz; `animated-shapes.json` — cztery animacje pojedynczych motywów. Import i wdrożenie opisano w [instrukcji](../../docs/WDROZENIE.md). `prepare.py` wymaga Pillow i internetu, `animate.py` korzysta z przygotowanych grafik. Importer używa biblioteki standardowej Pythona, pyta o dane logowania i pomija już istniejące nazwy.

## Kolory prezentu

Prezent ma paletę dostosowaną do LED: nasycona czerwień wstążki bez domieszki zielonego i niebieskiego oraz cieplejszy żółty pudełka (zielony ograniczony do 65% czerwonego, niebieski wyzerowany). Zachowano cieniowanie i czarne tło. Korekta dotyczy tylko tej grafiki oraz jej klatki w pokazie świątecznym; nie zmienia globalnej jasności ani kolejności RGB urządzenia. Funkcja `gift_led_colors` w `prepare.py` odtwarza tę korektę.

## Korekta pozostałych palet LED

`../asset_palette.py` zawiera selektywną korektę kolorów w generatorach pakietów. Czerwone elementy stroju Mikołaja otrzymują nasyconą czerwień; żółcie dzwonka, gwiazdki, ozdoby na szczycie choinki, płomieni i wybranych fragmentów dyni są ocieplone. Poprawione są również odpowiednie klatki animacji i pokazu. Zachowano tło, cieniowanie, liczbę i czas klatek, biel, odcienie skóry oraz celowe zielenie, niebieskości i fiolety. To dobór palet ilustracji na podstawie obserwacji lampek, nie uniwersalna kalibracja wszystkich LED. Wygląd na monitorze może być bardziej pomarańczowy niż na fizycznych diodach.

Ponowne wygenerowanie pakietów wymaga zachowania pliku `asset_palette.py` w katalogu nadrzędnym. Importery pomijają istniejące nazwy — aktualizacja istniejącej biblioteki wymaga zmiany klatek danego kształtu przez API; nie trzeba zmieniać firmware ani globalnej kolejności RGB.

Gałązki choinki statycznej i animowanej używają czystej zieleni RGB `(0, G, 0)`,
aby uniknąć turkusowego odcienia na lampkach. Jasność i cieniowanie pozostają,
a gwiazda oraz siedem migających lampek zachowują oddzielne kolory.
