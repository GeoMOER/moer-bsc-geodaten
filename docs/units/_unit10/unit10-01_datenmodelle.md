---
title: Geodatenmodelle
published: true
toc: true
header:
  image: assets/images/unit10/DataSwamp_Stage10.png
  image_description: "Luftbildlandschaft mit überlagerten Punkten, Linien, Polygonflächen und Rasterzellen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

{% include unit10-bildstil.html %}

<!-- Introtext: Von der räumlichen Wirklichkeit zu einer für Computer verarbeitbaren Darstellung. -->

## Von der Wirklichkeit zu Daten

Vier Temperaturmessungen, vier Punkte auf der Karte? Am Firmaneiplatz stammen alle vier Werte von **derselben Station**. Nur der Zeitpunkt und der Messwert wechseln. Hier ist ein Ausschnitt aus der [Tabelle aus Unit 09]({{ '/unit09/unit09-00_overview.html' | relative_url }}).

| Messung um 02:00 Uhr | Temperatur | Station |
|---|---:|---|
| 09.07.2026 | 23,65 °C | Firmaneiplatz |
| 10.07.2026 | 22,98 °C | Firmaneiplatz |
| 11.07.2026 | 24,57 °C | Firmaneiplatz |
| 12.07.2026 | 25,43 °C | Firmaneiplatz |

Ein **Geodatenmodell** legt fest, welche Eigenschaften wir für unsere Fragestellung digital abbilden. Für den Messort genügt ein Punkt. In welcher Richtung die Lahn verläuft, erkennen wir an einer Linie. Für die Geländehöhe in der Umgebung brauchen wir viele Werte, die wir in einem regelmäßigen Gitter speichern können.

[![Marburg mit der Station Firmaneiplatz als rotem Punkt, der Lahn als kräftiger blauer Linie und dem Gelände als Raster. Rechts ist die Höhenzelle der Station mit 183,1 m umrandet.]({{ '/assets/images/unit10/marburg-modelle.svg' | relative_url }})]({{ '/assets/images/unit10/marburg-modelle.svg' | relative_url }})

Links liegt die kräftige blaue Linie der Lahn im hellen Tal. Dunklere Farben kennzeichnen höheres Gelände. Rechts sehen Sie 25 Zellen des Höhenrasters um den Stationspunkt. Jede Zelle steht für 10 × 10 m. Die Zahl in der markierten Zelle ist ein **Geländewert** für diese Fläche. Die Temperaturmessungen bleiben der Station zugeordnet.

*Die Übersicht fasst jeweils 4 × 4 Zellen zusammen. Der vergrößerte Ausschnitt ist insgesamt 50 × 50 m groß. Jede seiner 25 Zellen misst 10 × 10 m. Die Höhen sind auf 0,1 m gerundet. Stationspunkt aus dem Marburger Sensorprojekt.*

*Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG), [Gewässernetz 1:25.000](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/wasser), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Geländehöhen aus dem ATKIS DGM1 von Hessen Geodatenmanagement, [dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0). Ausschnitt und Vereinfachung für den Kurs. [Daten und Bearbeitung]({{ '/material/marburg.html' | relative_url }})*

## Objekte und kontinuierliche Phänomene

Für eine erste Orientierung können wir zwischen **diskreten Objekten** und **kontinuierlichen Phänomenen** unterscheiden.

### Diskrete Objekte

Diskrete Objekte lassen sich als einzelne Einheiten auffassen. Sie besitzen eine Identität und können häufig voneinander abgegrenzt werden.

Beispiele sind:

* ein einzelner Baum,
* eine Messstation,
* eine Straße,
* ein Gebäude oder
* ein Landkreis.

Solche Objekte werden häufig mit dem **Vektormodell** dargestellt.

### Kontinuierliche Phänomene

Kontinuierliche Phänomene besitzen grundsätzlich an jedem Ort innerhalb eines Gebietes einen Wert. Zwischen benachbarten Orten verändern sich diese Werte oft allmählich.

