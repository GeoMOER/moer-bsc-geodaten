---
title: Linien und Polygone in QGIS
published: true
toc: true
header:
  image: assets/images/unit12/DataSwamp_Stage12.png
  image_description: "Flusslandschaft mit Schutzgebietsfläche und Beobachtungspunkten innerhalb und außerhalb des Gebietes"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick

In Unit 11 haben Sie Zeilen anhand eines Werts ausgewählt. Jetzt wählen Sie zuerst Gebiete anhand ihrer Kategorie aus. Danach entscheidet die Lage zu diesen Gebieten darüber, welche Punkte und Gewässerlinien dazugehören.

## Projekt vorbereiten

Öffnen Sie in QGIS 3.44.15 ein neues Projekt in `EPSG:25832`. Speichern Sie es im Hauptordner `marburg_geodaten` als `unit12_vectors.qgz`. Öffnen Sie `documentation/unit12.txt` im Editor. [Übungspaket]({{ '/material/marburg.html' | relative_url }}) · [Kurzweg]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit12)

## Layer laden

Klappen Sie im QGIS-Browser die GeoPackages auf. Laden Sie die folgenden Layer per Doppelklick.

| Datei | Layer | Geometrie | Zeilen |
|---|---|---|---:|
| `data_output/unit11_results.gpkg` | `gbif_checked` | Punkt | 56 |
| `data_raw/marburg_basis.gpkg` | `gewaesser` | Linie | 412 |
| `data_raw/marburg_basis.gpkg` | `schutzgebiete` | Polygon | 22 |

Bei fehlender eigener Punktdatei verwenden Sie `ersatz/unit11_results.gpkg`. Vermerken Sie das im Protokoll.

## Eingangsdaten kontrollieren

Prüfen Sie unter **Eigenschaften → Information** den Geometrietyp und das Layer-CRS `EPSG:25832`. Öffnen Sie die Attributtabellen und vergleichen Sie die Zahlen oben. In `documentation/quellen.txt` finden Sie Herausgeber, Datenstand und Nutzungsbedingungen. Die amtlichen Objekte schneiden das 20-km-Rechteck um Marburg und können darüber hinausreichen.

## Layer sinnvoll anordnen

Ziehen Sie im Layerbereich die Punkte nach oben, darunter die Gewässer und zuletzt die Flächen. Zoomen Sie auf den Punktlayer. Ein WMS wie in Unit 10 liefert ein Kartenbild. Die räumliche Auswahl benötigt die Geometrien aus dem GeoPackage.

## Nach Attributen auswählen

1. Öffnen Sie die Tabelle von `schutzgebiete`. Wählen Sie **Objekte nach Ausdruck wählen** und erstellen Sie mit dem Ausdruck unten eine neue Auswahl.
2. Prüfen Sie die markierten Zeilen. Zehn der 22 Objekte gehören zur Kategorie FFH (Fauna-Flora-Habitat).
3. Rechtsklick auf `schutzgebiete` → **Exportieren → Gewählte Objekte speichern als …**. Wählen Sie **GeoPackage**, die Datei `data_output/unit12_results.gpkg`, den Layernamen `schutzgebiete_auswahl` und `EPSG:25832`. Laden Sie die gespeicherte Auswahl ins Projekt. Blenden Sie die 22 ursprünglichen Gebiete aus.

```sql
"kategorie" = 'FFH'
```

