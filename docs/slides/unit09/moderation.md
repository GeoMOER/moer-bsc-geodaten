# Unit 09 – Erläuterungen und Quellen zu den Folien

## 01 · Geodaten, Koordinaten und Projektionen

Koordinaten erhalten ihre Bedeutung durch dokumentierte Achsen, Einheiten und ein Bezugssystem.

Quellen / Anschluss an die HTML-Lernumgebung:
GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.

## 02 · JiTT · Rückblick auf Unit 08

Die Besprechung knüpft an die tatsächlichen Rückmeldungen zu Unit 08 an.

## 03 · Geodaten, Koordinaten und Projektionen

Unit 07 dokumentiert Daten und kennzeichnet Lücken. Unit 08 unterscheidet Eingabe, Verarbeitungsschritte und Ausgabe. Hier wenden wir denselben prüfenden Blick auf Ortsangaben an.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-00_overview.html
Bild: assets/images/unit09/hero-unit09.jpg, KI-generierte Kursillustration.

## 04 · Was verrät ein Zahlenpaar?

Dieselben Zahlen können je nach Reihenfolge, Einheit und Bezugssystem unterschiedliche Positionen beschreiben.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html

## 05 · Was wissen wir über die Station Wiesenweg?

Die Station ist fiktiv. Die Methodenbeschreibung in Unit 07 belegt die Achsen, Winkel und Richtungen. Zur Verwendung in Software fehlt das Quell-CRS. Ein Vorschlag der Software wäre kein Beleg.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/../unit07/unit07-02_Metadaten.html
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-01_geodaten.html

## 06 · Wie bilden wir die Wirklichkeit ab?

Eine Messstation kann ein Punkt sein, ein Straßenverlauf eine Linie und ein Stadtgebiet eine Fläche. Maßstab und Fragestellung bestimmen, welches Modell geeignet ist.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-01_geodaten.html

## 07 · Welche Angaben verorten die Daten?

Ein Ort kann durch Koordinaten, einen Gebietsnamen oder eine Beschreibung angegeben sein. Wie genau er bekannt sein muss, hängt von der Frage ab.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-01_geodaten.html

## 08 · Was lässt sich auf einer Karte zeigen?

Gemeindenamen erfordern passende Gebietsgeometrien. Ein Fotostandort bezeichnet den Aufnahmeort. „In der Nähe von Marburg“ rechtfertigt weder einen exakten Punkt noch einen bestimmten Radius.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-01_geodaten.html

## 09 · Breite und Länge beschreiben Winkel

Breitenkreise verlaufen parallel zum Äquator. Meridiane verbinden die Pole. Nord und Ost sind bei der üblichen Vorzeichenkonvention positiv, Süd und West negativ.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html

## 10 · Welche Zahl steht für die Breite?

Eine Beschriftung oder dokumentierte Konvention klärt die Reihenfolge. Die Position eines Werts in einem Zahlenpaar allein genügt dafür nicht.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html
https://proj.org/en/stable/faq.html

## 11 · Welche Beschriftung löst die Frage?

Die Kurskonvention für geographische Tabellen lautet x = Länge und y = Breite. Andere Schnittstellen können eine andere Reihenfolge verlangen. Punkte mit vertauschten Achsen können beide in den globalen Wertebereichen liegen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html
Bild: assets/images/unit09/achsenreihenfolge.svg

## 12 · Welche Koordinatenpaare müssen wir prüfen?

Die fünf Beispielpaare verwenden Dezimalgrad und die Reihenfolge Länge, Breite. Die erwartete Region ist Deutschland.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html

## 13 · Plausibel ist noch nicht geprüft

Paar 2 könnte vertauscht sein. Paar 5 ist weltweit möglich, liegt aber außerhalb Deutschlands. Erst ein Abgleich mit der Quelle rechtfertigt eine Korrektur oder den Ausschluss eines Datensatzes.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html

## 14 · Grad oder Meter?

Die zwei Datensätze enthalten je einen Punkt nahe Marburg. Ein Zahlenbereich liefert eine Vermutung über die Einheit. Das genaue Bezugssystem ist aus den Zahlen allein nicht abzulesen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 15 · Wie lässt sich die Vermutung prüfen?

A könnte in Grad, B in Metern vorliegen. Für beide Datensätze müssen Quelle, Einheit, Achsen und Bezugssystem belegt sein. Beim dokumentierten Vergleichspunkt ergibt die Transformation von 8,77° E, 50,81° N nach EPSG:25832 rund 483 795 m E, 5 628 722 m N (auf ganze Meter gerundet).

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html
https://proj.org/en/stable/usage/quickstart.html

## 16 · Von der gekrümmten Erde auf die Ebene