Beispiele sind:

* Höhe,
* Temperatur,
* Niederschlag,
* Bodenfeuchte oder
* die von einem Satellitensensor gemessene Reflexion.

Solche Phänomene werden häufig mit dem **Rastermodell** dargestellt.

Diese Unterscheidung ist eine hilfreiche Orientierung, aber keine unveränderliche Regel. Auch ein kontinuierliches Phänomen kann beispielsweise durch einzelne Messpunkte erfasst werden. Umgekehrt kann ein abgegrenztes Objekt in einem Raster gespeichert sein.

## Das Vektormodell

Das **Vektormodell** beschreibt Lage und Form einzelner Objekte durch Koordinaten. Die grundlegenden Geometrietypen sind **Punkt**, **Linie** und **Polygon**.

Wie viel muss man speichern, um einen Ort, einen Verlauf oder eine Fläche wiederzugeben? Die drei Skizzen verwenden dasselbe Koordinatengitter. Lesen Sie zuerst die waagerechte x-Achse, dann die senkrechte y-Achse ab.

<div class="u10-reihe u10-drei" markdown="1">
<div markdown="1">

### Punkte

<a href="{{ '/assets/images/unit10/vektor-punkt.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/vektor-punkt.svg' | relative_url }}" alt="Ein roter Punkt hat die Koordinaten x gleich 2 und y gleich 3. Gestrichelte Hilfslinien führen zu den Achsen."></a>

Der **Ort** der Messstation ist durch das Koordinatenpaar (2 &#124; 3) festgelegt. Die Größe des Punktsymbols sagt nichts über die Größe der Station aus.

Weitere Beispiele sind Bäume, Fundorte und Haltestellen.

</div>
<div markdown="1">

### Linien

<a href="{{ '/assets/images/unit10/vektor-linie.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/vektor-linie.svg' | relative_url }}" alt="Eine durchgehende blaue Linie verbindet die fünf Stützpunkte in ihrer Reihenfolge."></a>

Wir verbinden fünf Stützpunkte der Reihe nach. Die Linie zeigt den **Verlauf** des Flusses. An ihr lässt sich die Länge des Abschnitts messen.

Weitere Beispiele sind Straßen, Wanderwege und Bahnstrecken.

</div>
<div markdown="1">

### Polygone

<a href="{{ '/assets/images/unit10/vektor-polygon.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/vektor-polygon.svg' | relative_url }}" alt="Fünf Eckpunkte sind zu einem geschlossenen Rand verbunden. Die Fläche im Inneren ist grün gefüllt."></a>

Wir verbinden den letzten Eckpunkt mit dem ersten. Zum Polygon gehören der geschlossene Rand und die **Fläche** des Waldes darin.

Weitere Beispiele sind Seen, Gebäude und Schutzgebiete.

</div>
</div>

Bei der Linie können wir dem Verlauf folgen. Beim Polygon können wir zusätzlich fragen, ob ein Ort innerhalb der Fläche liegt.

## Features und Attribute

Eine Kartenebene mit Vektordaten heißt **Vektorlayer**. Ein einzelnes Objekt darin nennen wir **Feature**. Zu jedem Feature gehören eine **Geometrie** und **Attribute**. Die Geometrie beschreibt, wo das Objekt liegt und welche Form es hat. Die Attribute geben Auskunft über seine Eigenschaften, zum Beispiel den Namen.

In der Tabelle `gewaesser` aus dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) kommt der Name „Lahn“ zweimal vor. Was unterscheidet die beiden Einträge auf der Karte?

{% include unit10-lahn.html %}

