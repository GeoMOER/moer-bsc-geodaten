# Marburger Lehrdaten aufbereiten

Das Lehrpaket vom 15.12.2026 verwendet den Datenstand vom 08.09.2026 und den Stationspunkt aus Unit 09. Quelldaten und Auswahlregeln stehen in `sources.json`. Eingangsprüfsummen, Dienstbeschreibungen, Kachelliste und Prüfwerte bleiben unter `snapshot/` für die technische Prüfung erhalten. Die großen amtlichen Rohdaten werden nicht ins Repository aufgenommen.

## Voraussetzungen

System-Python mit QGIS, GDAL und NumPy; Kursversion QGIS 3.44.15 „Solothurn“. Der Aufbau erfolgt ohne GUI. `fetch_sources.py` verwendet `curl` und lädt etwa 365 MB öffentliche Daten. Die abgefragten Livequellen können sich ändern; deshalb ist ein erneuter Abruf nicht automatisch identisch zum vorhandenen Snapshot.

```bash
/usr/bin/python3 scripts/marburg/fetch_sources.py /tmp/marburg-sources-new
QT_QPA_PLATFORM=offscreen /usr/bin/python3 scripts/marburg/build_package.py \
  --sources /tmp/marburg-sources-new \
  --output /tmp/marburg-package-new
```

Quell- und Ausgabeordner müssen neu oder leer sein. Temporäre GDS-Downloadadressen werden aus der öffentlichen Dateiliste neu aufgelöst. Nach Änderungen der amtlichen Metadatenliste muss deren URL in `sources.json` aktualisiert werden. Der Builder bricht bei geänderten GBIF-Ausgangszahlen bewusst ab: Daten, Kontrollwerte, Dokumentation und Kursseiten müssen dann gemeinsam überprüft werden.

Der Builder erzeugt Basislayer, CSV/CSVT, Ersatzlayer, ein gemitteltes 10-m-DGM, ein QGIS-Startprojekt, eine QPT-Vorlage sowie Kartenbeispiele als PDF/PNG. Das ist die Arbeitsablage für die Materialerstellung. Nur die von `package.py` ausgewählten Dateien gelangen ins ZIP. Exporte verwenden relative Datenpfade. Quelldatensatz-DOI und Download-DOI dürfen nicht verwechselt werden; der API-Snapshot hat keinen eigenen GBIF-Download-DOI.

Nach Änderungen an Auswahl oder Rasteraufbereitung die QGIS-Werkzeuge aus den Kursanleitungen gegen die Ersatzdaten prüfen. Den Ablauf zusätzlich auf einem Kursrechner erproben.

## Übungspaket für Studierende

Das Skript `package.py` liest den vorbereiteten Datenordner. Der Eingabeordner kann auch aus dem entpackten bisherigen ZIP stammen. Das Skript arbeitet an einer Kopie. Es übernimmt nur die Kursdaten und die im Unterricht verwendeten Ausweichwege. Es legt die leeren Ausgabeordner an und schreibt die Textvorlagen aus `templates/` für Notepad als UTF-8 mit BOM und Windows-Zeilenenden.

Die Stationskoordinaten entsprechen der Karte in Unit 09 (Marburger Sensorprojekt, Station 24, WGS 84). Das Skript transformiert sie nach EPSG:25832 und speichert den Punkt als `firmaneiplatz` im Basis-GeoPackage. QGIS liest die Darstellungen für den beschrifteten Punkt und die blauen Gewässerlinien aus dem GeoPackage. Der davon unabhängige Layer `orientierung` bleibt für die Marburg-Beschriftung des Startprojekts in Unit 14 erhalten.

```bash
export QT_QPA_PLATFORM=offscreen
/usr/bin/python3 scripts/marburg/package.py /tmp/marburg-package-new /tmp/marburg_geodaten.zip
unzip /tmp/marburg_geodaten.zip -d /tmp/anderer-ort
/usr/bin/python3 scripts/marburg/check_package.py /tmp/anderer-ort/marburg_geodaten
```

Der Test prüft die Kursversion, die Textprotokolle, den Stationspunkt und die Wiederöffnung des Projekts an einem anderen Ort. Er vergleicht CSV-Feldtypen, IDs, Koordinatentransformation, räumliche Auswahlen und Höhenwerte mit den gespeicherten Ergebnissen. Für Unit 14 prüft er das Startprojekt, eine Arbeitskopie und PDF- und PNG-Export mit 150 dpi. Automatische Laufzeiten sind keine Bearbeitungszeiten im Kurs.

Das geprüfte ZIP gehört nach `docs/assets/data/marburg/marburg_geodaten.zip`. Die Anleitung liegt in `docs/material/marburg.md`. Bei einem neuen Datenstand auch Beispielkarte (PDF/PNG) und die beiden Klassifizierungsbilder in `docs/assets/data/marburg/` mit den Exporten abgleichen. Nur die beiden Bilder zum Offline-Vergleich bleiben zusätzlich im ZIP.
