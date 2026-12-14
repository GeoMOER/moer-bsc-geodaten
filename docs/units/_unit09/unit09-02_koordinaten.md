---
title: Koordinaten
published: true
toc: true
header:
  image: assets/images/unit09/DataSwamp_Stage09.png
  image_description: "Gezeichnetes Gewässer zwischen zwei Ufern. Auf dem Wasser treiben verschiedene Dateisymbole."
  caption: "Vom Datensumpf zum Datensee."
---

<!-- Introtext: An die vorherige Unterseite zum Raumbezug anknüpfen. -->

## Orte durch Zahlen beschreiben

Auf der vorherigen Seite haben wir gesehen, dass Daten durch einen Bezug zu einem Ort oder einem räumlichen Objekt zu **Geodaten** werden. Eine besonders wichtige Möglichkeit, einen Ort eindeutig anzugeben, sind **Koordinaten**.

Koordinaten bestehen aus Zahlen, welche die Position eines Punktes innerhalb eines festgelegten räumlichen Bezugssystems beschreiben. Ähnlich wie Zeile und Spalte in einer Tabelle werden mindestens zwei Angaben benötigt, um eine Position auf einer Fläche zu bestimmen.

> **Merksatz:** Ein einzelner Koordinatenwert beschreibt noch keinen Ort. Erst ein vollständiges Koordinatenpaar und das zugehörige Bezugssystem ergeben gemeinsam eine räumliche Position.

## Koordinaten in einem ebenen Gitter

Das Grundprinzip lässt sich zunächst an einem einfachen Koordinatensystem zeigen. Eine Position wird durch ihren Abstand entlang zweier Achsen beschrieben:

* Die **x-Koordinate** beschreibt die Position in horizontaler Richtung.
* Die **y-Koordinate** beschreibt die Position in vertikaler Richtung.

Ein Punkt mit den Koordinaten `(3, 5)` liegt also bei `x = 3` und `y = 5`. Üblicherweise wird zuerst die x- und anschließend die y-Koordinate angegeben:

> **(x, y)**

[![Vom Ursprung geht es drei Einheiten nach rechts und anschließend fünf nach oben. Der Punkt (3, 5) liegt auf der senkrechten Gitterlinie bei x = 3 und der waagerechten bei y = 5.]({{ '/assets/images/unit09/punkt-im-gitter.svg' | relative_url }})]({{ '/assets/images/unit09/punkt-im-gitter.svg' | relative_url }})

*Sie können den Punkt auch rückwärts ablesen. Gehen Sie vom Punkt senkrecht zur x-Achse und waagerecht zur y-Achse.*

Dieses Prinzip begegnet uns später bei projizierten Koordinatensystemen wieder. Dort können x- und y-Werte beispielsweise Entfernungen in Metern angeben.

## Geographische Koordinaten

Für Positionen auf der Erde werden häufig **geographische Koordinaten** verwendet. Sie geben eine Lage anhand von **Breitengrad** und **Längengrad** an.

### Breitengrad

Der **Breitengrad** beschreibt, wie weit ein Ort nördlich oder südlich des Äquators liegt.

* Der Äquator besitzt den Breitengrad `0°`.
* Der Nordpol liegt bei `90° N`.
* Der Südpol liegt bei `90° S`.

Breitengrade werden auch als **Latitude** bezeichnet. In Datentabellen finden sich dafür häufig Spaltennamen wie `latitude`, `lat` oder `breite`.

### Längengrad

Der **Längengrad** beschreibt, wie weit ein Ort östlich oder westlich des Nullmeridians liegt. Der international verwendete Nullmeridian verläuft durch Greenwich bei London.

* Der Nullmeridian besitzt den Längengrad `0°`.
* Nach Osten und Westen reichen die Werte jeweils bis `180°`.

Längengrade werden auch als **Longitude** bezeichnet. Typische Spaltennamen sind `longitude`, `lon`, `long` oder `länge`.

| Begriff | englischer Begriff | Abkürzung | möglicher Wertebereich |
|---|---|---|---:|
| Breitengrad | Latitude | lat | −90° bis +90° |
| Längengrad | Longitude | lon | −180° bis +180° |

## Das Gradnetz der Erde

Breiten- und Längengrade bilden gemeinsam ein gedachtes **Gradnetz** um die Erde:

