---
title: Vektordaten aus Geoportalen
published: true
toc: true
header:
  image: assets/images/unit12/DataSwamp_Stage12.png
  image_description: "Flusslandschaft mit Schutzgebietsfläche und Beobachtungspunkten innerhalb und außerhalb des Gebietes"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick

Auf der vorherigen Seite haben wir das **Vektormodell** kennengelernt. Darin werden räumliche Objekte als Punkte, Linien oder Polygone dargestellt. Jedes Objekt kann zusätzlich Eigenschaften in einer Attributtabelle besitzen.

Nun benötigen wir geeignete Linien- und Polygondaten für unsere Fragestellung:

> **Welche Nachweise und Gewässer schneiden die ausgewählten FFH-Gebiete?**

Solche Daten finden wir häufig in **Geoportalen** von Behörden und anderen öffentlichen Einrichtungen.

## Was ist ein Geoportal?

Ein Geoportal ist ein zentraler Zugang zu räumlichen Daten, Karten und Geodatendiensten. Es kann verschiedene Funktionen miteinander verbinden:

- nach Geodatensätzen suchen,
- Metadaten zu einem Datensatz anzeigen,
- Daten in einer Kartenansicht betrachten,
- Geodatendienste bereitstellen,
- Daten zum Download anbieten.

Ein Eintrag im Geoportal ist jedoch noch nicht automatisch ein für unsere Analyse geeigneter Datensatz. Deshalb prüfen wir immer, **was genau angeboten wird**.

## Kartenansicht, Dienst oder Download?

Geoportale können dieselben Geodaten auf unterschiedliche Weise bereitstellen.

| Angebot | Was erhalten wir? | Wofür ist es geeignet? |
|---|---|---|
| Kartenansicht | eine Darstellung im Browser | Daten entdecken und räumlich einordnen |
| WMS | ein vom Server erzeugtes Kartenbild | Hintergrundkarte und Visualisierung |
| WFS | einzelne Vektorobjekte mit Geometrien und Attributen | Abfragen und Analysen in QGIS |
| Download | eine lokale Datendatei, zum Beispiel GeoPackage, GeoJSON oder Shapefile | reproduzierbares und teilweise auch offline mögliches Arbeiten |

Ein **WMS** sieht in QGIS wie ein Layer aus, besteht für uns aber zunächst nur aus einem Kartenbild. Einzelne Schutzgebiete oder Gewässer lassen sich daraus normalerweise nicht als Vektorobjekte auswählen.

Ein **WFS** überträgt dagegen Features: Wir erhalten Geometrien und Attribute und können diese untersuchen, filtern und räumlich auswählen.

> Für die Übungen dieser Unit benötigen wir **Vektordaten**, also einen Download oder einen geeigneten Feature-Dienst – nicht nur ein Kartenbild.

Der [Bildvergleich WMS und WFS aus Unit 10]({{ '/unit10/unit10-03_datenquellen.html#wfs-vektorobjekte-als-dienst' | relative_url }}) zeigt denselben Inhalt einmal als Kartenbild und einmal als Features mit Attributen.

## Geeignete Daten suchen

Eine gute Suche beginnt nicht beim Dateiformat, sondern bei der benötigten Information. Für unser Beispiel suchen wir:

1. **Schutzgebiete** als Polygone,
2. **Gewässer** als Linien,
3. einen passenden räumlichen Ausschnitt, zum Beispiel Marburg oder Hessen.

Hilfreiche Suchbegriffe sind Kombinationen aus Thema, Gebiet und Datentyp:

- `Naturschutzgebiete Hessen Geodaten`
- `Fließgewässer Hessen WFS`
- `Gewässernetz Marburg Download`

Mögliche Ausgangspunkte sind beispielsweise:

