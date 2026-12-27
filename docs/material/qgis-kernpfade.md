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

Öffnen Sie `documentation/unit11.txt` im Editor. [Ausführliche Anleitung]({{ '/unit11/unit11-03_punkte_qgis.html' | relative_url }})

- [ ] Neues Projekt `unit11_punktdaten.qgz` mit `EPSG:25832` anlegen. Aus `data_raw/marburg_basis.gpkg` den Layer `untersuchungsgebiet` laden.
- [ ] `data_raw/gbif_feuersalamander_marburg.csv` samt benachbarter CSVT über **Getrennte Texte** öffnen. UTF-8, Komma, Dezimalpunkt, x = `decimalLongitude`, y = `decimalLatitude`, Geometrie-CRS `EPSG:4326`.
- [ ] Lage im Rechteck und 79 Tabellenzeilen prüfen. Unsicherheit muss eine Zahl sein.
- [ ] Mit `"coordinateUncertaintyInMeters" > 0 AND "coordinateUncertaintyInMeters" <= 100` auswählen. 56 markiert, 23 ausgeschlossen.
- [ ] Nur die 56 ausgewählten Objekte in `EPSG:25832` nach `data_output/unit11_results.gpkg` als `gbif_checked` exportieren.
- [ ] CSV ausblenden, gespeicherten Layer erneut laden. Quelle, CRS, Lage und 56 Zeilen kontrollieren.
- [ ] Herkunft, DOI und Lizenz prüfen. Zahlen, Begründung und Aussage zur Kartenlücke ergänzen. Protokoll und Projekt speichern.

**Fertig** · Für Units 12 und 13 benötigen Sie jeweils den vollständigen Layer `gbif_checked`. Bei Problemen laden Sie ihn aus `ersatz/unit11_results.gpkg` und notieren den Grund.

<a id="unit12"></a>
## Unit 12: Räumliche Auswahlen speichern

Öffnen Sie `documentation/unit12.txt` im Editor. [Ausführliche Anleitung]({{ '/unit12/unit12-03_vektoren_qgis.html' | relative_url }})

- [ ] `unit12_vectors.qgz` im Paketordner anlegen. Aus `data_output/unit11_results.gpkg` den Layer `gbif_checked`, aus `data_raw/marburg_basis.gpkg` die Layer `gewaesser` und `schutzgebiete` laden und Geometrietyp sowie CRS prüfen; erwartet werden 56 Punkte, 412 Gewässer-Features und 22 Schutzgebiets-Features.
- [ ] Mit `"kategorie" = 'FFH'` zehn Schutzgebiete auswählen und als `schutzgebiete_auswahl` in `data_output/unit12_results.gpkg` speichern. Weitere Layer derselben Datei hinzufügen.
- [ ] GBIF-Punkte mit **schneidet** gegen `schutzgebiete_auswahl` auswählen und vier Treffer als `gbif_in_schutzgebieten` speichern.
- [ ] Gewässer ebenso auswählen und 106 Treffer als `gewaesser_an_schutzgebieten` speichern.
- [ ] Alle drei Layer in `data_output/unit12_results.gpkg` erneut laden und prüfen.
- [ ] Auswahlregeln, Featurezahlen und eine Grenze der räumlichen Aussage dokumentieren.

**Fertig:** Das GeoPackage enthält die drei geprüften Ergebnislayer. Falls ein Schritt scheitert, stehen die gleichnamigen Layer in `ersatz/unit12_results.gpkg` bereit.

<a id="unit13"></a>
## Unit 13: Höhenwerte an Punkte übertragen

Öffnen Sie `documentation/unit13.txt` im Editor. [Ausführliche Anleitung]({{ '/unit13/unit13-03_raster_qgis.html' | relative_url }})

- [ ] In `unit13_raster.qgz` das DGM `data_raw/dgm_marburg_10m.tif` und **alle 56** Nachweise aus `data_output/unit11_results.gpkg` (`gbif_checked`) laden. Zellgröße, Ausdehnung, CRS, Einheit und NoData prüfen.
- [ ] Einen gültigen Rasterwert und einen NoData-Fall abfragen.
- [ ] **Rasterwerte abtasten** mit Präfix `hoehe_` temporär ausführen. Im Ergebnis mit **Feld umbenennen** aus `hoehe_1` das Dezimalfeld `hoehe_m` machen.
- [ ] Den umbenannten Layer mit allen Zeilen als `gbif_mit_hoehe` nach `data_output/unit13_results.gpkg` exportieren. Temporäre Layer entfernen, Datei neu laden und `hoehe_m` prüfen.
- [ ] 56 Records prüfen: 35 mit gültiger Höhe und 21 mit `NULL`.
- [ ] Je einen gültigen und fehlenden Wert kontrollieren sowie Raster- und Koordinatenunsicherheit dokumentieren.

**Fertig:** `gbif_mit_hoehe` behält alle geprüften Punkte und unterscheidet gültige Höhen von `NULL`. Bei technischen Problemen laden Sie den Layer `gbif_mit_hoehe` aus `ersatz/unit13_results.gpkg`.

<a id="unit14"></a>
## Unit 14: Karte vergleichen, ausarbeiten und exportieren

Öffnen Sie `documentation/unit14.txt` im Editor. [Ausführliche Anleitung]({{ '/unit14/unit14-03_kartenlayout.html' | relative_url }}) · [Gesamter Arbeitsweg]({{ '/unit14/unit14-05_workflow.html' | relative_url }})

- [ ] `unit14_start.qgz` öffnen und sofort als `unit14_abschluss.qgz` speichern.
- [ ] Die beiden Bilder in `ersatz/` vergleichen: gleiche Intervalle und Quantile, jeweils fünf Klassen.
- [ ] Eine der beiden Methoden begründet auf `hoehe_m` anwenden; Klassengrenzen prüfen.
- [ ] Im Layout `abschlusskarte_unit14` Titel, Methodenangabe und Legende mit fünf Klassen abgleichen. Kartenausschnitt, Maßstab und Quellen kontrollieren.
- [ ] Als `figures/abschlusskarte_unit14.pdf` und als `figures/abschlusskarte_unit14.png` mit 150 dpi exportieren; beide Dateien öffnen und in vorgesehener Größe prüfen.
- [ ] Partnercheck durchführen, eine begründete Korrektur einarbeiten, Projekt speichern und beide Exporte erneut prüfen. 35 Meldungen an 34 Positionen, 21 ausgelassene und eine Aussagegrenze dokumentieren.

**Fertig** · Projekt, PDF, PNG und kurze Begründung liegen vor. Bei Problemen mit der Arbeitskopie öffnen Sie `unit14_start.qgz` erneut und speichern eine neue Kopie.

## Was zur Vertiefung gehört

Eigene Portal- und Datensuchen, weitere Filter oder Auswahlbeziehungen, zusätzliche Symbolisierungen und Histogramme, das Ersetzen vorbereiteter Unit-14-Daten sowie ein vollständig neues Kartenlayout gehören nicht zu den verbindlichen Kurzpfaden.
