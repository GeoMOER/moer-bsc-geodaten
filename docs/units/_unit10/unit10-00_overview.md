---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit10/DataSwamp_Stage10.png
  image_description: "Luftbildlandschaft mit überlagerten Punkten, Linien, Polygonflächen und Rasterzellen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

<!-- Rückblick: Welche Themeninhalte wurden in der letzten Kurssitzung bearbeitet? Sind Fragen zur letzten Kurssitzung offen geblieben? -->

## Rückblick & Fragen

In der letzten Kurssitzung haben wir die grundlegenden Eigenschaften von Geodaten kennengelernt. Wir haben untersucht, wie Orte durch Koordinaten beschrieben werden, warum Koordinaten nur gemeinsam mit einem Koordinatenreferenzsystem eindeutig sind und weshalb jede Übertragung der gekrümmten Erdoberfläche auf eine ebene Karte zu Verzerrungen führt.

Zu Beginn besprechen wir die JiTT-Antworten zu Unit 09. An ein bis zwei ausgewählten Verständnisfragen klären wir die wichtigsten offenen Punkte und knüpfen an die vorige Sitzung an.

<!-- Introtext: Allgemeine Einleitung zum Thema im neuen Lernabschnitt und Verbindung zum vorangegangenen Thema. Worum geht es, welche Inhalte werden bearbeitet und warum sind diese wichtig? -->

## Einführung in Lernabschnitt 10

Wir wissen nun, wodurch Daten einen räumlichen Bezug erhalten. Damit ist jedoch noch nicht entschieden, **wie** ein Ausschnitt der Wirklichkeit in einem Geodatensatz dargestellt werden soll. Eine Baumbeobachtung kann als Punkt erfasst werden, eine Straße als Linie und ein Landkreis als Fläche. Höhe oder Temperatur lassen sich dagegen häufig sinnvoll als regelmäßiges Raster beschreiben.

Geodaten sind deshalb keine vollständigen Abbilder der Realität, sondern zweckgebundene **Modelle**. Das gewählte Datenmodell entscheidet, welche Informationen gespeichert werden können und welche räumlichen Fragen sich später beantworten lassen.

In diesem Lernabschnitt lernen wir die beiden grundlegenden Geodatenmodelle **Vektor** und **Raster** kennen. Anschließend beginnen wir praktisch mit **QGIS**, einem freien Geoinformationssystem. Darin können wir Geodaten öffnen, gemeinsam darstellen, untersuchen und später auch bearbeiten und analysieren.

<a href="{{ '/assets/images/unit10/Overview_Unit10.png' | relative_url }}" 
   data-lightbox="Fahrplan Abschnitt 10" 
   title="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 10">
  <img src="{{ '/assets/images/unit10/Overview_Unit10.png' | relative_url }}" alt="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 10" width="800px">
</a>

<!-- Aktuelle Lerneinheit: Welcher konkrete Inhalt erwartet die Studierenden? -->

## In dieser Lerneinheit ...

In dieser Lerneinheit beschäftigen wir uns mit drei grundlegenden Fragen:

1. **Wie wird die räumliche Wirklichkeit zu einem Datenmodell?**  
   Wir unterscheiden Vektor- und Rasterdaten und betrachten, wie Punkte, Linien, Polygone und Rasterzellen unterschiedliche räumliche Phänomene repräsentieren.

2. **Wie lassen sich Geodaten in einem GIS untersuchen?**  
   Wir lernen die wichtigsten Bereiche der QGIS-Oberfläche kennen, öffnen ein Projekt, laden Layer und betrachten deren räumliche und tabellarische Informationen.

3. **Woher kommen Geodaten und wie können sie eingebunden werden?**  
   Wir unterscheiden lokale Dateien von webbasierten Geodatendiensten und vollziehen an einer gemeinsamen Demonstration nach, wie ein Web Map Service, kurz WMS, in QGIS eingebunden wird.

Dabei wechseln sich kurze konzeptionelle Abschnitte und praktische Arbeitsschritte ab. Ziel ist noch keine umfassende Beherrschung von QGIS, sondern ein sicheres Grundverständnis von **Datenmodell, Layer, Karte, Attributen, Projekt und Datenquelle**.

<!-- Lernziele: Was sollten Studierende am Ende dieser Lerneinheit wissen und anwenden können? -->

## Lernziele

### Verbindliche Kernziele

Am Ende der gemeinsamen Sitzung sind Studierende in der Lage, ...

