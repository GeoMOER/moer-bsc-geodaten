---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit09/DataSwamp_Stage09.png
  image_description: "Gezeichnetes Gewässer zwischen zwei Ufern. Auf dem Wasser treiben verschiedene Dateisymbole."
  caption: "Vom Datensumpf zum Datensee."
---

<!-- Rückblick: Welche Themeninhalte wurden in der letzten Kurssitzung bearbeitet? Sind Fragen zur letzten Kurssitzung offen geblieben? -->

## Rückblick & Fragen

In Unit 08 stand beim Zählen von Tropennächten der Wert `−999` für eine fehlende Temperaturmessung. Erst mit dieser Information konnte das Programm den Wert richtig behandeln. Auch bei einer Ortsangabe müssen wir wissen, was die Zahlen bedeuten. Die Kursfolien zeigen die Ergebnisse des JiTT zu Unit 08. Auf die Frage zur Reihenfolge der Warnregeln folgt die begründete Musterlösung. [JiTT-Rückblick auf den Folien 2–4]({{ '/assets/pdfs/Geodaten_Slides_Unit09.pdf' | relative_url }}#page=2)

## Einführung in Lernabschnitt 09

Im Marburger Sensorprojekt haben Sie mit Temperaturen der **Station Firmaneiplatz** gearbeitet. In Unit 03 haben Sie die Breitenangabe `50°48'51.43"N` zerlegt. Wir verwenden am Anfang der Sitzung wieder Grad (°), Bogenminuten (′) und Bogensekunden (″). Die beiden Winkel ordnen jeder Temperaturmessung denselben Ort zu. [Textbearbeitung in Unit 03]({{ '/unit03/unit03-02_Textbearbeitung.html' | relative_url }})

| Zeitpunkt | Temperatur | Station | Breite (WGS 84) | Länge (WGS 84) |
|---|---:|---|---:|---:|
| 09.07.2026, 02:00 | 23,65 °C | Firmaneiplatz | 50° 48′ 51,43″ N | 8° 46′ 19,85″ O |
| 10.07.2026, 02:00 | 22,98 °C | Firmaneiplatz | 50° 48′ 51,43″ N | 8° 46′ 19,85″ O |
| 11.07.2026, 02:00 | 24,57 °C | Firmaneiplatz | 50° 48′ 51,43″ N | 8° 46′ 19,85″ O |
| 12.07.2026, 02:00 | 25,43 °C | Firmaneiplatz | 50° 48′ 51,43″ N | 8° 46′ 19,85″ O |

Die Messwerte stammen aus der Rohdatei `Firmaneiplatz_Temperatur_20260916_v1.csv`. Die Koordinaten und die Höhe von 187 m ü. NN stammen aus dem Stationsverzeichnis des Sensorprojekts (Nr. 24, Deutschhausstraße 10).

Durch den Bezug zur Station werden die Temperaturmessungen zu **Geodaten**. Die erste Koordinate bezeichnet die nördliche Breite, die zweite die östliche Länge. Das **Koordinatenreferenzsystem (CRS)** legt fest, wie diese Zahlen einer Position auf der Erde entsprechen. Im Stationsverzeichnis ist dafür **WGS 84** angegeben. [Dokumentierten Stationspunkt auf OpenStreetMap ansehen](https://www.openstreetmap.org/?mlat=50.814287&mlon=8.772181#map=17/50.814287/8.772181).

Die beiden Winkel sind auf Hundertstel-Bogensekunden angegeben. Der vergrößerte Ausschnitt in den Folien zeigt den Rundungsbereich von etwa **31 cm Nord–Süd und 20 cm Ost–West**. Wie genau der Stationsstandort ursprünglich bestimmt wurde, geht aus dem Stationsverzeichnis nicht hervor. [Karte und Ausschnitt in den Kursfolien]({{ '/assets/pdfs/Geodaten_Slides_Unit09.pdf' | relative_url }}#page=10)

In diesem Lernabschnitt untersuchen wir, wie wir solche Ortsangaben lesen und prüfen. Anschließend betrachten wir, was mit Flächen und Formen geschieht, wenn wir die gekrümmte Erdoberfläche auf einer ebenen Karte darstellen.

<a href="{{ '/assets/images/unit09/Overview_Unit09.png' | relative_url }}" 
   data-lightbox="Fahrplan Abschnitt 09" 
   title="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 09">
  <img src="{{ '/assets/images/unit09/Overview_Unit09.png' | relative_url }}" alt="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 09" width="800px">
</a>

<!-- Aktuelle Lerneinheit: Welcher konkrete Inhalt erwartet die Studierenden? -->

## In dieser Lerneinheit ...

In dieser Lerneinheit beschäftigen wir uns mit drei grundlegenden Fragen:

1. **Was sind Geodaten?**  
   Wir betrachten, wodurch Daten einen räumlichen Bezug erhalten und welche besonderen Eigenschaften sich daraus ergeben.

2. **Wie werden Orte durch Koordinaten beschrieben?**  
   Wir lernen geographische Koordinaten kennen und üben, Längen- und Breitengrade zu lesen und richtig zuzuordnen.

3. **Warum gibt es unterschiedliche Koordinatensysteme und Kartenprojektionen?**  
   Wir untersuchen, weshalb die Erde für Karten in eine Ebene übertragen werden muss, welche Verzerrungen dabei entstehen und warum das Koordinatenreferenzsystem eines Datensatzes wichtig ist.

Dabei arbeiten wir mit anschaulichen Beispielen und typischen Problemen aus der Praxis. Im Mittelpunkt steht nicht die Mathematik von Kartenprojektionen, sondern ein sicherer erster Umgang mit räumlich referenzierten Daten.

<!-- Lernziele: Was sollten Studierende am Ende dieser Lerneinheit wissen und anwenden können? -->

## Lernziele

### Verbindliche Kernziele

Am Ende der gemeinsamen Sitzung sind Studierende in der Lage, ...

* den Raumbezug einfacher Datensätze zu erkennen und Geodaten von Daten ohne nutzbaren Raumbezug zu unterscheiden,
* geographische Koordinaten zu lesen und ihre Achsenreihenfolge, Einheit und Wertebereiche auf Plausibilität zu prüfen,
* zu erklären, weshalb Koordinaten nur mit einem bekannten Koordinatenreferenzsystem und einer eindeutigen CRS-Angabe, beispielsweise einem EPSG-Code, zuverlässig nutzbar sind,
* geographische und projizierte Koordinatensysteme grundlegend zu unterscheiden und die unvermeidlichen Verzerrungen von Kartenprojektionen zu erläutern und
* das Zuweisen eines CRS vom Transformieren von Daten zu unterscheiden und typische CRS-Fehler zu erkennen.

### Vertiefung und Nachschlagen

Die ausführlichen Unterseiten ermöglichen außerdem, ...

* verschiedene Formen des Raumbezugs, räumliche Ausdehnung, Maßstab und Lagegenauigkeit genauer zu vergleichen,
* Koordinaten zwischen Dezimalgrad und Grad-Minuten-Sekunden umzurechnen sowie weitere CRS über EPSG-Codes zu recherchieren und
* Projektionen für unterschiedliche räumliche Gebiete und Verwendungszwecke differenzierter zu beurteilen.

<!-- Organisatorisches: Gibt es Formalitäten, welche noch geklärt werden sollten? -->

## Organisatorisches

Für das Prüfprotokoll arbeiten Sie zu zweit und brauchen Papier und Stift. Für die anschließende Kartenrecherche in Einzelarbeit benötigen Sie einen Browser und eine Möglichkeit, Ihre Ergebnisse zu notieren. Die praktische Arbeit mit QGIS beginnt in Unit 10.

Für die [Entfernungsmessung zwischen Firmaneiplatz und Neuhöfe](unit09-03_projektionen.html#stationsabstand-firmaneiplatz-neuhöfe) wählen Sie selbst zwei Koordinatensysteme aus. Prüfen Sie mit der [ArcGIS-Übersicht „Unterstützte Kartenprojektionen“](https://doc.esri.com/de/arcgis-pro/latest/help/mapping/properties/list-of-supported-map-projections.html), wie sich die jeweiligen Projektionen auf die Messung auswirken.

Zur freiwilligen Vertiefung können Sie auf [EPSG.io](https://epsg.io/){:target="_blank"} Einsatzgebiet und Einheit eines Koordinatensystems nachschlagen oder einen öffentlich bekannten Ort in [OpenStreetMap](https://www.openstreetmap.org/){:target="_blank"} suchen. Ein Dienst kann die Webkarte in einem anderen Koordinatenreferenzsystem darstellen als dem, in dem er die Position eines ausgewählten Ortes ausgibt.

## Ablauf der Sitzung

Nach dem Rückblick auf Unit 08 beginnen wir mit den Temperaturdaten am Firmaneiplatz. Wir lesen Breite und Länge, sehen auf zwei Karten die Folgen eines Achsentauschs und rechnen die Winkel in Dezimalgrad um. Danach prüfen wir die Folgen der Rundung und die Plausibilität von fünf Ortsangaben. Beim Vergleich von Weltkarten und beim Stationsabstand Firmaneiplatz–Neuhöfe entscheiden wir, welche Projektion zur jeweiligen Frage passt. Zum Schluss verfolgen wir an demselben Punkt, was sich beim Zuweisen und beim Transformieren ändert.

### Schwerpunkt und Umfang

* **Raumbezug erkennen:** Die [vier Fälle aus der Sitzung](unit09-01_geodaten.html#kurze-übung) zeigen, wie unterschiedlich genau eine Ortsangabe sein kann.
* **Koordinaten lesen und prüfen:** Am Firmaneiplatz verfolgen Sie [Umrechnung und Rundung](unit09-02_koordinaten.html#dezimalgrad-und-grad-minuten-sekunden). An [fünf Zahlenpaaren](unit09-02_koordinaten.html#2-daten-prüfen) prüfen Sie Winkelgrenzen, erwartete Lage und mögliche Datenfehler.
* **CRS passend zur Frage auswählen:** Der [Vergleich von Afrika und Grönland](unit09-03_projektionen.html#3-projektionen-vergleichen) zeigt Flächenverzerrungen. Am [Stationsabstand](unit09-03_projektionen.html#stationsabstand-firmaneiplatz-neuhöfe) prüfen Sie, wie die Projektion eine Entfernungsangabe beeinflusst.

Eine eigene Ortsrecherche, das Nachschlagen zusätzlicher CRS und weitere Umrechnungen sind freiwillige Vertiefungen. Zwischen den Terminen beantworten Sie die [JiTT-Fragen zu Unit 09](unit09-04_assignment.html). Weitere Aufgaben aus der Sitzung müssen Sie zu Hause nicht nachholen.


## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit09.pdf" %}
