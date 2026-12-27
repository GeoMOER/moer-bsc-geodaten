# Unit 11 – Punktdaten und GBIF

[Bearbeitbare Präsentation](unit11_praesenz.pptx) · [PDF](unit11_praesenz.pdf) · [Erläuterungen und Quellen](moderation.md)

Die 22 Folien führen vom Beispiel der Station Firmaneiplatz zur Punktkarte der Feuersalamandernachweise. Die Aufgaben A bis C umfassen Import, Auswahl und Export mit Interpretation. Auf jede Aufgabe folgt die Auflösung. Der Abschluss trennt die Übungsaufgabe von Portfolio-Test 3.

## Erzeugung

Im Repository `/usr/bin/python3 docs/slides/unit11/build_slides.py` ausführen. Erforderlich sind LibreOffice Impress mit Python-UNO, SQLite mit `deserialize`, Noto Sans, die Marburger Vorlagen und die Zeichenfunktionen aus Unit 10. Das Skript lädt das gespeicherte PPTX für den PDF-Export erneut und aktualisiert die Kopie in `docs/assets/pdfs/`.

Die Punktkarte entsteht maßstabsgleich aus dem Layer `gbif_checked` im Ersatz-GeoPackage des [Übungspakets](../../assets/data/marburg/marburg_geodaten.zip). Die Daten stammen von NABU|naturgucker über GBIF, [Datensatz-DOI 10.15468/uc1apo](https://doi.org/10.15468/uc1apo), abgerufen am 08.09.2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Die Darstellung zeigt die Kursauswahl in EPSG:25832.
