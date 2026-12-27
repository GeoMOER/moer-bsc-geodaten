---
title: Rasterdaten in QGIS
published: true
toc: true
header:
  image: assets/images/unit13/DataSwamp_Stage13.png
  image_description: "Digitales Geländemodell, das in sichtbare Rasterzellen mit markierten Beobachtungspunkten übergeht"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick

Vier der 56 Nachweise treffen ein FFH-Gebiet. Für die Höhenfrage verwenden wir wieder **alle 56 Nachweise aus Unit 11**. Die Auswahl aus Unit 12 würde die Frage auf Schutzgebiete einschränken.

## Daten und Projekt vorbereiten

Legen Sie in QGIS 3.44.15 das Projekt `unit13_raster.qgz` mit `EPSG:25832` im Hauptordner `marburg_geodaten` an. Öffnen Sie `documentation/unit13.txt` im Editor. [Übungspaket]({{ '/material/marburg.html' | relative_url }}) · [Kurzweg]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit13)

## Rasterlayer laden

Laden Sie im Browser `data_raw/dgm_marburg_10m.tif` per Doppelklick. Wählen Sie mit der rechten Maustaste **Auf Layer zoomen**.

## Datenquelle dokumentieren

Das Kursraster stammt aus dem ATKIS DGM1 von Hessen Geodatenmanagement (Datenlizenz Deutschland – Zero 2.0). Das Paket mittelt je 10-m-Zelle die verfügbaren DGM1-Werte. Bei unvollständiger Abdeckung können nur Teile der Zelle zum Mittel beitragen. Prüfen Sie den Herkunftsnachweis in `documentation/quellen.txt`.

## Rastereigenschaften prüfen

Öffnen Sie **Layereigenschaften → Information**. Vergleichen Sie die Angaben mit der Dokumentation.

| Eigenschaft | Kursraster |
|---|---|
| Spalten × Zeilen | 2 000 × 2 000 |
| Zelle | 10 m × 10 m |
| Ausdehnung in m | Ost 474 000 bis 494 000, Nord 5 619 000 bis 5 639 000 |
| Lage und Höhenbezug | EPSG:25832, Höhen in Metern über NHN (DHHN2016_NH) |
| Band | 1, Fließkommazahlen (Float32) |
| NoData | −9999 kennzeichnet fehlende Werte |

## Zellstruktur sichtbar machen

Zoomen Sie weit hinein. Die 20 km breite Rasterdatei enthält auch Zellen ohne gültige Höhe. Die Ausdehnung allein sagt daher wenig über die nutzbare Abdeckung.

## Höhenwerte darstellen

Wählen Sie unter **Eigenschaften → Symbolisierung** eine **Einkanal-Pseudofarbe** für Band 1. Laden Sie Minimum und Maximum aus dem Raster und wählen Sie einen kontinuierlichen Verlauf von hell nach dunkel. Klicken Sie auf **Anwenden**. Wenn −9999 als Minimum erscheint, prüfen Sie zuerst den NoData-Eintrag.

## GBIF-Punkte hinzufügen

Öffnen Sie `data_output/unit11_results.gpkg` und laden Sie `gbif_checked`. Verwenden Sie bei Bedarf `ersatz/unit11_results.gpkg`. Schieben Sie den Punktlayer über das Raster. Kontrollieren Sie die 56 Zeilen und heben Sie frühere Auswahlen auf.

## Zellwerte abfragen

Suchen Sie in der Punktetabelle mit **Objekte nach Ausdruck wählen** die Meldung `"gbifID" = '5012616638'`. Zoomen Sie auf die Auswahl und so weit hinein, dass Sie die Zelle am Mittelpunkt des Symbols erkennen. Aktivieren Sie das DGM. Wählen Sie **Objekte abfragen** für den aktuellen Layer und klicken Sie in diese Zelle. Wiederholen Sie das für `5012778768`. Bei NoData kann die Abfrage ohne Zahlenwert bleiben. Die zweite Meldung liegt fast auf einer Zellgrenze. Zoomen Sie im Zweifel stärker hinein. Für die spätere Kontrolle zählt die gespeicherte Punktkoordinate. Heben Sie danach die Punktauswahl auf.

## Rasterwerte an Punkten abtasten

![Ein Beobachtungspunkt liegt in einer Rasterzelle mit dem sichtbaren Wert 228 und erhält diesen Wert beim Abtasten als Attribut hoehe_m.]({{ '/assets/images/unit13/raster-workflow.svg' | relative_url }})

*Die 228 m in der Skizze sind ein Beispiel. Die Kontrollwerte des Kurspakets finden Sie unten.*

