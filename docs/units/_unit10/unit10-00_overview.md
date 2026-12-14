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

In Unit 09 haben wir Messungen am [Firmaneiplatz]({{ '/unit09/unit09-00_overview.html' | relative_url }}) verortet. Ein Koordinatenreferenzsystem (CRS) gibt an, wo ein Zahlenpaar liegt. Jetzt wollen wir wissen, **wie die Lahn durch das Marburger Gelände verläuft**. Welche Informationen brauchen wir dafür?

Zum Einstieg betrachten wir die zusammengefassten Ergebnisse des JiTT zu Unit 09. Welche Fragen zu Koordinaten und Projektionen sind noch offen?

<!-- Introtext: Allgemeine Einleitung zum Thema im neuen Lernabschnitt und Verbindung zum vorangegangenen Thema. Worum geht es, welche Inhalte werden bearbeitet und warum sind diese wichtig? -->

## Einführung in Lernabschnitt 10

Der Messort am Firmaneiplatz lässt sich als **Punkt** darstellen. Für den Verlauf der Lahn brauchen wir eine **Linie**. Um die Geländehöhe entlang des Flusses und in seiner Umgebung zu zeigen, verwenden wir ein **Raster** aus Zellen mit Höhenwerten. Jede Darstellung hält andere Informationen fest.

Wir kombinieren die Gewässerlinien und das Höhenraster in **QGIS**, einem freien Geoinformationssystem. Dort heißen die beiden Kartenebenen *Layer*. Am Ende öffnen Sie Ihr eigenes Projekt nach einem Neustart von QGIS. Wenn Sie die Linien ausblenden, bleibt das Gelände sichtbar. Beim erneuten Einblenden erscheinen die Linien wieder.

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

Die [Kurzcheckliste für Unit 10]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit10) begleitet Sie beim Arbeiten am eigenen Rechner.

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

Nach dem Rückblick und der Modellwahl arbeiten Sie in zwei Schritten an Ihrem Projekt.

1. **Die Karte aufbauen.** Laden Sie die Gewässerlinien und das digitale Geländemodell (DGM). Prüfen Sie die Reihenfolge der Layer, indem Sie die Linien aus- und wieder einblenden.
2. **Die Karte prüfen und sichern.** Finden Sie zu einer selbst gewählten Linie die passende Tabellenzeile. Dokumentieren Sie die Eigenschaften beider Layer und das Ergebnis des Öffnungstests.

Im Plenum vergleichen wir die Ergebnisse und ergänzen die Karte in einer gemeinsamen Vorführung um Schutzgebiete aus einem Webdienst. Die Einrichtung des Dienstes am eigenen Gerät ist freiwillig.

### Schwerpunkt und Umfang

* **Datenmodell:** An [fünf Beispielen](unit10-01_datenmodelle.html#kurze-übung) sehen Sie, welches Modell die für eine Frage benötigte Information liefert.
* **Lokales Projekt:** Die [Schrittfolge zum Nacharbeiten](unit10-02_qgigs.html#praktische-übung) führt zu `unit10_einstieg.qgz`. Beim erneuten Öffnen sollen die Gewässerlinien über dem digitalen Geländemodell (DGM) sichtbar sein.
* **Webdienst:** Die [WMS-Demonstration](unit10-03_datenquellen.html#einen-wms-in-qgis-einbinden) verwendet die Naturschutzgebietskarte des Landes Hessen. Sie können die Verbindung auf Ihrem Gerät freiwillig nachvollziehen. Das Übungspaket enthält auch ein gespeichertes Kartenbild.

Zur Nachbereitung zwischen den Terminen beantworten Sie die [JiTT-Fragen zu Unit 10](unit10-04_assignment.html). Eine eigene Geoportalsuche und weitere Ladewege sind freiwillige Vertiefungen.

## Exit-Ticket

**Was müssen Sie weitergeben, damit eine andere Person Ihre Karte öffnen kann?**

Die Projektdatei `unit10_einstieg.qgz` hält fest, welche Layer QGIS anzeigen soll, in welcher Reihenfolge und in welchem Ausschnitt. Die Gewässergeometrien liegen in `data_raw/marburg_basis.gpkg`, die Höhenwerte in `data_raw/dgm_marburg_10m.tif`. Geben Sie den vollständigen Ordner `marburg_geodaten` weiter. Bei [relativen Datenpfaden](unit10-02_qgigs.html#projekt-layer-und-datendatei) findet QGIS beide Dateien auch am neuen Speicherort, solange die Ordnerstruktur erhalten bleibt. Bewahren Sie den Ordner mit Ihren Notizen auf. Nach der Winterpause arbeiten Sie in Unit 11 darin weiter.

<a id="transfer-für-lehramtsstudierende"></a>

## Gemeinsam Datenmodelle auswählen

Um zu entscheiden, ob ein Fundort **innerhalb** eines Schutzgebiets liegt, brauchen wir dessen Fläche samt Grenze. Ein Polygon hält beides fest. Eine Linie kann den Grenzverlauf beschreiben. Für die Frage nach der Geländehöhe im Gebiet brauchen wir Höhenwerte an vielen Stellen. Ein Höhenraster speichert diese Werte Zelle für Zelle.

## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit10.pdf" title="Folien zu Unit 10" %}
