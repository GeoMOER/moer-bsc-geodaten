---
title: Punktdaten in QGIS
published: true
toc: true
header:
  image: assets/images/unit11/DataSwamp_Stage11.png
  image_description: "Wald- und Kulturlandschaft mit verteilten Beobachtungspunkten und angedeuteten Unsicherheitsbereichen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Kurzer Wiedereinstieg nach der Winterpause

Verwenden Sie QGIS 3.44.15. Links im **Browser** finden Sie die Dateien, im **Layerbereich** die geladenen Daten. Fehlt einer der Bereiche, blenden Sie ihn über **Ansicht → Bedienfelder** wieder ein. Unten rechts steht das Koordinatenreferenzsystem (CRS) des Projekts.

## Von der Tabelle zur Karte

Die Datei enthält 79 Meldungen. Sie prüfen zuerst, ob QGIS sie an der erwarteten Stelle anzeigt. Danach entscheiden Sie anhand der Ortsunsicherheit, welche Meldungen Sie für die Übersichtskarte übernehmen. Beim Speichern entsteht ein eigener Layer für die nächsten beiden Units.

## Arbeitsordner vorbereiten

Öffnen Sie den entpackten Ordner `marburg_geodaten` aus Unit 10 oder entpacken Sie das [Übungspaket]({{ '/material/marburg.html' | relative_url }}) vollständig. Öffnen Sie `documentation/unit11.txt` im Texteditor und speichern Sie Ihre Einträge jeweils mit **Strg+S**. Die Herkunft der Daten steht in `documentation/quellen.txt`.

## Datensatz vor dem Import prüfen

Lassen Sie `data_raw/gbif_feuersalamander_marburg.csv` und die gleichnamige Datei mit der Endung `.csvt` nebeneinander liegen. Die zweite Datei gibt die Spaltentypen vor. Öffnen Sie die CSV zur Kontrolle im Texteditor und lassen Sie die Originaldatei unverändert.

| Merkmal | Erwartung in dieser Datei |
|---|---|
| Erste Zeile | 13 Feldnamen, beginnend mit `gbifID` |
| Spalten und Zahlen | Komma trennt Felder, Punkt trennt Nachkommastellen |
| Erste Meldung | `5012616638`, x = `8.817572`, y = `50.807076` |
| Datentypen | `gbifID` und `occurrenceID` als Text, Koordinaten und Unsicherheit als Zahlen |

Der wissenschaftliche Name enthält selbst ein Komma. Die Anführungszeichen halten den Namen in einer Spalte.

## Neues QGIS-Projekt anlegen

1. Wählen Sie **Projekt → Neu**. Stellen Sie unten rechts **ETRS89 / UTM Zone 32N** (`EPSG:25832`) ein.
2. Speichern Sie im Hauptordner `marburg_geodaten` unter `unit11_punktdaten.qgz`.
3. Klappen Sie im Browser `data_raw/marburg_basis.gpkg` auf. Laden Sie `untersuchungsgebiet` per Doppelklick und wählen Sie mit der rechten Maustaste **Auf Layer zoomen**. Das Rechteck zeigt den Gebietsausschnitt um Marburg.

## Textdatei als Punktlayer importieren

### 1. Datenquellenmanager öffnen

Öffnen Sie die Datenquellenverwaltung über **Layer → Layer hinzufügen → Getrennte Textdatei als Layer hinzufügen** oder wählen Sie dort **Getrennte Texte**.

![Schematische Ansicht des QGIS-Dialogs „Getrennte Texte“: Für die CSV-Datei sind UTF-8 und Komma eingestellt; die Vorschau zeigt getrennte Spalten. Als Punktkoordinaten sind decimalLongitude für x und decimalLatitude für y sowie EPSG:4326 als Geometrie-CRS gewählt.]({{ '/assets/images/unit11/qgis-csv-import.svg' | relative_url }})

*Die schematische Dialogansicht hebt die fehleranfälligen Einstellungen hervor. Alle einzutragenden Werte stehen zusätzlich in den folgenden Schritten.*

### 2. Datei und Zeichencodierung wählen

Wählen Sie die CSV aus `data_raw`, **UTF-8**, **CSV** mit **Komma** und die erste Zeile als Feldnamen. Lassen Sie die Felddatentypen erkennen. Die Option **Dezimaltrennzeichen ist Komma** bleibt aus. Kontrollieren Sie die Spalten in der Vorschau.

### 3. Geometrie definieren

Wählen Sie **Punktkoordinaten**. Für das **X-Feld** nehmen Sie `decimalLongitude` (Längengrad), für das **Y-Feld** `decimalLatitude` (Breitengrad). Geben Sie als **Geometrie-CRS** WGS 84 (`EPSG:4326`) an. Die Werte in der CSV sind Gradangaben. QGIS rechnet sie für die Anzeige im Projekt um.

