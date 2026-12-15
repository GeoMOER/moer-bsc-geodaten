---
title: "QGIS-Kurzchecklisten: Units 10–14"
layout: single
permalink: /material/qgis-kernpfade.html
toc: true
---

Diese Seite bündelt die **verbindlichen Praxiswege** der gemeinsamen Sitzungen. Die ausführlichen Unit-Seiten bleiben das Nachschlagewerk. Arbeiten Sie zuerst die jeweilige Kurzcheckliste ab; zusätzliche Varianten sind freiwillige Vertiefung.

Verwenden Sie ab Unit 10 denselben entpackten Ordner aus dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}). Stellen Sie in QGIS 3.44.15 als Projekt- und Ausgabe-CRS `EPSG:25832` ein. Speichern Sie eigene Geodaten in `data_output`. Öffnen Sie die Textdatei der jeweiligen Unit im Editor und speichern Sie Ihre Antworten mit **Strg+S**.

<a id="unit10"></a>
## Unit 10: Lokales Projekt sichern

**1. Die Karte aufbauen**

- [ ] QGIS 3.44.15 „Solothurn“ starten. Ein neues Projekt mit `EPSG:25832` im Paketordner neben der `README.txt` als `unit10_einstieg.qgz` speichern.
- [ ] Im QGIS-Browser `data_raw/marburg_basis.gpkg` aufklappen. Auf `gewaesser` und dann auf `firmaneiplatz` doppelklicken.
- [ ] In `data_raw` auf `dgm_marburg_10m.tif` doppelklicken. Von oben nach unten Punkt, Linien und Raster anordnen. Alle drei Häkchen setzen.
- [ ] Rechtsklick auf das Raster → **Auf Layer zoomen**. Gewässer ausblenden. Bleiben Firmaneiplatz und Gelände sichtbar? Linien wieder einblenden.

**2. Die Karte prüfen und sichern**