- das [Geoportal Hessen](https://www.geoportal.hessen.de/),
- die Karten und Geodaten des [Bundesamtes für Naturschutz](https://www.bfn.de/thema/karten-und-daten),
- weitere kommunale oder thematische Geoportale.

## Metadaten lesen

Bevor wir einen Datensatz verwenden, lesen wir seine **Metadaten**. Sie beschreiben, woher die Daten stammen, welchen Inhalt sie besitzen und unter welchen Bedingungen wir sie verwenden dürfen.

Mindestens diese Angaben sollten wir festhalten:

| Merkmal | Leitfrage |
|---|---|
| Titel | Wie heißt der Datensatz genau? |
| Herausgeber | Wer hat die Daten erstellt oder veröffentlicht? |
| Inhalt | Welche Objekte und Attribute sind enthalten? |
| Geometrietyp | Handelt es sich um Punkte, Linien oder Polygone? |
| räumliche Abdeckung | Für welches Gebiet liegen Daten vor? |
| Aktualität | Auf welchen Stand beziehen sich die Daten? |
| Maßstab oder Genauigkeit | Für welche räumliche Detailstufe wurden sie erstellt? |
| Koordinatenreferenzsystem | In welchem CRS liegen die Daten vor? |
| Zugang | Gibt es Download, WFS oder nur WMS? |
| Lizenz | Dürfen wir die Daten bearbeiten und weitergeben? |
| Quellenangabe | Wie soll der Datensatz zitiert werden? |

Fehlt eine wichtige Angabe, ist das ebenfalls eine Information: Wir können die Eignung des Datensatzes dann nur eingeschränkt beurteilen.

## Zwei Datensätze für unser Beispiel

Für die Auswahl brauchen wir zwei amtliche Quellen. Die lokalen Ausschnitte sind bereits im [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) enthalten.

| Merkmal | Schutzgebiete | Gewässer |
|---|---|---|
| Titel | Schutzgebiete Hessen: NSG und FFH | Gewässernetz 1:25.000 |
| Herausgeber | HMLU; Bereitstellung HLNUG | HLNUG |
| Geometrietyp | Polygon | Linie |
| räumliche Auswahl | Features, die das 20-km-Rechteck um Marburg schneiden | Features, die dasselbe Rechteck schneiden |
| Abrufstand | 08.09.2026 | 08.09.2026 |
| CRS | EPSG:25832 | EPSG:25832 |
| lokale Datei | `data_raw/marburg_basis.gpkg`, Layer `schutzgebiete` | dieselbe Datei, Layer `gewaesser` |
| Umfang | 22 Features: 12 NSG, 10 FFH | 412 Linienfeatures |
| Nutzungsangaben | kostenfreie Nutzung mit Quellenvermerk; Bedingungen in `documentation/quellen.txt` | CC BY 4.0; Quellenvermerk in `documentation/quellen.txt` |
| Quelle | [HLNUG Naturschutz](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz) | [HLNUG Wasser](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/wasser) |

Die Originalgeometrien bleiben vollständig erhalten und können über das Rechteck hinausreichen. Das Abrufdatum beschreibt den Snapshot, nicht das fachliche Erfassungsdatum. Die Attribute wurden für die Lehre ausgewählt und einheitlich benannt.

## Download oder Webdienst?

Beide Zugangswege können sinnvoll sein.

### Download

Ein Download eignet sich besonders, wenn wir:

- mit einem klar definierten Datenstand arbeiten möchten,
- die Übung ohne dauerhafte Internetverbindung durchführen wollen,
- die Eingabedaten unverändert archivieren möchten,
- einen kleinen oder bereits zugeschnittenen Datensatz benötigen.

### WFS

Ein WFS eignet sich besonders, wenn wir:

- auf einen aktuellen Datenbestand zugreifen möchten,
- nur einen bestimmten räumlichen Ausschnitt benötigen,
- Features und Attribute direkt in QGIS laden möchten.

Webdienste können sich verändern oder zeitweise nicht erreichbar sein. Für eine Lehrveranstaltung ist deshalb eine vorbereitete lokale Kopie hilfreich.

## Dateien richtig ablegen

Legen Sie heruntergeladene Originaldaten getrennt von später erzeugten Ergebnissen ab:

```text
marburg_geodaten/
  data_raw/
  data_output/
  documentation/
```

- **`data_raw/`** enthält unveränderte Downloads.
- **`data_output/`** enthält bearbeitete oder ausgewählte Daten.
- **`documentation/`** enthält Metadaten, Quellenangaben und Notizen.

Wenn ein Shapefile als ZIP-Archiv bereitgestellt wird, gehören mehrere Dateien zusammen. Benennen oder verschieben Sie deshalb nicht nur die Datei mit der Endung `.shp`. Speichern Sie die zusammengehörenden Bestandteile gemeinsam oder überführen Sie den Datensatz später in ein GeoPackage.

## Daten vor der Analyse prüfen

Nach dem Download oder Einbinden kontrollieren wir in QGIS:

1. Wird der Layer ohne Fehlermeldung geladen?
2. Besitzt er den erwarteten Geometrietyp?
3. Liegt er im erwarteten Gebiet?
4. Sind CRS und räumliche Ausdehnung plausibel?
5. Enthält die Attributtabelle verständliche Felder?
6. Sind Datenstand, Lizenz und Quelle dokumentiert?

Erst danach verwenden wir den Datensatz für eine räumliche Auswertung.

<a id="übung-einen-datensatz-beurteilen"></a>

## Am Marburger Beispiel

Der WMS aus Unit 10 liefert ein Kartenbild. Für die Auswahl nach der Gebietskategorie benötigen Sie zugängliche Attribute und für den Lagevergleich Polygongeometrien. Beides finden Sie im vorbereiteten GeoPackage. Auch ein geeigneter WFS kann solche Objekte liefern. Den Datenstand und die Bedingungen für die Nutzung prüfen Sie separat.

## Zusammenfassung

- Geoportale helfen uns, Geodaten und ihre Metadaten zu finden.
- Eine Kartenansicht oder ein WMS ist nicht dasselbe wie ein analysierbarer Vektordatensatz.
- Für Vektoranalysen benötigen wir Features aus einem Download oder Feature-Dienst.
- Metadaten sind notwendig, um Inhalt, Qualität, Aktualität und Nutzbarkeit zu beurteilen.
- Originaldaten, Ergebnisse und Dokumentation werden getrennt abgelegt.

## Weiterführende Informationen

- [Geoportal Hessen](https://www.geoportal.hessen.de/)
- [Suche im Geoportal Hessen](https://www.geoportal.hessen.de/search/)
- [Karten und Daten des Bundesamtes für Naturschutz](https://www.bfn.de/thema/karten-und-daten)
- [QGIS-Dokumentation: Vektorlayer erstellen und verwalten](https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/create_layers.html)
