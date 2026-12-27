---
title: Punktdaten
published: true
toc: true
header:
  image: assets/images/unit11/DataSwamp_Stage11.png
  image_description: "Wald- und Kulturlandschaft mit verteilten Beobachtungspunkten und angedeuteten Unsicherheitsbereichen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Ein Ort als Punkt

Ein **Punkt** ist die einfachste Geometrie des Vektormodells. Er beschreibt eine einzelne Position durch Koordinaten. In einer Karte kann ein Punkt beispielsweise eine Messstation, einen Fundort oder eine Haltestelle repräsentieren.

Ein Punkt besitzt in seinem Datenmodell keine dargestellte Länge oder Fläche. Das Kartensymbol, mit dem er sichtbar gemacht wird, besitzt zwar eine Größe, diese Symbolgröße ist aber nicht automatisch die tatsächliche Größe des dargestellten Objektes.

> **Merksatz:** Ein Punkt zeigt, **wo** sich etwas befindet. Was der Punkt bedeutet, steht in seinen Attributen und Metadaten.

## Wann ist das Punktmodell geeignet?

Das Punktmodell ist besonders geeignet, wenn:

* die Position wichtiger ist als Form und Ausdehnung,
* das dargestellte Objekt im gewählten Maßstab sehr klein ist,
* eine Messung oder Beobachtung an einem bestimmten Ort dokumentiert wird oder
* einzelne Ereignisse räumlich verglichen werden sollen.

Typische Punktdaten sind:

| Punkt repräsentiert | mögliche Attribute |
|---|---|
| Wetterstation | Stationsname, Höhe, Betreiber |
| Temperaturmessung | Zeitpunkt, Messwert, Einheit |
| Artenbeobachtung | Art, Datum, Beobachtungsmethode |
| Bodenprobe | Probennummer, Tiefe, Laborwerte |
| GPS-Position | Zeitstempel, Geschwindigkeit, Genauigkeit |
| Bushaltestelle | Name, Linien, Barrierefreiheit |

Das Punktmodell ist weniger geeignet, wenn die tatsächliche Form oder Fläche eines Objektes für die Fragestellung wichtig ist. Ein See kann auf einer Übersichtskarte als Punkt erscheinen, für die Berechnung seiner Fläche wird jedoch eine Polygongeometrie benötigt.

## Punktfeature, Objekt und Beobachtung

Bei Punktdaten müssen mehrere Ebenen unterschieden werden:

* Das **reale Objekt oder Ereignis** befindet sich in der Wirklichkeit.
* Der **Datensatz** enthält ausgewählte Informationen darüber.
* Das **Punktfeature** ist die räumliche Repräsentation im GIS.
* Das **Kartensymbol** macht das Feature sichtbar.

Diese Ebenen sind nicht identisch. Ein Beobachtungspunkt für einen Feuersalamander bedeutet beispielsweise nicht, dass genau ein Tier dauerhaft an dieser punktgenauen Position lebt. Er dokumentiert zunächst einen gemeldeten Nachweis mit einer bestimmten räumlichen und zeitlichen Genauigkeit.

> **Wichtig:** Eine Beobachtung, ein Individuum und ein Punktfeature können zusammenhängen, sind aber nicht automatisch dasselbe.

## Geometrie und Attribute

Ein Punktfeature verbindet eine Geometrie mit Sachdaten:

* Die **Geometrie** enthält die räumliche Position.
* Die **Attribute** beschreiben das Feature oder die zugrunde liegende Beobachtung.

Beim Nachweis vom 10.04.2012 im Marburger Übungspaket erzeugt QGIS die Geometrie aus `decimalLongitude` und `decimalLatitude`. Art, Datum und Kennung beschreiben den Nachweis. Die beiden ursprünglichen Koordinatenspalten bleiben ebenfalls als Attribute erhalten.

## Eine Zeile – ein Feature

In einer üblichen Attributtabelle entspricht jede Zeile einem Feature. Das bedeutet jedoch nicht zwangsläufig, dass jede Zeile einen einzigartigen realen Ort oder ein einzigartiges Individuum beschreibt.

Mehrere Zeilen können:

* dieselben Koordinaten besitzen,
* verschiedene Beobachtungen am selben Ort dokumentieren,
* dasselbe Individuum zu verschiedenen Zeitpunkten betreffen oder
* durch mehrfache Übermittlung desselben Nachweises als Dubletten entstanden sein.

Deshalb benötigt jeder Datensatz möglichst eine **stabile eindeutige ID**. Eine ID hilft, Datensätze zu unterscheiden und Verarbeitungsschritte nachvollziehbar zu dokumentieren. Sie beweist allein jedoch noch nicht, dass zwei sehr ähnliche Zeilen unterschiedliche Beobachtungen darstellen.