* **Breitenkreise** verlaufen parallel zum Äquator.
* **Meridiane** verlaufen vom Nordpol zum Südpol.

An jedem Ort kreuzen sich ein Breitenkreis und ein Meridian. Dadurch lässt sich seine Position durch ein Koordinatenpaar beschreiben.

Der **Firmaneiplatz** in Marburg liegt bei **50° 48′ 51,43″ N und 8° 46′ 19,85″ O**. Er liegt nördlich des Äquators und östlich des Nullmeridians.

[![Die schematische Erdkugel markiert den Firmaneiplatz nördlich des Äquators und östlich des Nullmeridians. Seine WGS-84-Koordinaten stehen in Grad, Bogenminuten und Bogensekunden.]({{ '/assets/images/unit09/gradnetz.svg' | relative_url }})]({{ '/assets/images/unit09/gradnetz.svg' | relative_url }})

## Welche Koordinate steht zuerst?

Bei geographischen Koordinaten begegnen uns zwei verbreitete Reihenfolgen:

* in Texten häufig **Breitengrad, Längengrad** beziehungsweise `(lat, lon)`,
* in vielen GIS-Anwendungen **x, y** beziehungsweise `(Längengrad, Breitengrad)`.

Bei der Station Firmaneiplatz lassen sich die beiden Winkel in beiden Reihenfolgen angeben, solange die Beschriftung dazu passt.

| Reihenfolge | Koordinaten des Firmaneiplatzes |
|---|---|
| Breite, Länge `(lat, lon)` | 50° 48′ 51,43″ N und 8° 46′ 19,85″ O |
| Länge, Breite `(x, y)` | 8° 46′ 19,85″ O und 50° 48′ 51,43″ N |

In der Abbildung gilt **x = Länge und y = Breite**. Punkt **A** beschreibt den Firmaneiplatz. Für Punkt **B** wird der größere Winkel als östliche Länge und der kleinere als nördliche Breite gelesen. B liegt damit im Indischen Ozean vor der Küste Somalias.

> **Kurskonvention:** In Datentabellen und beim späteren GIS-Import schreiben wir geographische Koordinaten als `(longitude, latitude)`, entsprechend `(x, y)`. Diese Reihenfolge ist nicht in allen Standards, Diensten und Programmdialogen identisch. Prüfen Sie daher immer Spaltennamen, Metadaten und die erwartete Achsenreihenfolge der jeweiligen Schnittstelle. Verlassen Sie sich nicht allein auf die Position der Werte.

[![Im WGS-84-Gradgitter liegt A am Firmaneiplatz. Bei B haben die beiden Winkel ihre Plätze getauscht. Beide Winkelpaare liegen im erlaubten Wertebereich.]({{ '/assets/images/unit09/achsenreihenfolge.svg' | relative_url }})]({{ '/assets/images/unit09/achsenreihenfolge.svg' | relative_url }})