1. Öffnen Sie **Verarbeitung → Werkzeugkiste → Rasterwerte abtasten**. Eingabe ist `gbif_checked` mit allen 56 Zeilen, Raster ist `dgm_marburg_10m.tif`. Lassen Sie die Beschränkung auf ausgewählte Objekte aus.
2. Setzen Sie das **Ausgabespaltenpräfix** auf `hoehe_`. Erzeugen Sie einen **temporären Layer**. Das Feld `hoehe_1` enthält den Wert von Band 1.
3. Öffnen Sie **Feld umbenennen** in der Werkzeugkiste. Wählen Sie das soeben erzeugte Ergebnis als Eingabe, `hoehe_1` als umzubenennendes Feld und `hoehe_m` als neuen Feldnamen. Lassen Sie den Typ Dezimalzahl bestehen. Führen Sie das Werkzeug ebenfalls temporär aus.
4. Rechtsklick auf den **umbenannten Ergebnislayer** → **Exportieren → Objekte speichern als …**. Wählen Sie alle 56 Objekte, Format **GeoPackage**, Datei `data_output/unit13_results.gpkg`, Layer `gbif_mit_hoehe`, CRS `EPSG:25832`. Behalten Sie alle Felder bei.

## Ergebnis kontrollieren

Entfernen Sie die temporären Layer und die automatisch geladene Exportkopie aus dem Projekt. Laden Sie im Browser **aus der Datei in data_output** den Layer `gbif_mit_hoehe` erneut. Prüfen Sie die Quelle und das Dezimalfeld `hoehe_m`. Speichern Sie das Projekt.

Prüfen Sie in der Attributtabelle mit **Objekte nach Ausdruck wählen** nacheinander `"hoehe_m" IS NOT NULL` und `"hoehe_m" IS NULL`. Ersetzen Sie jeweils die Auswahl. Vergleichen Sie die Summe mit der Zeilenzahl und beide Beispielpunkte mit Ihrer Rasterabfrage. Heben Sie die Auswahl auf.

<details markdown="1">
<summary>Kontrollwerte aus dem Kursdatensatz</summary>

| gbifID | Geländehöhe | Bedeutung |
|---|---|---|
| `5012616638` | rund 291,8 m | Wert der getroffenen 10-m-Zelle |
| `5012778768` | `NULL` | Zelle ohne gültigen Wert |

35 Zeilen mit Höhe und 21 ohne Höhe ergeben wieder 56 Meldungen. Im Raster kennzeichnet −9999 eine Lücke, in der Tabelle steht dafür `NULL`. Eine gemessene Höhe von 0 m wäre ein gültiger Wert.

</details>

## Ergebnisse beschreiben

Tragen Sie Werkzeug, Umbenennung, Anzahlen, beide Kennungen und die Vergleichswerte in `documentation/unit13.txt` ein. Speichern Sie mit **Strg+S**. Die Höhenkarte in Unit 14 verwendet die 35 Meldungen mit Zahlenwert. Hier bleiben alle 56 erhalten.

## Unsicherheiten beachten

Die Meldungen haben 25 m Unsicherheitsradius. Mehrere 10-m-Zellen kommen damit als tatsächlicher Fundort infrage. Am Hang können sich die Höhen deutlich unterscheiden. Die Nachkommastellen des Zellmittels belegen keine entsprechend genaue Messung am Tier.

## Häufige Probleme

| Befund | Abhilfe |
|---|---|
| Nur vier oder eine Zeile | Prüfen Sie Quelle und Auswahl. Verwenden Sie alle 56 Meldungen aus Unit 11. |
| Nur `hoehe_1` vorhanden | Benennen Sie das Feld um und exportieren Sie den umbenannten Layer. Prüfen Sie die Datei erneut. |
| Die Stichprobe weicht ab | Prüfen Sie das aktive Band und die Zelle am Mittelpunkt des Symbols. |
| Kein nutzbarer Export | Laden Sie `gbif_mit_hoehe` aus `ersatz/unit13_results.gpkg` und notieren Sie den Grund. |

## Histogramm untersuchen

**Freiwillig.** Öffnen Sie in den Rastereigenschaften das Histogramm von Band 1. Es beschreibt die gültigen Zellen des gesamten Rasters. Die Verteilung der 35 Höhen an den Nachweisorten beantwortet eine andere Frage.

<a id="kurzübung"></a>

## Zusammenfassung

* Raster müssen vor der Analyse anhand ihrer Metadaten und Layerinformationen geprüft werden.
* Einzelne Zellwerte können mit dem Abfragewerkzeug kontrolliert werden.
* Eine Pseudofarbdarstellung macht kontinuierliche Höhenunterschiede sichtbar, verändert aber nicht die Daten.
* Das Histogramm beschreibt die Verteilung der Rasterwerte.
* Mit **Rasterwerte abtasten** können Rasterwerte an Punktpositionen als neue Attribute gespeichert werden.
* Fehlende Ergebnisse können durch Punkte außerhalb des Rasters oder NoData-Zellen entstehen.
* DGM- und Punktunsicherheit begrenzen die Genauigkeit der fachlichen Aussage.

## Weiterführende Informationen

* [QGIS-Dokumentation: Rastereigenschaften](https://docs.qgis.org/latest/en/docs/user_manual/working_with_raster/raster_properties.html)
* [QGIS-Dokumentation: Rasterwerte abtasten](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/rasteranalysis.html#sample-raster-values)
* [Hessen Geodatenmanagement: Digitale Geländemodelle](https://hvbg.hessen.de/landesvermessung/geotopographie/3d-daten/digitale-gelaendemodelle)
* [Hessen Geodatenmanagement: Open Data](https://hvbg.hessen.de/geoinformation/open-data)