* Vektor und Raster als zweckgebundene Datenmodelle zu unterscheiden und für einfache räumliche Fragen ein passendes Modell beziehungsweise einen passenden Vektorgeometrietyp vorzuschlagen,
* QGIS-Projekt, Layer, Geodatendatei und Datenquelle voneinander zu unterscheiden,
* die zentralen Bereiche der QGIS-Oberfläche zu nutzen, um einen Vektor- und einen Rasterlayer zu laden, ein- und auszublenden sowie Attribute und CRS-Informationen zu prüfen,
* ein QGIS-Projekt mit nachvollziehbarer Ordnerstruktur zu speichern, erneut zu öffnen und die Verfügbarkeit seiner Datenquellen zu kontrollieren und
* lokale Geodatendateien von einem Web Map Service zu unterscheiden und die Einbindung eines vorgegebenen WMS in QGIS nachzuvollziehen.

### Vertiefung und Nachschlagen

Die ausführlichen Unterseiten ermöglichen außerdem, ...

* zu untersuchen, wie Fragestellung und Maßstab die Modellierung derselben räumlichen Wirklichkeit verändern,
* weitere Wege zum Laden und Organisieren von Layern kennenzulernen und
* Geoportale, Downloads und weitere Geodatendienste wie WFS genauer zu vergleichen.

<!-- Organisatorisches: Gibt es Formalitäten, welche noch geklärt werden sollten? -->

## Organisatorisches

Für die erste praktische Sitzung verwenden wir **QGIS 3.44.15 „Solothurn“** und das [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}). Entpacken Sie das ZIP in einen beschreibbaren Ordner. Der Ordner `marburg_geodaten` mit der `README.md` ist Ihr Arbeitsordner. Die README beschreibt den Inhalt des Pakets, wie Sie es aus Unit 07 kennen. Die Quellenangaben finden Sie in `documentation/quellen.md`. Ihre eigenen Arbeitsschritte halten Sie in `documentation/processing_notes.md` fest.

## Ablauf der Sitzung

Nach dem Rückblick auf Unit 09 vergleichen wir Vektor- und Rasterdaten. In QGIS legen wir ein Projekt für Marburg an. Wir laden Gewässer und Geländehöhen, verbinden eine Gewässerlinie mit ihrer Tabellenzeile und prüfen, ob sich die Karte erneut öffnen lässt. Anschließend betrachten wir an einem Web Map Service (WMS), wie ein Kartenbild von einem Server in die Karte gelangt.

### Schwerpunkt und Umfang

* **Datenmodell:** An [fünf Beispielen](unit10-01_datenmodelle.html#kurze-übung) sehen Sie, welches Modell die für eine Frage benötigte Information liefert.
* **Lokales Projekt:** Die [Schrittfolge zum Nacharbeiten](unit10-02_qgigs.html#praktische-übung) führt zu `unit10_einstieg.qgz`. Beim erneuten Öffnen sollen die Gewässerlinien über dem digitalen Geländemodell (DGM) sichtbar sein.
* **Webdienst:** Die [WMS-Demonstration](unit10-03_datenquellen.html#einen-wms-in-qgis-einbinden) verwendet die Naturschutzgebietskarte des Landes Hessen. Sie können die Verbindung auf Ihrem Gerät freiwillig nachvollziehen. Das Übungspaket enthält auch ein gespeichertes Kartenbild.

Zur Nachbereitung zwischen den Terminen beantworten Sie die [JiTT-Fragen zu Unit 10](unit10-04_assignment.html). Eine eigene Geoportalsuche und weitere Ladewege sind freiwillige Vertiefungen.

## Exit-Ticket

Die Projektdatei `unit10_einstieg.qgz` hält fest, welche Layer QGIS anzeigen soll, in welcher Reihenfolge und in welchem Ausschnitt. Die Gewässergeometrien liegen in `data_raw/marburg_basis.gpkg`, die Höhenwerte in `data_raw/dgm_marburg_10m.tif`. Wer das Projekt an einem anderen Rechner öffnen möchte, braucht auch diese Dateien. Bleiben die Ordnerstruktur und die relativen Pfade erhalten, kann QGIS sie dort wiederfinden.

<a id="transfer-für-lehramtsstudierende"></a>

## Gemeinsam Datenmodelle auswählen

Um zu entscheiden, ob ein Fundort **innerhalb** eines Schutzgebiets liegt, brauchen wir dessen Fläche samt Grenze. Ein Polygon hält beides fest. Eine Linie kann den Grenzverlauf beschreiben. Für die Frage nach der Geländehöhe im Gebiet brauchen wir Höhenwerte an vielen Stellen. Ein Höhenraster speichert diese Werte Zelle für Zelle.

## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit10.pdf" %}