### 4. Layer hinzufügen

Klicken Sie auf **Hinzufügen** und schließen Sie den Dialog. Schieben Sie den Punktlayer über das Untersuchungsgebiet. Speichern Sie das Projekt.

## Lage der Punkte prüfen

Zoomen Sie auf das Untersuchungsgebiet. Die Punkte müssen im Rechteck liegen. Wenn Sie auf den Punktlayer zoomen müssen und das Rechteck verschwindet, prüfen Sie zuerst x, y und das Geometrie-CRS. Vertauschte Werte wie 50,81° Ost und 8,82° Nord sind weltweit möglich, passen aber nicht zu Marburg. Entfernen Sie bei einem Importfehler nur den Textlayer aus dem Projekt und wiederholen Sie den Import.

## Attribute untersuchen

Öffnen Sie per Rechtsklick auf den Textlayer die **Attributtabelle** und lassen Sie alle Objekte anzeigen. Vergleichen Sie die **79 Zeilen** mit dem Protokoll und tragen Sie die Zahl ein. Suchen Sie die erste Meldung anhand der Kennung. Ihre Ortsunsicherheit beträgt 25 m. Prüfen Sie unter **Layereigenschaften → Felder** die Datentypen aus der Tabelle oben.

## Datensätze mit Ausdrücken auswählen

Unsere Übersichtskarte soll grob verortete Meldungen ausschließen. Wir nehmen für diese Übung einen positiven Unsicherheitsradius von höchstens 100 m in Kauf. Ein fehlender Wert lässt die Unsicherheit offen. Die Grenze ist eine fachliche Entscheidung für diese Karte.

Öffnen Sie in der Attributtabelle **Objekte nach Ausdruck wählen**. Kopieren Sie den folgenden Ausdruck und ersetzen Sie damit die bisherige Auswahl.

```sql
"coordinateUncertaintyInMeters" > 0 AND "coordinateUncertaintyInMeters" <= 100
```

Wählen Sie **Objekte wählen** und schließen Sie den Ausdrucksdialog. Die ausgewählten Zeilen sind markiert. Alle übrigen bleiben in der Tabelle. Eine gefilterte Tabellenansicht allein markiert keine Objekte für den Export.

## Eine Qualitätsentscheidung dokumentieren

| Unsicherheit | Anzahl | Entscheidung |
|---|---:|---|
| 25 m | 56 | übernehmen |
| 250 m | 23 | für diese Karte ausschließen |

Tragen Sie beide Zahlen und Ihre Begründung in `documentation/unit11.txt` ein. Die Regel begrenzt die gemeldete Ortsunsicherheit, lässt aber möglicherweise Lücken entstehen. Ein Hinweis auf Rundung im Feld `issue` verdient eine Prüfung, auch wenn der Wert die Regel erfüllt.

## Gefilterte Records als GeoPackage speichern

1. Prüfen Sie, ob noch **56 von 79** Objekten ausgewählt sind. Klicken Sie mit der rechten Maustaste auf den **CSV-Layer** und wählen Sie **Exportieren → Gewählte Objekte speichern als …**. Bei **Objekte speichern als …** aktivieren Sie **Nur gewählte Objekte speichern**.
2. Wählen Sie **GeoPackage** und über den Dateidialog `data_output/unit11_results.gpkg` im Arbeitsordner. Tragen Sie als Layernamen `gbif_checked` ein. Behalten Sie alle Felder bei.
3. Stellen Sie im Exportdialog **EPSG:25832** ein und bestätigen Sie. Beim Export berechnet QGIS neue Koordinaten in Metern. Eine bloße Änderung der CRS-Zuweisung würde die Gradwerte falsch deuten.
4. Blenden Sie die CSV aus. Falls QGIS den Export sofort hinzugefügt hat, entfernen Sie den neuen Layer aus dem Projekt. Aktualisieren Sie den Browser, klappen Sie die Datei in `data_output` auf und laden Sie `gbif_checked` erneut.
5. Prüfen Sie in der Attributtabelle **56 Zeilen** und in den Layereigenschaften **Quelle, Punktgeometrie und EPSG:25832**. Die Punkte bleiben im Untersuchungsgebiet. Die ursprünglichen Längen- und Breitengrade stehen weiterhin als Attribute in der Tabelle. Speichern Sie Projekt und Protokoll.

## Quelle und Verarbeitung dokumentieren