[![Drei Beispielrecords A, B und C liegen an zwei Positionen. A und B besitzen dieselben Koordinaten, aber unterschiedliche Beobachtungsdaten; ihre gleich großen Kartensymbole überdecken sich.]({{ '/assets/images/unit11/beobachtungen-gleicher-ort.svg' | relative_url }})]({{ '/assets/images/unit11/beobachtungen-gleicher-ort.svg' | relative_url }})

*Das Schema zeigt erfundene Beobachtungen in lokalen Koordinaten. Drei Records können wie zwei Punkte aussehen. Prüfen Sie IDs, Zeit und Herkunft, bevor Sie über Dubletten oder die Anzahl beobachteter Individuen urteilen.*

## Aus einer Tabelle wird ein Punktlayer

Eine Text- oder Tabellenstruktur mit Koordinatenspalten ist zunächst noch keine dauerhaft gespeicherte Geodatendatei. Damit eine GIS-Software daraus Punkte erzeugen kann, müssen mindestens bekannt sein:

* die Spalte mit der x-Koordinate,
* die Spalte mit der y-Koordinate,
* das verwendete Koordinatenreferenzsystem,
* das Dezimaltrennzeichen und
* die Kennzeichnung fehlender Werte.

Für geographische Koordinaten gilt in QGIS üblicherweise:

* **x = Longitude = Längengrad**
* **y = Latitude = Breitengrad**

Sind die Werte in WGS 84 als Dezimalgrad gespeichert, wird beim Import `EPSG:4326` angegeben.

> **Achtung:** Das CRS beim Import beschreibt die vorhandenen Koordinaten. Es darf nicht danach ausgewählt werden, welches CRS später für die Analyse gewünscht ist.

## Räumliche Genauigkeit und Präzision

![Ein Nachweis wird als Punkt mit Attributen gespeichert. Ein separat dargestellter Unsicherheitskreis bezieht sich auf die gemeldete Koordinate; die Größe des Kartensymbols verändert diese Unsicherheit nicht.]({{ '/assets/images/unit11/punkt-beobachtung-unsicherheit.svg' | relative_url }})

*Die Abbildung trennt Beobachtung, gespeicherte Position und Darstellung. Der gestrichelte Kreis veranschaulicht die angegebene räumliche Unsicherheit; er beschreibt kein Aufenthaltsgebiet der Art.*

Viele Koordinaten sehen genauer aus, als sie tatsächlich sind. Die Anzahl der Dezimalstellen beschreibt nur die **numerische Präzision**. Sie sagt nicht automatisch, wie genau der Ort erfasst wurde.

Ein GPS-Gerät kann mehrere Dezimalstellen ausgeben, obwohl die reale Positionsunsicherheit einige Meter beträgt. Historische Fundangaben wurden vielleicht nur einer Gemeinde zugeordnet und später durch deren Mittelpunkt repräsentiert. Beide Datensätze können ähnlich aussehende Koordinaten besitzen, aber eine sehr unterschiedliche räumliche Qualität.

Wichtige Fragen sind daher:

* Wie wurde die Position bestimmt?
* Welche räumliche Unsicherheit wird angegeben?
* Wurden Koordinaten gerundet oder nachträglich ergänzt?
* Bezeichnet der Punkt den genauen Fundort oder nur ein größeres Gebiet?
* Passt die Genauigkeit zur geplanten Analyse?

## Zeit gehört zur Beobachtung

Beobachtungsdaten besitzen häufig nicht nur einen Raum-, sondern auch einen **Zeitbezug**. Ein Punkt kann ohne Datum leicht falsch interpretiert werden.

Beispiele:

* Eine Art wurde an einem Ort vor 80 Jahren beobachtet.
* Eine Messstation hat ihren Standort gewechselt.
* Ein Unfallpunkt gehört zu einem bestimmten Jahr.
* Eine GPS-Position ist Teil einer zeitlich geordneten Bewegung.

Für viele Fragestellungen müssen deshalb Datum, Jahr, Uhrzeit oder Erhebungszeitraum gemeinsam mit der Position gefiltert und dokumentiert werden.

## Punktdaten auf Plausibilität prüfen

Vor der Kartierung sollten mindestens folgende Prüfungen erfolgen:

### Koordinaten

* Sind Längen- und Breitengrad vorhanden?
* Liegen die Werte im möglichen Bereich?
* Sind x und y möglicherweise vertauscht?
* Passen die Positionen zum erwarteten Untersuchungsgebiet?
* Wurde `(0, 0)` möglicherweise als Platzhalter verwendet?

### Attribute

