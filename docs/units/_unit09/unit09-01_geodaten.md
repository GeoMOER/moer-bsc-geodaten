---
title: Was sind Geodaten?
published: true
toc: true
header:
  image: assets/images/unit09/DataSwamp_Stage09.png
  image_description: "Gezeichnetes Gewässer zwischen zwei Ufern. Auf dem Wasser treiben verschiedene Dateisymbole."
  caption: "Vom Datensumpf zum Datensee."
---

<!-- Introtext: Verbindung zu den zuvor behandelten Tabellen und Dateien herstellen. -->

## Daten mit Raumbezug

In den bisherigen Lerneinheiten haben wir Daten vor allem als Einträge in Tabellen kennengelernt. Eine Tabelle kann beispielsweise den Namen einer Messstation, das Datum einer Messung und die gemessene Temperatur enthalten. Für viele geographische Fragestellungen benötigen wir jedoch noch eine weitere Information: **Wo wurde die Temperatur gemessen?**

Enthalten Daten einen Bezug zu einem Ort oder einem räumlichen Objekt, sprechen wir von **Geodaten**. Dieser Raumbezug ermöglicht es uns, die Daten auf einer Karte darzustellen und räumliche Fragen zu beantworten.

Das Beispiel aus der Sitzung ist die Temperaturreihe am Firmaneiplatz. Der Stationsname verknüpft die Messungen mit den Koordinaten dieses einen Standorts. Sie finden die Originalzeilen und die Karte in der [Einführung zu Unit 09](unit09-00_overview.html#einführung-in-lernabschnitt-09). Die folgende Skizze zeigt das Prinzip an drei vereinfachten Beobachtungen.

> **Merksatz:** Geodaten sind Daten, die Informationen über die Lage, Form oder räumliche Ausdehnung von Objekten und Phänomenen enthalten.

[![Dieselben drei Temperaturmessungen vor und nach dem Ergänzen von Breiten- und Längengrad. ID, Datum und Temperatur bleiben gleich.]({{ '/assets/images/unit09/raumbezug.svg' | relative_url }})]({{ '/assets/images/unit09/raumbezug.svg' | relative_url }})

## Wodurch erhalten Daten einen Raumbezug?

Der Raumbezug kann auf unterschiedliche Weise beschrieben werden. Häufig geschieht dies durch:

* **Koordinaten**, zum Beispiel Längen- und Breitengrad einer Wetterstation,
* **Adressen**, zum Beispiel die Anschrift eines Gebäudes,
* **Gebietsnamen oder Kennziffern**, zum Beispiel der Name oder Gemeindeschlüssel eines Landkreises,
* **Geometrien**, welche die Lage und Form eines Objektes als Punkt, Linie oder Fläche beschreiben,
* **Rasterzellen**, die jeweils einen bestimmten Ausschnitt der Erdoberfläche repräsentieren.

Nicht jede Ortsangabe ist gleich genau. Die Angabe „Deutschland“ beschreibt zwar einen Raumbezug, aber keine genaue Position innerhalb Deutschlands. Eine Koordinate kann dagegen einen sehr konkreten Ort angeben. Welche räumliche Genauigkeit benötigt wird, hängt immer von der jeweiligen Fragestellung ab.

| Information | möglicher Raumbezug | mögliche Frage |
|---|---|---|
| Temperaturmessung | Koordinaten einer Wetterstation | Wo wurde die Temperatur gemessen? |
| Einwohnerzahl | Gemeinde | In welchen Gemeinden leben besonders viele Menschen? |
| Artenbeobachtung | Fundort als Koordinate | Wo wurde die Art beobachtet? |
| Straßenname | Verlauf als Linie | Wo verläuft die Straße? |
| Höhenwert | Zelle eines Höhenrasters | Wie hoch liegt dieser Ort? |

## Lage und Eigenschaften

Geodaten verbinden in der Regel zwei Arten von Informationen:

1. **räumliche Informationen** beschreiben, wo sich etwas befindet oder welche Form es besitzt,
2. **Sachdaten** beschreiben die Eigenschaften dieses Ortes oder Objektes.

Am Firmaneiplatz beschreiben die Stationskoordinaten die Lage. Stationsname, Höhe und Temperatur sind Sachdaten. In einem Geoinformationssystem können wir beide Informationsarten verknüpfen. Die folgende Beispieltabelle zeigt zusätzlich, wie sich Messwerte zweier Standorte unterscheiden lassen.

| station_id | name | temperatur | breite | länge |
|---|---|---:|---:|---:|
| 001 | Marburg-Cappel | 18,4 | 50,78 | 8,77 |
| 002 | Marburg-Marbach | 17,9 | 50,82 | 8,73 |

In dieser vereinfachten Tabelle enthalten die Spalten `breite` und `länge` den Raumbezug. Die übrigen Spalten beschreiben Eigenschaften der Messstationen und ihrer Messungen. Aus den Koordinaten können die Tabellenzeilen als Punkte auf einer Karte dargestellt werden.

> **Wichtig:** Eine Karte zeigt nicht nur, **was** gemessen oder beobachtet wurde, sondern auch, **wo** dies geschehen ist.

Die Werte sind didaktisch vereinfachte Beispieldaten. Sie beschreiben keine reale Messreihe.

## Geodaten beschreiben nicht die Realität selbst

Geodaten sind vereinfachte **Modelle der Wirklichkeit**. Welche Informationen aufgenommen und wie räumliche Objekte dargestellt werden, hängt von der Fragestellung und vom Maßstab ab.

Eine Stadt kann beispielsweise:

* auf einer Deutschlandkarte als **Punkt**,
* auf einer detaillierten Karte als **Fläche** oder
* in einem Satellitenbild durch viele **Rasterzellen**

dargestellt werden. Keine dieser Darstellungen ist grundsätzlich richtig oder falsch. Sie eignen sich lediglich für unterschiedliche Zwecke.

[![Derselbe Ausschnitt einer fiktiven Stadt als Punkt, als Umriss der bebauten Fläche und als Raster. Am Rand der Bebauung folgen die eingefärbten Zellen dem Umriss nur ungefähr.]({{ '/assets/images/unit09/stadt-punkt-flaeche-raster.svg' | relative_url }})]({{ '/assets/images/unit09/stadt-punkt-flaeche-raster.svg' | relative_url }})

*Alle drei Bilder zeigen denselben Ausschnitt einer fiktiven Stadt. Im vereinfachten Raster ist eine Zelle grün, wenn ihre Mitte innerhalb der bebauten Fläche liegt. Vergleichen Sie den schrägen Rand der Fläche mit den Stufen im Raster.*

Auch die Grenze eines Waldes oder eines Stadtgebietes ist nicht immer so eindeutig, wie eine scharfe Linie auf einer Karte vermuten lässt. Geodaten enthalten daher immer Entscheidungen, Vereinfachungen und Unsicherheiten.

## Absolute und relative Lage

Die Lage eines Ortes kann auf zwei grundlegend verschiedene Arten beschrieben werden:

* Die **absolute Lage** wird durch ein festgelegtes räumliches Bezugssystem angegeben, zum Beispiel durch geographische Koordinaten.
* Die **relative Lage** beschreibt einen Ort im Verhältnis zu anderen Orten, zum Beispiel „nördlich des Hauptbahnhofs“ oder „fünf Kilometer von Marburg entfernt“.

[![Die Beispielstation Marburg-Marbach liegt bei 50,82° N und 8,73° O. Ein Pfeil führt von Marburg-Cappel bei 50,78° N und 8,77° O nach Nordwesten zur Station Marburg-Marbach.]({{ '/assets/images/unit09/wetterstationen-lage.svg' | relative_url }})]({{ '/assets/images/unit09/wetterstationen-lage.svg' | relative_url }})

*Die Koordinaten aus der Stationstabelle geben die absolute Lage an. Die Gradangaben beziehen sich hier auf das weltweit verwendete Koordinatenreferenzsystem WGS 84. Die relative Lage hängt vom Ausgangspunkt ab. Von Cappel aus liegt Marbach nordwestlich, von Marbach aus liegt Cappel südöstlich.*

Für die digitale Verarbeitung von Geodaten benötigen wir meist eine eindeutig definierte absolute Lage. Relative Lagebeziehungen bleiben dennoch wichtig, denn viele geographische Fragen betreffen Entfernungen, Nachbarschaften oder räumliche Überschneidungen.

## Räumliche Ausdehnung und Maßstab

Geodaten beziehen sich immer auf einen bestimmten räumlichen Ausschnitt. Dieser kann sehr klein oder sehr groß sein:

* ein einzelnes Gebäude,
* das Stadtgebiet von Marburg,
* das Bundesland Hessen,
* ganz Deutschland oder
* die gesamte Erde.

Die **räumliche Ausdehnung** beschreibt den Bereich, den ein Datensatz abdeckt. Der **Maßstab** beziehungsweise der betrachtete Detailgrad beeinflusst, welche Objekte sinnvoll dargestellt werden können. Auf einer Weltkarte erscheint Marburg höchstens als Punkt. Auf einem Stadtplan können dagegen einzelne Straßen und Gebäude sichtbar sein.

Bei der Auswahl von Geodaten sollten wir deshalb immer prüfen:

* Decken die Daten mein Untersuchungsgebiet ab?
* Sind sie für meine Fragestellung räumlich detailliert genug?
* Passen Lagegenauigkeit und Maßstab zu den übrigen Daten?

## Warum sind Geodaten besonders?

Mit gewöhnlichen Tabellen können wir Werte sortieren, filtern und vergleichen. Durch den Raumbezug kommen zusätzliche Fragen hinzu:

* Wo befinden sich Beobachtungen oder Objekte?
* Wie weit sind zwei Orte voneinander entfernt?
* Welche Objekte grenzen aneinander?
* Welche Punkte liegen innerhalb eines Gebietes?
* Wie verändert sich eine Eigenschaft im Raum?

Damit solche Fragen zuverlässig beantwortet werden können, müssen Lageinformationen eindeutig beschrieben sein. In den nächsten Unterseiten beschäftigen wir uns deshalb mit **Koordinaten**, **Koordinatenreferenzsystemen** und **Kartenprojektionen**.

## Vier Beispiele für Raumbezug
{: id="kurze-übung"}

| Fall aus der Folienübung | Was lässt sich auf einer Karte zeigen? |
|---|---|
| **A · Namen und Einwohnerzahlen hessischer Gemeinden** | Die Namen stellen einen indirekten Raumbezug her. Für eine Flächenkarte müssen wir jeden Namen der richtigen Gemeinde und ihrem Gebietsumriss zuordnen. |
| **B · Temperaturmesswert mit Datum, ohne Messort** | Wert und Datum geben an, was und wann gemessen wurde. Um die Messung zu verorten, fehlt der Messort. |
| **C · Smartphone-Foto mit GPS-Koordinaten** | Die GPS-Koordinaten geben den Aufnahmeort an. Sind Koordinaten und Bezugssystem bekannt, können wir diesen Ort als Punkt zeigen. Das fotografierte Objekt kann an einer anderen Stelle liegen. |
| **D · Pflanzenfund „in der Nähe von Marburg“** | Die Angabe stellt einen ungefähren Raumbezug her. Um die einzelne Pflanze wiederzufinden, brauchen wir eine genauere Beschreibung oder Koordinaten. |

Auch ohne Koordinaten können Daten einen Raumbezug haben. Ob die Ortsangabe ausreicht, hängt davon ab, welche Frage die Karte beantworten soll.

## Zusammenfassung

* Geodaten verbinden Sachdaten mit einem räumlichen Bezug.
* Der Raumbezug kann unter anderem durch Koordinaten, Adressen, Gebiete, Geometrien oder Rasterzellen beschrieben werden.
* Geodaten sind vereinfachte Modelle der Realität und werden passend zu einer Fragestellung erstellt.
* Räumliche Ausdehnung, Maßstab und Lagegenauigkeit bestimmen, wofür ein Datensatz geeignet ist.
* Für die gemeinsame Verarbeitung verschiedener Geodaten muss ihre räumliche Referenz eindeutig bekannt sein.
