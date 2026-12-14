---
title: "QGIS-Kurzchecklisten: Units 10–14"
layout: single
permalink: /material/qgis-kernpfade.html
toc: true
---

Diese Seite bündelt die **verbindlichen Praxiswege** der gemeinsamen Sitzungen. Die ausführlichen Unit-Seiten bleiben das Nachschlagewerk. Arbeiten Sie zuerst die jeweilige Kurzcheckliste ab; zusätzliche Varianten sind freiwillige Vertiefung.

Für alle Units gilt: Entpacken Sie das [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) vollständig, behalten Sie seine Ordnerstruktur bei und verwenden Sie `EPSG:25832` als Projekt- und Ausgabe-CRS. Eigene Ergebnisse gehören nach `data_output/`, Notizen nach `documentation/`.

<a id="unit10"></a>
## Unit 10: Lokales Projekt sichern

**1. Die Karte aufbauen**

- [ ] QGIS 3.44.15 „Solothurn“ starten. Ein neues Projekt mit `EPSG:25832` im Paketordner neben der `README.md` als `unit10_einstieg.qgz` speichern.
- [ ] Im QGIS-Browser `data_raw/marburg_basis.gpkg` aufklappen und den Layer `gewaesser` laden. Das Höhenraster `data_raw/dgm_marburg_10m.tif` laden.
- [ ] `gewaesser` im Layer-Bereich über das Höhenraster ziehen, beide aktivieren und auf das Höhenraster zoomen.
- [ ] Nur die Linien aus- und wieder einblenden. Prüfen, ob das Gelände dabei durchgängig sichtbar bleibt.

**2. Die Karte prüfen und sichern**

