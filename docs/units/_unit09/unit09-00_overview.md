---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit09/DataSwamp_Stage09.png
  image_description: "Breiter Blick auf Europa auf einer gekrümmten Erde mit feinem Koordinatengitter und markiertem Ort"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

<!-- Rückblick: Welche Themeninhalte wurden in der letzten Kurssitzung bearbeitet? Sind Fragen zur letzten Kurssitzung offen geblieben? -->

## Rückblick & Fragen

In Unit 08 stand beim Zählen von Tropennächten der Wert `−999` für eine fehlende Temperaturmessung. Erst mit dieser Information konnte das Programm den Wert richtig behandeln. Auch bei einer Ortsangabe müssen wir wissen, was die Zahlen bedeuten. Zu Beginn besprechen wir die JiTT-Antworten zu Unit 08 und klären offene Fragen.

## Einführung in Lernabschnitt 09

Die fiktive Niederschlagsstation „Wiesenweg“ aus der [Methodenbeschreibung in Unit 07]({{ '/unit07/unit07-02_Metadaten.html' | relative_url }}#die-methodenbeschreibung) hat die Ortsangabe **50,81° N, 8,77° O**. Die Beschriftung gibt Auskunft über beide Zahlen. Die erste bezeichnet die nördliche Breite, die zweite die östliche Länge, beide in Grad. Das unbeschriftete Zahlenpaar `50,81 / 8,77` allein verrät das noch nicht.

Die Niederschlagswerte der Station sind **Geodaten**, weil wir wissen, auf welchen Ort sie sich beziehen. Auch eine Adresse oder ein eindeutig bezeichnetes Gebiet kann diesen Raumbezug herstellen. Um Koordinaten in einer Kartensoftware zuverlässig zu verwenden, brauchen wir außerdem das **Koordinatenreferenzsystem (CRS)**. Es legt fest, wie die Koordinaten einer Position auf der Erde entsprechen. Welches CRS für „Wiesenweg“ gilt, geht aus der Methodenbeschreibung nicht hervor. Diese Angabe müssten wir bei der Datenquelle erfragen.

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

Für die Sitzung genügen die Beispiele und Abbildungen auf den Folien. Die praktische Arbeit mit QGIS beginnt in Unit 10.

Für die freiwillige Vertiefung können Sie im Browser einen öffentlich bekannten Ort in [OpenStreetMap](https://www.openstreetmap.org/){:target="_blank"} suchen oder in [EPSG.io](https://epsg.io/){:target="_blank"} ein Koordinatenreferenzsystem nachschlagen. Ein Dienst kann die Webkarte in einem anderen Koordinatenreferenzsystem darstellen als dem, in dem er die Position eines ausgewählten Ortes ausgibt.

## Ablauf der Sitzung

Nach dem Rückblick auf Unit 08 beginnen wir mit dem Raumbezug der Station „Wiesenweg“. Wir lesen Koordinatenpaare, prüfen ihre Plausibilität und vergleichen zwei Kartenprojektionen. Zum Schluss wählen wir ein CRS für unterschiedliche Zwecke und klären, was beim Zuweisen und beim Transformieren mit den Koordinaten geschieht. Alle Beispiele werden in der Sitzung eingeführt.

### Schwerpunkt und Umfang

* **Raumbezug erkennen:** Die [vier Fälle aus der Sitzung](unit09-01_geodaten.html#kurze-übung) zeigen, wie unterschiedlich genau eine Ortsangabe sein kann.
* **Koordinaten prüfen:** An [fünf Zahlenpaaren](unit09-02_koordinaten.html#2-daten-prüfen) können Sie nachvollziehen, wie Achsenreihenfolge, Einheit, Wertebereiche und erwartete Lage zusammenspielen.
* **CRS auswählen:** Die [drei Verwendungszwecke](unit09-03_projektionen.html#2-ein-crs-auswählen) erklären, wann Winkelkoordinaten, eine regionale Projektion oder eine Webkartenprojektion sinnvoll sind.

Die eigenständige Ortsrecherche, das Nachschlagen weiterer CRS und die Umrechnung von Grad-Minuten-Sekunden sind freiwillige Vertiefungen. Zwischen den Terminen beantworten Sie die [JiTT-Fragen zu Unit 09](unit09-04_assignment.html). Weitere Aufgaben aus der Sitzung müssen Sie zu Hause nicht nachholen.


## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit09.pdf" %}