- [ ] Eine Gewässerlinie auswählen und die Kennung der markierten Tabellenzeile in `documentation/unit10.txt` bei **Meine quell_id** eintragen.
- [ ] Für Gewässer und Gelände die Quelle prüfen. Datenmodell, EPSG-Code und Ausdehnung sowie beim Raster die Zellgröße ergänzen. [Musterprotokoll]({{ '/unit10/unit10-02_qgigs.html' | relative_url }}#das-protokoll-vergleichen)
- [ ] Das Projekt mit `EPSG:25832` speichern. QGIS beenden, neu starten und `unit10_einstieg.qgz` öffnen.
- [ ] Alle drei Layer prüfen. Gewässer aus- und wieder einblenden. Das Ergebnis unter **Nach dem Neustart** eintragen.

**Fertig** · Die Karte zeigt die Station und die Linien über dem Gelände. [Ausführlicher Praxisweg]({{ '/unit10/unit10-02_qgigs.html' | relative_url }}#praktische-übung). Die eigene WMS-Einrichtung ist freiwillig. Das gespeicherte Kartenbild liegt in `ersatz/`.

<a id="unit11"></a>
## Unit 11: Tabelle in geprüfte Punkte überführen

Öffnen Sie `documentation/unit11.txt` im Editor.

- [ ] Nach der Winterpause QGIS öffnen und Browser, Layer-Bereich, Kartenansicht und Projekt-CRS kurz wiederfinden.
- [ ] Projekt als `unit11_punktdaten.qgz` speichern und die CSV-Struktur prüfen.
- [ ] `decimalLongitude` als x und `decimalLatitude` als y mit dem Import-CRS `EPSG:4326` verwenden.
- [ ] Lage und wichtige Attribute der 79 importierten Records prüfen.
- [ ] Mit `"coordinateUncertaintyInMeters" > 0 AND "coordinateUncertaintyInMeters" <= 100` auswählen.
- [ ] Die 56 ausgewählten Records in `EPSG:25832` in die Datei `data_output/unit11_results.gpkg` exportieren. Den Layer `gbif_checked` erneut laden.
- [ ] Quelle, DOI, Auswahlregel sowie ein- und ausgeschlossene Recordzahlen dokumentieren.

**Fertig:** `gbif_checked` enthält 56 Punkte im gemeinsamen Schema. Wenn Import oder Export nicht rechtzeitig gelingt, laden Sie den Layer `gbif_checked` aus `ersatz/unit11_results.gpkg`.

<a id="unit12"></a>
## Unit 12: Räumliche Auswahlen speichern

Öffnen Sie `documentation/unit12.txt` im Editor.

- [ ] `gbif_checked`, `gewaesser` und `schutzgebiete` laden und Geometrietyp sowie CRS prüfen; erwartet werden 56 Punkte, 412 Gewässer-Features und 22 Schutzgebiets-Features.
- [ ] Mit `"kategorie" = 'FFH'` zehn Schutzgebiete auswählen und als `schutzgebiete_auswahl` speichern.
- [ ] GBIF-Punkte mit **schneidet** gegen `schutzgebiete_auswahl` auswählen und vier Treffer als `gbif_in_schutzgebieten` speichern.
- [ ] Gewässer ebenso auswählen und 106 Treffer als `gewaesser_an_schutzgebieten` speichern.
- [ ] Alle drei Layer in `data_output/unit12_results.gpkg` erneut laden und prüfen.
- [ ] Auswahlregeln, Featurezahlen und eine Grenze der räumlichen Aussage dokumentieren.

**Fertig:** Das GeoPackage enthält die drei geprüften Ergebnislayer. Falls ein Schritt scheitert, stehen die gleichnamigen Layer in `ersatz/unit12_results.gpkg` bereit.

<a id="unit13"></a>
## Unit 13: Höhenwerte an Punkte übertragen

Öffnen Sie `documentation/unit13.txt` im Editor.

- [ ] DGM und `gbif_checked` laden; Zellgröße, Ausdehnung, CRS, Einheit und NoData prüfen.
- [ ] Einen gültigen Rasterwert und einen NoData-Fall abfragen.
- [ ] Rasterwerte an den Punkten abtasten und das Ergebnisfeld kontrolliert `hoehe_m` nennen.
- [ ] Das Ergebnis als Layer `gbif_mit_hoehe` in der Datei `data_output/unit13_results.gpkg` speichern.
- [ ] 56 Records prüfen: 35 mit gültiger Höhe und 21 mit `NULL`.
- [ ] Je einen gültigen und fehlenden Wert kontrollieren sowie Raster- und Koordinatenunsicherheit dokumentieren.

**Fertig:** `gbif_mit_hoehe` behält alle geprüften Punkte und unterscheidet gültige Höhen von `NULL`. Bei technischen Problemen laden Sie den Layer `gbif_mit_hoehe` aus `ersatz/unit13_results.gpkg`.

<a id="unit14"></a>
## Unit 14: Karte vergleichen, ausarbeiten und exportieren

Öffnen Sie `documentation/unit14.txt` im Editor.

- [ ] `unit14_start.qgz` öffnen und sofort als `unit14_abschluss.qgz` speichern.
- [ ] Die beiden Bilder in `ersatz/` vergleichen: gleiche Intervalle und Quantile, jeweils fünf Klassen.
- [ ] Eine der beiden Methoden begründet auf `hoehe_m` anwenden; Klassengrenzen prüfen.
- [ ] Titel und Legende überarbeiten; Kartenausschnitt, Maßstab und Quellen kontrollieren.
- [ ] Als `figures/abschlusskarte_unit14.pdf` und als PNG mit 150 dpi exportieren; beide Dateien öffnen und in vorgesehener Größe prüfen.
- [ ] Partnercheck durchführen, eine begründete Korrektur einarbeiten und eine Aussagegrenze dokumentieren.

**Fertig** · Projekt, PDF, PNG und kurze Begründung liegen vor. Bei Problemen mit der Arbeitskopie öffnen Sie `unit14_start.qgz` erneut und speichern eine neue Kopie.

## Was zur Vertiefung gehört

Eigene Portal- und Datensuchen, weitere Filter oder Auswahlbeziehungen, zusätzliche Symbolisierungen und Histogramme, das Ersetzen vorbereiteter Unit-14-Daten sowie ein vollständig neues Kartenlayout gehören nicht zu den verbindlichen Kurzpfaden.