Eine Kartenprojektion bildet die gekrümmte Oberfläche mathematisch auf eine Ebene ab. Fläche, Winkel, Richtung und Entfernung können auf einer Weltkarte nicht zugleich überall unverzerrt bleiben.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 17 · Was verändert sich auf der Karte?

Die Konstruktion verwendet geodätische Referenzflächen mit gleichem Radius auf WGS 84. Ihre Umrisse sind in World Mercator und Equal Earth dargestellt.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html
Bildgrundlage: assets/images/unit09/projektionsvergleich.svg

## 18 · Welche Karte wählen Sie für Länderflächen?

Die dargestellten Regionen sind geodätische Referenzflächen. Der Vergleich ihrer relativen Größen hilft bei der Wahl einer Karte für Länderflächen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 19 · Equal Earth erhält Flächenverhältnisse

World Mercator ist winkeltreu und vergrößert polnahe Gebiete stärker als äquatornahe. Equal Earth erhält Flächenverhältnisse und verändert die Formen. Die Projektion verändert die Darstellung, nicht die Fläche auf der Erde.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html
https://proj.org/en/stable/operations/projections/merc.html

## 20 · Drei CRS, die uns im Kurs begegnen

EPSG-Codes identifizieren Bezugssysteme. 4326 ist geographisch, 25832 und 3857 sind projiziert. Bei 3857 ist die Einheit Meter, die Verzerrung bleibt für die Messung relevant.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html
https://proj.org/en/stable/usage/quickstart.html
https://proj.org/en/stable/operations/projections/webmerc.html

## 21 · UTM: Die Zone muss zum Gebiet passen

Bei Marburg reicht Zone 32 von 6° bis 12° Ost. 32N bezeichnet hier die Zone auf der Nordhalbkugel. UTM benötigt zusätzlich ein Referenzsystem; im Kurs verwenden wir ETRS89 / UTM 32N.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 22 · Welches CRS passt zum Zweck?

Einheit, Gebiet und Verwendungszweck helfen bei der Auswahl eines Ziel-CRS. Das ursprüngliche Bezugssystem eines Datensatzes muss aus seiner Quelle bekannt sein.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 23 · Gebiet, Einheit und Zweck zusammen prüfen

WGS 84 eignet sich im Beispiel für weltweite Winkelkoordinaten. ETRS89 / UTM 32N passt für die regionale Analyse um Marburg. EPSG:3857 passt zu den hier gemeinten Webkartenkacheln.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 24 · Zuweisen und Transformieren unterscheiden

Zuweisen kennzeichnet vorhandene Zahlen mit ihrem bekannten Bezugssystem. Eine Transformation rechnet die Werte zwischen zwei bekannten Systemen um und beschreibt weiterhin denselben Ort.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html
Bild: assets/images/unit09/zuweisen-transformieren.svg

## 25 · Was wäre hier der richtige nächste Schritt?

Die Datenquelle belegt in diesem Fall das Quell-CRS und die Achsenreihenfolge. Für regionale Entfernungsmessungen ist ein dafür geeignetes Ziel-CRS nötig.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 26 · Erst richtig zuweisen, dann umrechnen

Ein bekanntes Quell-CRS zuweisen verändert keine Koordinaten. Direkt UTM zuzuweisen würde Gradwerte fälschlich als Meter interpretieren. Die eigentliche Umrechnung erfolgt bei der Transformation.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-03_projektionen.html

## 27 · Exit-Ticket: Was ändert sich beim Transformieren?

Eine Transformation rechnet Koordinaten aus einem bekannten Bezugssystem in ein anderes um.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-00_overview.html

## 28 · Was bleibt am selben Ort?

Beim Transformieren ändern sich die Koordinatenwerte und in diesem Beispiel die Einheit. Der Punkt bezeichnet weiterhin denselben Ort. Die JiTT-Fragen zu Unit 09 und die Bearbeitungsfrist stehen in ILIAS.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-04_assignment.html

## 29 · Dezimalgrad selbst berechnen

Bogenminuten werden durch 60 geteilt, Bogensekunden durch 3 600. Für Süd und West erhält der gesamte Betrag ein negatives Vorzeichen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-02_koordinaten.html

## 30 · Materialien und fachliche Quellen

Die Kursabbildungen zeigen berechnete Referenzflächen. Layout und Master stammen aus der universitären Präsentationsvorlage. Externe PROJ-Dokumentation wurde am 07.09.2026 geprüft.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-00_overview.html
https://proj.org/en/stable/faq.html

## 31 · Vielen Dank für Ihre Aufmerksamkeit

Geodaten · Unit 09 · Fachbereich 19, Philipps-Universität Marburg.

Quellen / Anschluss an die HTML-Lernumgebung:
GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.

