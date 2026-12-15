---
title: "Übungsdaten: Marburg und Umgebung"
layout: single
permalink: /material/marburg.html
toc: false
---

[**Übungspaket Marburg herunterladen (ZIP)**]({{ '/assets/data/marburg/marburg_geodaten.zip' | relative_url }})

Sie brauchen das Paket einmal für die Units 10–14. Wir verwenden **QGIS 3.44.15 „Solothurn“**. Die Fassung vom 15.12.2026 enthält die Messstation Firmaneiplatz aus [Unit 09]({{ '/unit09/unit09-00_overview.html' | relative_url }}).

## So beginnen Sie

1. Entpacken Sie das ZIP vollständig. Öffnen Sie den Ordner `marburg_geodaten`. Fehlt die Datei `README.txt`, entpacken Sie die neue Fassung in einen eigenen Ordner.
2. Legen Sie in QGIS ein neues Projekt mit `EPSG:25832` an. Speichern Sie es im Hauptordner als `unit10_einstieg.qgz`.
3. Öffnen Sie im QGIS-Browser den Ordner `data_raw`. Klappen Sie `marburg_basis.gpkg` auf. Doppelklicken Sie auf `gewaesser` und auf `firmaneiplatz`. Laden Sie danach `dgm_marburg_10m.tif`.
4. Ordnen Sie die Layer von oben nach unten an und setzen Sie alle drei Häkchen. Klicken Sie mit der rechten Maustaste auf das Raster und wählen Sie **Auf Layer zoomen**.

| Layer | Was sehen Sie? |
|---|---|
| Oben · `firmaneiplatz` | Den Messort aus Unit 09 als beschrifteten Punkt |
| Mitte · `gewaesser` | Die Lahn und weitere Gewässer als Linien |
| Unten · `dgm_marburg_10m` | Die Geländehöhe als Raster |

**Ihre Kontrolle** · Blenden Sie die Gewässer aus. Der Firmaneiplatz und das Gelände bleiben sichtbar. Blenden Sie die Linien wieder ein und speichern Sie das Projekt.

[Beide Aufgaben in QGIS Schritt für Schritt]({{ '/unit10/unit10-02_qgigs.html' | relative_url }}#praktische-übung)

## Was verwenden wir in welcher Unit?

Öffnen Sie im Ordner `documentation` jeweils die Textdatei der Sitzung mit dem Editor (Notepad). Schreiben Sie Ihre Antworten ans Zeilenende und speichern Sie mit **Strg+S**.

| Unit | Ergebnis | Protokoll |
|---|---|---|
| [10]({{ '/unit10/unit10-00_overview.html' | relative_url }}) | Projekt mit drei sichtbaren Layern nach dem Neustart | `unit10.txt` |
| [11]({{ '/unit11/unit11-00_overview.html' | relative_url }}) | Geprüfte Feuersalamander-Nachweise aus der CSV-Datei | `unit11.txt` |
| [12]({{ '/unit12/unit12-00_overview.html' | relative_url }}) | Nachweise und Gewässer an FFH-Gebieten | `unit12.txt` |
| [13]({{ '/unit13/unit13-00_overview.html' | relative_url }}) | Höhenwerte und fehlende Werte für die Nachweise | `unit13.txt` |
| [14]({{ '/unit14/unit14-00_overview.html' | relative_url }}) | Abschlusskarte als PDF und PNG | `unit14.txt` |

Bewahren Sie den **ganzen Ordner** auf. Lassen Sie die Ausgangsdaten in `data_raw` unverändert. Speichern Sie eigene Geodaten in `data_output` und Kartenexporte in `figures`. Die [Kurzchecklisten]({{ '/material/qgis-kernpfade.html' | relative_url }}) zeigen die Schritte und wann Sie Dateien aus `ersatz` brauchen.

<details id="wms-für-unit-10" markdown="1">
<summary>Unit 10 · Schutzgebiete aus dem Webdienst anzeigen</summary>

Die [WMS-Vorführung]({{ '/unit10/unit10-03_datenquellen.html' | relative_url }}#einen-wms-in-qgis-einbinden) können Sie freiwillig nachvollziehen. Legen Sie die Verbindung **HLNUG Schutzgebiete Hessen** mit dieser Adresse an.

```text
https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer
```

Wählen Sie `Naturschutzgebiete`. Ohne Verbindung öffnen Sie das Kartenbild `ersatz/wms_schutzgebiete.png`.

</details>

<details id="untersuchungsgebiet-und-grenzen-der-daten" markdown="1">
<summary>Untersuchungsgebiet und Grenzen der Daten</summary>

Das 20 × 20 km große Gebiet um Marburg ist ein Übungsausschnitt. Gewässer und Schutzgebiete, die den Ausschnitt schneiden, sind vollständig enthalten. Sie können über den Rand hinausragen.

Die Übungsauswahl umfasst 56 der 79 Nachweise mit einer angegebenen Koordinatenunsicherheit über 0 bis einschließlich 100 m. Das Höhenraster enthält Mittelwerte für 10 × 10 m große Zellen. Es liefert für 35 Nachweise eine Höhe. Bei 21 fehlt der Wert. Eine Lücke auf der Karte belegt keine Abwesenheit des Feuersalamanders.

</details>

<details id="vorbereitetes-kartenprojekt" markdown="1">
<summary>Unit 14 · Abschlusskarte</summary>

Öffnen Sie erst in Unit 14 `unit14_start.qgz` und speichern Sie eine Kopie als `unit14_abschluss.qgz`. Bearbeiten Sie das [Kartenlayout]({{ '/unit14/unit14-03_kartenlayout.html' | relative_url }}) in dieser Kopie. [Beispielkarte als PDF ansehen]({{ '/assets/data/marburg/abschlusskarte_beispiel.pdf' | relative_url }}).

</details>

## Quellen und Nutzungsangaben

Die Angaben zur Herkunft, Bearbeitung und Nutzung stehen in `documentation/quellen.txt`. Die Geodaten für die Übungen wurden am 08.09.2026 abgerufen.

- Station 24 am Firmaneiplatz · [Marburger Sensorprojekt, Stationsverzeichnis]({{ '/unit09/unit09-00_overview.html' | relative_url }})
- Nachweise · [NABU&#124;naturgucker über GBIF](https://doi.org/10.15468/uc1apo), CC BY 4.0. Der DOI bezeichnet den Quelldatensatz.
- Schutzgebiete · [HMLU, bereitgestellt durch das HLNUG](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz), Nutzung mit Quellenvermerk
- Gewässer · [HLNUG, Gewässernetz 1:25.000](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/wasser), CC BY 4.0
- Gelände · [Hessen Geodatenmanagement, DGM1](https://hvbg.hessen.de/landesvermessung/geotopographie/3d-daten/digitale-gelaendemodelle), Datenlizenz Deutschland Zero 2.0