Vergleichen Sie die vorbereiteten Angaben zu Quelle, DOI, Abrufdatum und Lizenz mit `documentation/quellen.txt`. Ergänzen Sie den Arbeitsweg und die Kontrolle nach dem erneuten Laden. Erklären Sie in einem Satz, warum Sie für die Übersichtskarte die Unsicherheit begrenzen und welche Folge das hat.

## Kleine Forschungsfrage

**Was lässt sich aus einer Kartenlücke schließen?** Schreiben Sie eine Aussage mit einer möglichen Erklärung in Ihr Protokoll. Vergleichen Sie anschließend beide Sätze und die Zahlen mit dem Beispiel.

<details markdown="1">
<summary>Beispiel für das ausgefüllte Protokoll</summary>

NABU&#124;naturgucker über GBIF, [Datensatz-DOI 10.15468/uc1apo](https://doi.org/10.15468/uc1apo), CC BY 4.0. Abruf der GBIF-Suche am 08.09.2026 ohne eigenen Download-DOI. 79 Meldungen aus der CSV in EPSG:4326.

**Auswahl.** Damit sich die gemeldeten Orte auf der Übersichtskarte räumlich eingrenzen lassen, akzeptieren wir Unsicherheitsradien über 0 bis einschließlich 100 m. Wir übernehmen 56 Meldungen und verlieren dadurch 23 gröber verortete Nachweise für diese Karte.

**Aussage.** In der Lücke liegt in unserer Auswahl kein Nachweis vor. Vielleicht hat dort niemand gesucht oder eine Meldung fiel wegen ihrer Ortsunsicherheit heraus.

**Kontrolle.** Nach dem erneuten Laden aus `data_output/unit11_results.gpkg` enthält `gbif_checked` 56 Nachweise in EPSG:25832. Falls Sie Ersatzdaten verwendet haben, nennen Sie den Grund und den tatsächlichen Pfad.

</details>

## Typische Probleme

| Beobachtung | Nächster Schritt |
|---|---|
| Eine lange Spalte oder falsche Zahlen | Komma als Feldtrenner, Dezimalpunkt und CSVT prüfen. |
| 79 Zeilen im Export | Fehlerhaften Export aus dem Projekt entfernen. Auswahl und Exportoption prüfen. Beim erneuten Export nur den fehlerhaften Layer `gbif_checked` im vorgesehenen GeoPackage ersetzen. Genau diesen Layer neu laden und auf 56 Zeilen prüfen. |
| Weniger Symbole als Datensätze | Die 56 Zeilen haben 45 verschiedene Koordinatenpaare. Prüfen Sie die Zeilenzahl. |
| Kein nutzbarer Export | Laden Sie `gbif_checked` aus `ersatz/unit11_results.gpkg`. Vermerken Sie den Grund und die tatsächlich verwendete Quelle im Protokoll. |

## Zusammenfassung

Für **Unit 12 und Unit 13** benötigen Sie jeweils alle 56 Nachweise in `gbif_checked`. Bewahren Sie den Ordner zusammen mit dem Protokoll auf. Die räumliche Teilauswahl aus Unit 12 dient einer eigenen Fragestellung.

## Punkte symbolisieren

**Freiwillig.** Vergleichen Sie am CSV-Layer unter **Eigenschaften → Symbolisierung → Kategorisiert** die beiden Werte von `coordinateUncertaintyInMeters`. Wählen Sie unterschiedliche Farben und Formen und klicken Sie auf **Klassifizieren**. So sehen Sie, wo Meldungen durch die Auswahl entfallen.

### Fehlende Koordinaten finden

`"decimalLongitude" IS NULL OR "decimalLatitude" IS NULL` sucht leere Koordinatenfelder in der Ausgangstabelle. Prüfen Sie diese vor dem Punktimport, da Zeilen ohne Geometrie dabei fehlen können.

### Records ab dem Jahr 2000 auswählen

`"year" >= 2000` setzt eine zusätzliche zeitliche Grenze.

### Records mit Qualitätsflags finden

`"issue" IS NOT NULL AND "issue" <> ''` zeigt Einträge mit Prüfhinweisen.

### Records mit angegebener Koordinatenunsicherheit auswählen

`"coordinateUncertaintyInMeters" IS NOT NULL` prüft nur, ob eine Angabe vorliegt. Die 250-m-Meldungen erfüllen diese Bedingung ebenfalls. Wenden Sie diese Beispiele erst nach dem Export an, da eine neue Auswahl die bisherige ersetzen kann.

## Weiterführende Informationen

* [QGIS: Getrennte Textdateien und Koordinatenfelder](https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/supported_data.html#delimited-text-files)
* [QGIS: Daten öffnen](https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/opening_data.html)
* [QGIS: Vektorlayer in einem anderen CRS speichern](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/reproject_transform.html)