- [ ] Eine Gewässerlinie auswählen. Die `quell_id` aus der markierten Tabellenzeile im [Protokoll]({{ '/unit10/unit10-02_qgigs.html' | relative_url }}#das-protokoll-vergleichen) in der Zeile „Vektor“ vermerken.
- [ ] Quelle, Datenmodell, Layer-CRS und Ausdehnung beider Layer im U10-Abschnitt von `documentation/processing_notes.md` festhalten.
- [ ] Das Projekt-CRS vor dem Speichern auf `EPSG:25832` prüfen. Das Projekt speichern, QGIS vollständig beenden und die gespeicherte `.qgz` in einer neuen Sitzung öffnen.
- [ ] Gewässer aus- und wieder einblenden. Die Linien verschwinden und erscheinen wieder über dem sichtbaren Höhenraster. Den Öffnungstest im Protokoll vermerken.

**Fertig:** Das Projekt findet beide lokalen Quellen nach dem Neustart und zeigt dieselbe Karte. [Ausführlicher Praxisweg]({{ '/unit10/unit10-02_qgigs.html' | relative_url }}#praktische-übung). Die eigene WMS-Einrichtung ist freiwillig. Das gespeicherte Kartenbild liegt in `ersatz/`.

<a id="unit11"></a>
## Unit 11: Tabelle in geprüfte Punkte überführen

- [ ] Nach der Winterpause QGIS öffnen und Browser, Layer-Bereich, Kartenansicht und Projekt-CRS kurz wiederfinden.
- [ ] Projekt als `unit11_punktdaten.qgz` speichern und die CSV-Struktur prüfen.
- [ ] `decimalLongitude` als x und `decimalLatitude` als y mit dem Import-CRS `EPSG:4326` verwenden.
- [ ] Lage und wichtige Attribute der 79 importierten Records prüfen.
- [ ] Mit `"coordinateUncertaintyInMeters" > 0 AND "coordinateUncertaintyInMeters" <= 100` auswählen.
- [ ] Die 56 ausgewählten Records als `data_output/unit11_results.gpkg/gbif_checked` in `EPSG:25832` exportieren und erneut laden.
- [ ] Quelle, DOI, Auswahlregel sowie ein- und ausgeschlossene Recordzahlen dokumentieren.

**Fertig:** `gbif_checked` enthält 56 Punkte im gemeinsamen Schema. Wenn Import oder Export nicht rechtzeitig gelingt, wird mit `ersatz/unit11_results.gpkg/gbif_checked` weitergearbeitet.

<a id="unit12"></a>
## Unit 12: Räumliche Auswahlen speichern

- [ ] `gbif_checked`, `gewaesser` und `schutzgebiete` laden und Geometrietyp sowie CRS prüfen; erwartet werden 56 Punkte, 412 Gewässer-Features und 22 Schutzgebiets-Features.
- [ ] Mit `"kategorie" = 'FFH'` zehn Schutzgebiete auswählen und als `schutzgebiete_auswahl` speichern.
- [ ] GBIF-Punkte mit **schneidet** gegen `schutzgebiete_auswahl` auswählen und vier Treffer als `gbif_in_schutzgebieten` speichern.
- [ ] Gewässer ebenso auswählen und 106 Treffer als `gewaesser_an_schutzgebieten` speichern.
- [ ] Alle drei Layer in `data_output/unit12_results.gpkg` erneut laden und prüfen.
- [ ] Auswahlregeln, Featurezahlen und eine Grenze der räumlichen Aussage dokumentieren.

**Fertig:** Das GeoPackage enthält die drei geprüften Ergebnislayer. Falls ein Schritt scheitert, stehen die gleichnamigen Layer in `ersatz/unit12_results.gpkg` bereit.

<a id="unit13"></a>
## Unit 13: Höhenwerte an Punkte übertragen

- [ ] DGM und `gbif_checked` laden; Zellgröße, Ausdehnung, CRS, Einheit und NoData prüfen.
- [ ] Einen gültigen Rasterwert und einen NoData-Fall abfragen.
- [ ] Rasterwerte an den Punkten abtasten und das Ergebnisfeld kontrolliert `hoehe_m` nennen.
- [ ] Das Ergebnis als `data_output/unit13_results.gpkg/gbif_mit_hoehe` speichern.
- [ ] 56 Records prüfen: 35 mit gültiger Höhe und 21 mit `NULL`.
- [ ] Je einen gültigen und fehlenden Wert kontrollieren sowie Raster- und Koordinatenunsicherheit dokumentieren.

**Fertig:** `gbif_mit_hoehe` behält alle geprüften Punkte und unterscheidet gültige Höhen von `NULL`. Bei technischen Problemen wird `ersatz/unit13_results.gpkg/gbif_mit_hoehe` verwendet.

<a id="unit14"></a>
## Unit 14: Karte vergleichen, ausarbeiten und exportieren

- [ ] `unit14_start.qgz` öffnen und sofort als `unit14_abschluss.qgz` speichern.
- [ ] Die beiden Bilder in `ersatz/` vergleichen: gleiche Intervalle und Quantile, jeweils fünf Klassen.
- [ ] Eine der beiden Methoden begründet auf `hoehe_m` anwenden; Klassengrenzen prüfen.
- [ ] Titel und Legende überarbeiten; Kartenausschnitt, Maßstab und Quellen kontrollieren.
- [ ] Als `figures/abschlusskarte_unit14.pdf` und als PNG mit 150 dpi exportieren; beide Dateien öffnen und in vorgesehener Größe prüfen.
- [ ] Partnercheck durchführen, eine begründete Korrektur einarbeiten und eine Aussagegrenze dokumentieren.

**Fertig:** Projekt, PDF, PNG und kurze Begründung liegen vor. Spätestens in Minute 45 wird zum Layout und in Minute 62 zum Export gewechselt. Falls das eigene Projekt ausfällt, wird mit `unit14_beispiel.qgz` weitergearbeitet.

## Was zur Vertiefung gehört

Eigene Portal- und Datensuchen, weitere Filter oder Auswahlbeziehungen, zusätzliche Symbolisierungen und Histogramme, das Ersetzen vorbereiteter Unit-14-Daten sowie ein vollständig neues Kartenlayout gehören nicht zu den verbindlichen Kurzpfaden.