**Für alle weiteren Exporte** wählen Sie dieselbe Datei und jeweils einen neuen Layernamen. Fügen Sie den Layer dem vorhandenen GeoPackage hinzu. Brechen Sie ab, wenn QGIS die gesamte Datei überschreiben würde. [Direkt zur räumlichen Auswahl](#räumlich-auswählen)

## Längen und Flächen bestimmen

**Freiwilliger Anschluss an Unit 09.** Mit **Geometrieattribute hinzufügen** können Sie für den Gewässerlayer die Länge und für die Schutzgebiete die Fläche berechnen. Wählen Sie die Berechnung im Layer-CRS und kontrollieren Sie die Einheiten m und m². Ein Meter als Einheit garantiert keine verzerrungsfreie Messung.

Für die Beispielstationen Cappel (8,77° O, 50,78° N) und Marbach (8,73° O, 50,82° N) beträgt der geradlinige Abstand im UTM-Gitter EPSG:25832 rund **5 266,0 m**. Die kürzeste Strecke auf dem WGS-84-Ellipsoid beträgt **5 268,1 m**. Wenn Sie für eine Übersicht höchstens 10 m Projektionsabweichung zulassen, liegen die rund 2,1 m Unterschied innerhalb dieser Toleranz. Die gerundeten Stationskoordinaten begrenzen die Aussage über die tatsächlichen Orte zusätzlich.

![Zwei Referenzflächen von je 100 Quadratkilometern bei 30 und 60 Grad Nord. In Web Mercator erscheinen sie mit 133,8 und 398,7 Quadratkilometern im Kartengitter.]({{ '/assets/images/unit12/flaechenvergleich.svg' | relative_url }})

Beide Modellflächen sind im flächentreuen Gitter EPSG:6933 Quadrate mit 10 km Seitenlänge, zentriert auf 10° Ost bei 30° und 60° Nord. Dort bleibt das Verhältnis 1 zu 1 erhalten. In Web Mercator wirkt die nördliche Fläche rund dreimal so groß. Die angegebenen Werte beziehen sich auf die Flächen im jeweiligen Kartengitter.

## Räumlich auswählen

### Beobachtungen in Schutzgebieten

1. Öffnen Sie **Verarbeitung → Werkzeugkiste** und suchen Sie **Nach Position selektieren**.
2. Wählen Sie bei **Objekte wählen aus** den Layer `gbif_checked`. Aktivieren Sie nur **schneidet** (`intersects`). Vergleichslayer ist `schutzgebiete_auswahl` mit allen zehn FFH-Objekten. Erstellen Sie eine neue Auswahl.
3. Prüfen Sie die markierten Punkte in der Attributtabelle. Exportieren Sie nur die Auswahl wie oben in dieselbe Datei, diesmal als `gbif_in_schutzgebieten`.

### Gewässer, die Schutzgebiete schneiden

Wiederholen Sie den Lagevergleich mit `gewaesser` als Eingabe und denselben zehn FFH-Objekten. Speichern Sie die markierten Linien als `gewaesser_an_schutzgebieten`. Sie können beide Lagevergleiche in beliebiger Reihenfolge ausführen.

## Auswahl und Ergebnis unterscheiden

[![Dieselbe Linie schneidet dasselbe Polygon. Intersects markiert die vollständige Linie einschließlich der äußeren Abschnitte; Clip erzeugt eine neue, an der Polygongrenze gekürzte Ausgabegeometrie.]({{ '/assets/images/unit12/auswahl-zuschneiden.svg' | relative_url }})]({{ '/assets/images/unit12/auswahl-zuschneiden.svg' | relative_url }})

*Auch die 106 ausgewählten Gewässer-Features des Kurssnapshots werden beim Auswahlexport vollständig gespeichert. Ihre Gesamtlänge wäre deshalb nicht automatisch die Gewässerlänge innerhalb der Schutzgebiete. Zuschneiden dient hier nur der begrifflichen Abgrenzung und ist kein zusätzlicher Pflichtschritt.*

## Ergebnisse vorsichtig interpretieren

**Schneidet** bedeutet, dass es mindestens einen gemeinsamen Ort gibt. Auch ein Punkt auf dem Rand zählt. **Liegt innerhalb** würde diesen Randpunkt ausschließen. Die Prüfung verwendet die gespeicherte Koordinate. Bei 25 m Unsicherheitsradius kann der tatsächliche Ort außerhalb liegen. Jede markierte Eingabezeile zählt einmal, selbst wenn sie mehrere Gebiete trifft.

## Häufige Probleme

| Beobachtung | Kontrolle |
|---|---|
| 22 Gebiete im Vergleich | Laden Sie die gespeicherte Auswahl mit zehn FFH-Objekten. |
| 56 Punkte oder 412 Linien im Export | Prüfen Sie die Markierung und exportieren Sie nur gewählte Objekte. |
| Ein Ergebnis fehlt | Prüfen Sie, ob der letzte Export die ganze Datei ersetzt hat. Laden Sie bei Bedarf den gleichnamigen Layer aus `ersatz/unit12_results.gpkg` und dokumentieren Sie den Grund. |

<a id="kurzübung"></a>

## Ergebnis erneut öffnen

Entfernen Sie die drei Ergebnislayer aus dem Projekt und laden Sie sie im Browser aus `data_output/unit12_results.gpkg` neu. Kontrollieren Sie Quellen, CRS und Anzahlen. Halten Sie in `documentation/unit12.txt` die Regel, Zahlen und die Bedeutung einer ausgewählten Linie fest. Speichern Sie Text und Projekt.

<details markdown="1">
<summary>Vergleich mit dem Kursdatensatz</summary>

Zehn FFH-Objekte, vier Nachweise und 106 vollständige Gewässerlinien. Unter den Treffern ist die Meldung `5017842469`. Ein Abschnitt kann teilweise außerhalb liegen. Die Zahl 106 zählt Linienobjekte. Mehrere können zum selben Fluss gehören.

</details>

Für die Höhenabfrage in Unit 13 bleibt `gbif_checked` mit allen 56 Nachweisen erhalten.

## Zusammenfassung

- Punkte, Linien und Polygone können als getrennte Layer gemeinsam untersucht werden.
- Attributauswahlen verwenden Tabellenwerte; räumliche Auswahlen verwenden die Lage der Geometrien.
- Mit **Nach Position selektieren** lassen sich Features anhand räumlicher Beziehungen auswählen.
- Eine Auswahl ist zunächst temporär und muss für ein dauerhaftes Ergebnis exportiert werden.
- CRS, Datenqualität und räumliche Genauigkeit bestimmen, wie verlässlich das Ergebnis interpretiert werden kann.

## Weiterführende Informationen

- [QGIS-Dokumentation: Nach Position selektieren](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorselection.html)
- [QGIS-Dokumentation: Geometrieattribute hinzufügen](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html)
- [QGIS-Dokumentation: Eigenschaften von Vektorlayern](https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/vector_properties.html)