Die Winkel allein lassen den Fehler bei B nicht erkennen. Beide liegen in den erlaubten Bereichen. Die erwartete Lage bei Marburg liefert die Gegenprobe. [Karten A und B in den Kursfolien]({{ '/assets/pdfs/Geodaten_Slides_Unit09.pdf' | relative_url }}#page=15)

## Dezimalgrad und Grad-Minuten-Sekunden

Geographische Koordinaten können unterschiedlich notiert werden. Zwei häufige Schreibweisen sind:

1. **Grad, Bogenminuten und Bogensekunden**, zum Beispiel `50° 48′ 51,43″ N`
2. **Dezimalgrad**, zum Beispiel `50,81429° N` mit fünf Nachkommastellen

Ein Grad enthält 60 Bogenminuten. Eine Bogenminute enthält 60 Bogensekunden. In einem Grad sind also 3 600 Bogensekunden. In Dezimalgrad können wir jeden Winkel als eine Zahl speichern. Für den Betrag rechnen wir **Grad + Minuten / 60 + Sekunden / 3 600**.

| Anzeige am Firmaneiplatz | Rechnung | Dezimalgrad |
|---|---|---|
| 50° 48′ 51,43″ N | 50 + 48/60 + 51,43/3 600 | ca. 50,81429° N |
| 8° 46′ 19,85″ O | 8 + 46/60 + 19,85/3 600 | ca. 8,77218° O |

[![Die vergrößerte Skala von 50° 48′ N bis 50° 49′ N markiert 51,43 von 60 Bogensekunden. Die Summe entspricht ungefähr 50,81429 Grad Nord.]({{ '/assets/images/unit09/grad-minuten-sekunden.svg' | relative_url }})]({{ '/assets/images/unit09/grad-minuten-sekunden.svg' | relative_url }})

Bei der Umrechnung bleibt der Winkel gleich. Die gezeigten Bogensekunden wurden bereits für die erste Darstellung gerundet. Das Stationsverzeichnis speichert **50,814287° N und 8,772181° O**. Auf fünf Nachkommastellen stimmen diese Werte mit dem Rechenbeispiel überein.

Vor der Verarbeitung sollte geprüft werden, in welcher Schreibweise die Koordinaten vorliegen. Die Zeichen `°`, `′`, `″`, `N`, `S`, `E` und `W` in einer Tabellenspalte können dazu führen, dass ein Programm die Einträge als Text statt als Zahlen interpretiert.

## Himmelsrichtungen und Vorzeichen

In Dezimalgrad werden die Himmelsrichtungen meist durch positive und negative Vorzeichen ausgedrückt:

| Himmelsrichtung | Vorzeichen | Beispiel |
|---|---:|---:|
| nördlich des Äquators | positiv | `50.81` |
| südlich des Äquators | negativ | `−23.55` |
| östlich des Nullmeridians | positiv | `8.77` |
| westlich des Nullmeridians | negativ | `−74.01` |

Die Angabe `−23.55° S` wäre daher doppeldeutig beziehungsweise unnötig doppelt gekennzeichnet, weil sowohl das Minuszeichen als auch das `S` bereits die südliche Richtung ausdrücken. Für tabellarische Daten sollte eine einheitliche Schreibweise verwendet werden.

## Rundungsbereich in Dezimalgrad

Runden wir die dokumentierten Stationskoordinaten auf zwei Nachkommastellen, erhalten wir **50,81° N und 8,77° O**. Die Rundung kann den Wert je Achse um bis zu 0,005° verschieben. Die möglichen Ausgangswerte liegen im Rechteck zwischen **50,805° und 50,815° N** sowie **8,765° und 8,775° O**. In Marburg ist dieses Rechteck ungefähr **1,11 km Nord–Süd und 0,70 km Ost–West** groß. Der gerundete Kartenpunkt liegt rund **500 m** vom dokumentierten Stationspunkt entfernt.

Der Rundungsbereich ergibt sich aus der Schreibweise. Wie genau der Standort bei der Erfassung bestimmt wurde, bleibt offen. Beim 100-m-Umkreis für die Versiegelung können durch die Rundung ganz andere Flächen in die Auswertung fallen. [Rundungsrechteck in den Kursfolien]({{ '/assets/pdfs/Geodaten_Slides_Unit09.pdf' | relative_url }}#page=17) · [Versiegelung in Unit 06]({{ '/unit06/unit06-05_assignment.html' | relative_url }})

## Koordinaten benötigen ein Bezugssystem

Das Zahlenpaar `(8.77, 50.81)` reicht allein noch nicht vollständig aus. Wir müssen zusätzlich wissen:

* welche Achse durch welchen Wert beschrieben wird,
* welche Einheit verwendet wird und
* auf welches **Koordinatenreferenzsystem** sich die Werte beziehen.

Zahlenwerte um `8` und `50` könnten geographische Koordinaten in Grad sein. Werte wie `483000` und `5629000` können dagegen Koordinaten eines projizierten Systems in Metern darstellen. Ohne diese Information kann eine GIS-Software die Daten nicht zuverlässig an der richtigen Stelle positionieren.

Mit Koordinatenreferenzsystemen und Kartenprojektionen beschäftigen wir uns auf der nächsten Unterseite ausführlicher.

## Typische Fehler in Koordinatendaten

Bei der Arbeit mit Koordinaten sollten insbesondere folgende Fehler geprüft werden:

* Breiten- und Längengrad wurden vertauscht.
* Dezimaltrennzeichen werden uneinheitlich verwendet.
* Zahlen wurden als Text gespeichert.
* Vorzeichen für südliche oder westliche Koordinaten fehlen.
* Grad-Minuten-Sekunden und Dezimalgrad wurden verwechselt.
* Werte liegen außerhalb der möglichen Bereiche.
* Einzelne Koordinaten fehlen oder wurden mit `0` ersetzt.
* Das Koordinatenreferenzsystem ist unbekannt oder falsch angegeben.

Gerade der Punkt `(0, 0)` sollte kritisch betrachtet werden: Er liegt tatsächlich im Golf von Guinea und ist nicht automatisch ein gültiger Platzhalter für fehlende Daten.

## Koordinatenbeispiele zum Nachlesen
{: id="kurze-übung"}

### 1. Koordinaten lesen

Bei den unbeschrifteten Zahlenpaaren `50.81, 8.77` und `8.77, 50.81` lassen sich beide Werte als Länge oder als Breite lesen. Erst die Beschriftung oder eine dokumentierte Reihenfolge klärt die Zuordnung:

* Bei `latitude = 50.81, longitude = 8.77` steht die nördliche Breite zuerst.
* Bei `x = 8.77, y = 50.81` steht nach der hier vereinbarten Reihenfolge für geographische Koordinaten die östliche Länge zuerst.

Mit demselben CRS und der Einheit Grad beschreiben die beiden beschrifteten Angaben denselben Ort.

### 2. Daten prüfen

Für diese fünf Beispiele gilt die Reihenfolge **Länge (x), Breite (y)**. Beide Werte stehen in Dezimalgrad. Erwartet wird jeweils ein Ort in Deutschland. Als grobe Hilfe für die Lageprüfung gilt **5°–16° O, 47°–55° N**.

| Nr. | Länge (x) | Breite (y) |
|---|---:|---:|
| 1 | 8,77° | 50,81° |
| 2 | 50,81° | 8,77° |
| 3 | 188,40° | 50,81° |
| 4 | 8,77° | −50,81° |
| 5 | 0° | 0° |

Prüfen Sie zuerst die Winkelgrenzen, dann die Lage. Legen Sie ein Prüfprotokoll mit fünf Spalten an: **Nr. | Winkel gültig? | In Deutschland? | Entscheidung | In der Quelle prüfen**. Merken Sie plausible Einträge vor. Halten Sie bei zurückgestellten Einträgen fest, welche Angabe Sie in der Quelle prüfen würden.

<details markdown="block">
<summary>Ergebnisse des Prüfprotokolls anzeigen</summary>

| Nr. | Winkel gültig? | In Deutschland? | Entscheidung | In der Quelle prüfen |
|---|---|---|---|---|
| 1 | Ja | Plausibel | Vormerken | — |
| 2 | Ja | Nein | Zurückstellen | Spalten vertauscht? |
| 3 | Nein | Unbestimmbar | Zurückstellen | Länge falsch übertragen? |
| 4 | Ja | Nein | Zurückstellen | Vorzeichen falsch? |
| 5 | Ja | Nein | Zurückstellen | Steht 0/0 für einen Fehlwert? |

**Erst die Winkelgrenzen prüfen, dann die Lage im erwarteten Gebiet.** In Zeile 3 ist die Länge von 188,40° ungültig. Die Zeilen 2, 4 und 5 fallen erst beim Vergleich mit der erwarteten Lage auf. Klären Sie Spaltenfolge, Vorzeichen und mögliche Fehlwertcodes vor jeder Korrektur an der Quelle. Auch 0°/0° bezeichnet einen realen Ort.

</details>

### 3. Schreibweisen umrechnen – freiwillige Vertiefung

Rechnen Sie `8° 46′ 12″ E` in Dezimalgrad um.

**Zum Vergleich:** `8 + 46/60 + 12/3600 = 8,77`. Das ergibt 8,77° östliche Länge und passt ungefähr zum Längengrad von Marburg.

## Zusammenfassung

* Koordinaten beschreiben die Position eines Ortes innerhalb eines festgelegten Bezugssystems.
* Geographische Koordinaten bestehen aus Breiten- und Längengrad.
* Breitenwerte reichen von −90° bis +90°, Längenwerte von −180° bis +180°.
* Dezimalgrad ist für digitale Datensätze meist geeigneter als Grad-Minuten-Sekunden.
* Reihenfolge, Einheit, Vorzeichen und Koordinatenreferenzsystem müssen bekannt sein.
* Plausibilitätsprüfungen helfen, vertauschte oder fehlerhafte Koordinaten zu erkennen.