Die Kennung im Feld `quell_id` unterscheidet die Abschnitte. In QGIS funktioniert die Auswahl auch in der anderen Richtung. Wenn Sie eine Linie auswählen, können Sie die [zugehörige Zeile anzeigen](unit10-02_qgigs.html#attributtabelle-öffnen). Der Datensatz enthält **412 Gewässerabschnitte**. 272 tragen keinen Namen, aber jeder Abschnitt hat eine eigene Kennung.

> **Verbindung zur Tabellenarbeit:** Vektordaten ergänzen tabellarische Sachdaten um eine räumliche Geometrie.

## Das Rastermodell

Im **Rastermodell** wird der Raum in ein regelmäßiges Gitter aus Zeilen und Spalten aufgeteilt. Jede **Rasterzelle** beziehungsweise jedes **Pixel** repräsentiert einen kleinen räumlichen Ausschnitt und speichert einen Wert.

Im digitalen Geländemodell (DGM) für Marburg gibt die Zahl in einer Zelle die Höhe des Geländes in Metern an. Das Kursraster enthält 2 000 Spalten und 2 000 Zeilen. Bei 10 m Kantenlänge pro Zelle ist der Ausschnitt 20 km breit und 20 km hoch. Wo keine Höhe vorliegt, ist die Zelle als **NoData** gekennzeichnet. Eine solche Lücke bedeutet keine Höhe von null Metern.

Wichtige Eigenschaften eines Rasters sind:

* die Größe der Rasterzellen,
* die räumliche Ausdehnung,
* die Bedeutung und Einheit der Zellwerte und
* die Kennzeichnung fehlender Werte als **NoData**.

Die Zellgröße beeinflusst den räumlichen Detailgrad. Kleine Zellen können feinere Strukturen abbilden, führen aber meist zu größeren Datenmengen. Eine kleine Zellgröße beweist jedoch nicht automatisch eine hohe räumliche oder inhaltliche Genauigkeit.

<!-- Die Eigenschaften von Rasterdaten werden in Unit 13 ausführlich behandelt. -->

## Kontinuierliche und kategoriale Raster

Rasterzellen können unterschiedliche Arten von Werten enthalten:

* **kontinuierliche Raster** enthalten Mess- oder Schätzwerte wie Höhe, Temperatur oder Niederschlag,
* **kategoriale Raster** enthalten Klassen wie Wald, Wasser, Acker oder Siedlung.

Die Rahmen markieren in beiden Gittern dieselbe Zelle in der **zweiten Zeile von oben und dritten Spalte von links**. Was erfahren Sie über diesen Ort?

<div class="u10-reihe">
  <div>
    <strong>Geländehöhe in Metern</strong>
    <a href="{{ '/assets/images/unit10/raster-hoehen.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/raster-hoehen.svg' | relative_url }}" alt="Höhenraster mit vier Zeilen und vier Spalten. Die umrahmte Zelle zeigt 217 Meter, links daneben stehen 211 Meter. Dunklere Zellen liegen höher."></a>
    <p>Die Zelle enthält <b>217 m</b>. Sie liegt 6 m höher als die benachbarte Zelle links.</p>
  </div>
  <div>
    <strong>Landbedeckung</strong>
    <a href="{{ '/assets/images/unit10/raster-klassen.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/raster-klassen.svg' | relative_url }}" alt="Klassifiziertes Raster im gleichen Ausschnitt. Die umrahmte Zelle zeigt A für Acker, links daneben steht W für Wald."></a>
    <p>An derselben Stelle bedeutet <b>A</b> Acker. Die Zelle links gehört zur Klasse Wald. Die Farben unterscheiden die Klassen.</p>
  </div>
</div>

*Beispielwerte aus der Vorlesung. Beide Raster zeigen denselben schematischen Ausschnitt.*

Das Gitter gibt an, **wo** ein Wert gilt. Welche Bedeutung der Wert hat, erklären die Metadaten. Das ist besonders wichtig, wenn auch Klassen als Zahlen gespeichert werden. Ein Code für Acker lässt sich beispielsweise nicht sinnvoll von einem Code für Wald abziehen.

## Vektor und Raster im Vergleich

Wie genau ist der Waldrand zu erkennen? Wir verwenden in allen drei Bildern das Waldstück aus der Polygonskizze. Der Kartenausschnitt bleibt gleich.

<div class="u10-reihe u10-drei">
  <div>
    <strong>Polygon</strong>
    <a href="{{ '/assets/images/unit10/wald-0.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/wald-0.svg' | relative_url }}" alt="Der Wald wird als grüne Fläche mit fünf Ecken dargestellt."></a>
    <p>Der Rand folgt den gespeicherten Eckpunkten.</p>
  </div>
  <div>
    <strong>6 × 4 Zellen</strong>
    <a href="{{ '/assets/images/unit10/wald-1.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/wald-1.svg' | relative_url }}" alt="Das grobe Raster zeigt Zellmittelpunkte und eine stufige Waldfläche. Mehrere Zellen überdecken den ursprünglichen Rand."></a>
    <p>Die Punkte zeigen die Zellmitten. Am Rand liegen manche grünen Zellen teilweise außerhalb des Waldes.</p>
  </div>
  <div>
    <strong>24 × 16 Zellen</strong>
    <a href="{{ '/assets/images/unit10/wald-4.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/wald-4.svg' | relative_url }}" alt="Im feineren Raster nähert sich die stufige Waldfläche der gestrichelten Grenze an."></a>
    <p>Die kleineren Zellen bilden den Rand feiner ab. Die Grenze bleibt stufig.</p>
  </div>
</div>

Für beide Raster gilt hier dieselbe Regel. Eine Zelle wird grün, wenn ihre Mitte im Wald oder auf seinem Rand liegt. Die gestrichelte Linie zeigt zum Vergleich die ursprüngliche Grenze. Das feine Raster hat 384 statt 24 Zellen. Die zusätzliche Detailtreue braucht also 16-mal so viele Zellwerte.

| Merkmal | Vektor | Raster |
|---|---|---|
| Grundelement | Punkt, Linie oder Polygon | Rasterzelle |
| besonders anschaulich für | einzelne Objekte | flächenhafte Phänomene |
| räumliche Repräsentation | Koordinaten der Geometrie | Lage, Ausrichtung und Größe der Zellen |
| Eigenschaften | Attribute je Feature | Wert je Zelle, gegebenenfalls mehrere Bänder |
| typische Beispiele | Straßen, Gebäude, Schutzgebiete | Höhe, Temperatur, Satellitenbilder |

Keines der beiden Modelle ist grundsätzlich besser. Entscheidend ist, welches Modell die jeweilige Fragestellung sinnvoll unterstützt.

## Dieselbe Realität, verschiedene Modelle

Dasselbe Objekt oder Phänomen kann abhängig vom Maßstab und von der Fragestellung unterschiedlich modelliert werden.

### Beispiel Stadt

Marburg kann dargestellt werden als:

* **Punkt**, wenn auf einer Deutschlandkarte nur die Lage von Städten wichtig ist,
* **Polygon**, wenn das Stadtgebiet untersucht wird, oder
* Ansammlung vieler **Rasterzellen**, wenn ein Satellitenbild ausgewertet wird.

### Beispiel Fluss

[![Derselbe Fluss im Schema. Eine Linie zeigt den Verlauf, ein Polygon die Wasserfläche zwischen den Ufern.]({{ '/assets/images/unit10/flussmodelle.svg' | relative_url }})]({{ '/assets/images/unit10/flussmodelle.svg' | relative_url }})

Links dient das hellblaue Band der Orientierung. Gespeichert wird die dunkelblaue Linie. Ihre Strichstärke ist ein Darstellungsmerkmal. Für die tatsächliche Wasserfläche brauchen wir die Ufer als seitliche Begrenzung.

Ein Fluss kann dargestellt werden als:

* **Linie**, wenn sein Verlauf im Mittelpunkt steht,
* **Polygon**, wenn Breite und Wasserfläche wichtig sind, oder
* **Raster**, wenn eine Satellitenaufnahme oder ein Überflutungsmodell verwendet wird.

### Beispiel Temperatur

Temperatur kann dargestellt werden als:

* **Punkte**, wenn nur die Messwerte einzelner Wetterstationen vorliegen, oder
* **Raster**, wenn aus diesen Beobachtungen eine flächendeckende Temperaturkarte erstellt wurde.

> **Wichtig:** Das Datenmodell ergibt sich nicht allein aus dem Namen des dargestellten Phänomens. Es ergibt sich aus der Kombination von Datenquelle, Maßstab und Fragestellung.

## Das geeignete Datenmodell auswählen

Vor der Auswahl oder Erstellung eines Geodatensatzes helfen folgende Fragen:

1. **Was soll dargestellt werden?**  
   Handelt es sich eher um einzelne Objekte oder um ein flächenhaftes Phänomen?

2. **Welche Frage soll beantwortet werden?**  
   Geht es beispielsweise um Positionen, Verläufe, Flächen, Entfernungen oder Werte an jedem Ort?

3. **Welcher Maßstab und Detailgrad sind erforderlich?**  
   Muss ein Gebäude exakt abgegrenzt werden oder reicht seine ungefähre Position?

4. **Welche Daten liegen tatsächlich vor?**  
   Messstationen liefern zunächst Punktdaten, auch wenn Temperatur als Phänomen kontinuierlich ist.

5. **Welche Verarbeitung ist geplant?**  
   Die spätere Analyse kann bestimmte Geometrien, Zellgrößen oder Datenformate erfordern.

## Fünf Beispiele für die Modellwahl
{: id="kurze-übung"}

### 1. Datenmodelle zuordnen

| Fragestellung aus der Sitzung | Passendes Modell und Begründung |
|---|---|
| Wo wurde ein Feuersalamander beobachtet? | Ein Punkt hält die Position des einzelnen Nachweises fest. |
| Wie verlaufen die Radwege in Marburg? | Linien bilden die Verläufe der Wege ab. |
| Welche Flächen gehören zu einem Naturschutzgebiet? | Ein Polygon beschreibt das Gebiet samt seiner Grenze. So lässt sich prüfen, ob ein Ort darin liegt. |
| Wie hoch liegt das Gelände in Hessen? | Ein Höhenraster speichert für jede abgedeckte Zelle einen Höhenwert. |
| Welche Landbedeckung wurde in einem Satellitenbild erkannt? | Ein klassifiziertes Raster kann für jede Zelle eine Kategorie wie Wald oder Wasser speichern. |

### 2. Anders modellieren

Ein Fluss lässt sich als Linie oder als Polygon darstellen. Für die Länge eines Flussabschnitts interessiert sein Verlauf. Dafür ist eine Linie geeignet. Soll die Wasserfläche des Abschnitts bestimmt werden, brauchen wir auch die beiden Ufer als seitliche Begrenzung. Ein Polygon beschreibt die Fläche dazwischen. In beiden Fällen entscheidet die Fragestellung, welche geometrische Information wir brauchen.

Weitere Beispiele für Stadt und Temperatur finden Sie im Abschnitt [Dieselbe Realität, verschiedene Modelle](#dieselbe-realität-verschiedene-modelle).

## Zusammenfassung

* Geodatenmodelle übersetzen ausgewählte Aspekte der räumlichen Wirklichkeit in digitale Daten.
* Das Vektormodell beschreibt Features durch Punkte, Linien oder Polygone und verknüpft ihre Geometrien mit Attributen.
* Das Rastermodell teilt den Raum in regelmäßige Zellen, die jeweils einen Wert enthalten.
* Diskrete Objekte werden häufig als Vektoren und kontinuierliche Phänomene häufig als Raster dargestellt.
* Diese Zuordnung ist keine feste Regel: Dasselbe Phänomen kann abhängig von Datenquelle, Maßstab und Fragestellung unterschiedlich modelliert werden.
* Ein geeignetes Datenmodell wird anhand der Forschungsfrage und der benötigten räumlichen Information ausgewählt.