* Gibt es eine eindeutige ID?
* Sind Artname, Messgröße oder Ereignistyp verständlich?
* Sind Einheiten und Datentypen dokumentiert?
* Fehlen wichtige Datumsangaben?
* Werden fehlende Werte einheitlich gekennzeichnet?

### Dubletten

* Gibt es identische IDs?
* Wiederholen sich Kombinationen aus Ort, Zeit und Objekt?
* Handelt es sich um echte Wiederholungsbeobachtungen oder Mehrfachmeldungen?

### Herkunft

* Wer hat die Daten erhoben oder veröffentlicht?
* Welche Methode wurde verwendet?
* Welche Lizenz gilt?
* Welche Bearbeitungsschritte wurden bereits durchgeführt?

Auffällige Datensätze sollten nicht stillschweigend gelöscht werden. Dokumentieren Sie Prüfregel, Entscheidung und Anzahl betroffener Datensätze.

## Beobachtung ist nicht gleich Verbreitung

Eine Karte mit Beobachtungspunkten zeigt zunächst, **wo Nachweise dokumentiert wurden**. Sie zeigt nicht automatisch:

* alle Orte, an denen die Art vorkommt,
* alle Orte, an denen gezielt gesucht wurde,
* Orte mit bestätigter Abwesenheit oder
* die Wahrscheinlichkeit eines Vorkommens zwischen den Punkten.

Viele Beobachtungsdaten sind räumlich ungleich verteilt. In gut erreichbaren, dicht besiedelten oder besonders intensiv untersuchten Gebieten werden häufig mehr Beobachtungen gemeldet. Eine hohe Punktdichte kann deshalb sowohl ein biologisches Muster als auch hohe Beobachtungsaktivität widerspiegeln.

> **Interpretationsregel:** „Keine Beobachtung“ bedeutet ohne dokumentierte Suche nicht automatisch „kein Vorkommen“.

Das [Gedankenexperiment zum Beobachtungsbias]({{ '/unit11/unit11-02_gbif.html#beobachtungsbias' | relative_url }}) zeigt, wie bei unverändertem Vorkommen unterschiedliche Nachweiskarten entstehen können.

## Punkte und Maßstab

Ob ein Objekt sinnvoll als Punkt dargestellt wird, hängt vom Maßstab ab. Eine Stadt kann auf einer Deutschlandkarte als Punkt ausreichen, während auf einem Stadtplan ihre Verwaltungsgrenze als Polygon benötigt wird.

Auch die Symbolgröße verändert sich beim Zoomen nicht zwingend wie ein reales Objekt. Ein großes Punktsymbol dient häufig nur der Lesbarkeit. Es darf nicht als räumliche Ausdehnung der Beobachtung interpretiert werden.

<a id="kurze-übung"></a>
<a id="1-ist-ein-punkt-geeignet"></a>
<a id="2-beobachtungen-beurteilen"></a>
<a id="3-aussage-einer-punktkarte"></a>

## Ein Ort, zwei Meldungen

Im Kursdatensatz von NABU&#124;naturgucker über GBIF ([Datensatz-DOI](https://doi.org/10.15468/uc1apo), CC BY 4.0) stehen unter anderem diese beiden Zeilen. Die Tabelle zeigt einen Auszug mit gekürzter Datumsangabe.

| gbifID | Datum | decimalLongitude | decimalLatitude |
|---|---|---:|---:|
| 5019080611 | 09.10.2019 | 8.822284 | 50.889030 |
| 5017740591 | 06.10.2020 | 8.822284 | 50.889030 |

QGIS erzeugt zwei Punktfeatures. Bei gleicher Darstellung sehen Sie ein Symbol. Die Datumsangaben unterscheiden sich. Allein nach den Koordinaten zu löschen würde einen Nachweis entfernen. Für die Prüfung möglicher Dubletten vergleichen Sie auch Kennung, Datum und Ursprung der Meldung.

## Zusammenfassung

* Punkte sind Vektorgeometrien für einzelne Positionen ohne dargestellte Länge oder Fläche.
* Ein Punktfeature verbindet eine Koordinate mit Attributen.
* Objekt, Beobachtung, Datensatz, Feature und Kartensymbol müssen unterschieden werden.
* Aus Tabellen werden nur dann korrekt positionierte Punktlayer, wenn Koordinatenspalten, Reihenfolge und CRS bekannt sind.
* Viele Dezimalstellen bedeuten nicht automatisch eine hohe räumliche Genauigkeit.
* Zeit, Erhebungsmethode, Datenquelle und eindeutige IDs sind für die Interpretation von Beobachtungspunkten wichtig.
* Punktkarten mit Nachweisen zeigen nicht automatisch die vollständige Verbreitung oder Abwesenheit einer Art.
