---
title: Koordinatenreferenzsysteme & Projektionen
published: true
toc: true
header:
  image: assets/images/unit09/DataSwamp_Stage09.png
  image_description: "Gezeichnetes Gewässer zwischen zwei Ufern. Auf dem Wasser treiben verschiedene Dateisymbole."
  caption: "Vom Datensumpf zum Datensee."
---

<!-- Introtext: An die vorherige Unterseite zu geographischen Koordinaten anknüpfen. -->

## Dieselbe Position, andere Zahlen

Auf der vorherigen Seite führte die Rundung der Stationskoordinaten zum Kartenpunkt `(8.77, 50.81)` in der Reihenfolge Länge, Breite. In einem anderen Datensatz kann derselbe **gerundete Kartenpunkt** in Metern beschrieben sein. Die Zahlen unterscheiden sich, weil sie sich auf unterschiedliche **Koordinatenreferenzsysteme** beziehen.

Ein Koordinatenpaar ist daher nur dann eindeutig interpretierbar, wenn bekannt ist, auf welches räumliche Bezugssystem es sich bezieht.

> **Merksatz:** Koordinatenwerte und Koordinatenreferenzsystem gehören immer zusammen.

![Derselbe Referenzpunkt hat in WGS 84 die Winkelkoordinaten 8,77 Grad Ost und 50,81 Grad Nord; in ETRS89 UTM Zone 32N lautet das gerundete Zahlenpaar 483 795 Meter Ost und 5 628 722 Meter Nord.]({{ '/assets/images/unit09/crs-vergleich.svg' | relative_url }})

## Was ist ein Koordinatenreferenzsystem?

Ein **Koordinatenreferenzsystem**, kurz **CRS** nach dem englischen Begriff *Coordinate Reference System*, legt fest, wie Koordinaten mit Positionen auf der Erde verknüpft werden.

Ein CRS beschreibt unter anderem:

* welches vereinfachte Modell der Erde verwendet wird,
* wo Ursprung und Achsen des Koordinatensystems liegen,
* in welcher Einheit die Koordinaten angegeben werden und
* bei einem projizierten System, wie die Erdoberfläche auf eine Ebene übertragen wird.

Ohne diese Angaben sind Koordinaten lediglich Zahlen. Erst das CRS erlaubt einer GIS-Software, sie an der richtigen Stelle darzustellen und mit anderen Geodaten zu kombinieren.

## Die Erde ist nicht flach

Die Erde ist annähernd kugelförmig, ihre Oberfläche ist jedoch unregelmäßig. Für Berechnungen wird sie deshalb durch vereinfachte mathematische Modelle beschrieben. Häufig wird dafür ein an den Polen leicht abgeflachtes **Ellipsoid** verwendet.

Eine Karte, ein Bildschirm und ein Blatt Papier sind dagegen eben. Um die gekrümmte Erdoberfläche auf einer Ebene darzustellen, ist eine **Kartenprojektion** erforderlich.

Ein anschaulicher Vergleich ist die Schale einer Orange: Sie lässt sich nicht flach auf einen Tisch legen, ohne sie einzuschneiden, zu dehnen oder zu stauchen. Ähnlich entstehen auch bei der Übertragung der Erdoberfläche auf eine Karte unvermeidlich Verzerrungen.

<!-- Optional: Foto oder Schema einer aufgeschnittenen Orangenschale ergänzen. -->

## Jede Kartenprojektion verzerrt

Keine ebene Weltkarte kann gleichzeitig überall Form, Fläche, Entfernung und Richtung korrekt wiedergeben. Je nach Projektion werden unterschiedliche Eigenschaften möglichst gut erhalten.

| Eigenschaft | Leitfrage |
|---|---|
| Fläche | Werden gleich große Gebiete auf der Karte gleich groß dargestellt? |
| Form / Winkel | Bleiben lokale Formen und Winkel möglichst ähnlich? |
| Entfernung | Können Entfernungen in bestimmten Bereichen korrekt gemessen werden? |
| Richtung | Werden Richtungen von einem Ausgangspunkt korrekt dargestellt? |

Welche Verzerrung problematisch ist, hängt von der Fragestellung ab. Eine Weltkarte zur Darstellung von Länderflächen benötigt andere Eigenschaften als eine Navigationskarte oder eine detaillierte Karte von Hessen.

> **Wichtig:** Es gibt nicht die eine „beste“ Projektion. Es gibt nur Projektionen, die für einen bestimmten Raum und Zweck besser oder schlechter geeignet sind.

![Berechneter Vergleich: Dieselben geodätischen Referenzflächen mit 1000 Kilometern Radius liegen am Äquator und bei 70 Grad Nord. World Mercator (EPSG:3395) vergrößert die polnahe Fläche stark; Equal Earth (EPSG:8857) erhält die Flächenverhältnisse und verändert die Formen.]({{ '/assets/images/unit09/projektionsvergleich.svg' | relative_url }})

Die Umrisse der Referenzflächen wurden auf WGS 84 berechnet und anschließend in die beiden genannten CRS transformiert. Die Abbildung dient dem Vergleich der Projektionswirkung; Längen dürfen daraus nicht abgelesen werden.

## Geographische und projizierte Koordinatensysteme

Grundsätzlich unterscheiden wir zwei wichtige Gruppen von Koordinatenreferenzsystemen.

### Geographische Koordinatensysteme

Ein **geographisches Koordinatensystem** beschreibt Positionen auf dem Erdmodell durch Längen- und Breitengrade.

Typische Merkmale:

* Koordinaten sind Winkel und werden in **Grad** angegeben.
* Die Werte beschreiben Winkel und keine direkten Entfernungen.
* Das System kann große Teile der Erde oder die gesamte Erde abdecken.
* Ein bekanntes Beispiel ist **WGS 84**.

### Projizierte Koordinatensysteme

Ein **projiziertes Koordinatensystem** überträgt Positionen mithilfe einer Kartenprojektion auf eine Ebene.

Typische Merkmale:

* Koordinaten besitzen lineare Einheiten, in den hier behandelten Systemen **Meter**.
* Positionen werden als x- und y-Koordinaten beziehungsweise Rechts- und Hochwerte beschrieben.
* Entfernungen und Flächen lassen sich im geeigneten System sinnvoller berechnen.
* Das System ist meist für einen bestimmten Teil der Erde optimiert.

| Merkmal | geographisch | projiziert |
|---|---|---|
| typische Koordinaten | Länge und Breite | x und y |
| typische Einheit | Grad | Meter |
| räumlicher Einsatz | häufig global | häufig regional |
| Beispiel | WGS 84 | ETRS89 / UTM Zone 32N |

## WGS 84

**WGS 84** ist ein weltweit verwendetes geodätisches Referenzsystem. Es wird unter anderem für Positionsangaben des Global Positioning System (**GPS**) verwendet.

Im geographischen CRS **WGS 84** werden Positionen durch Längen- und Breitengrade in Grad angegeben. Marburg liegt darin ungefähr bei:

> Länge `8.77° E`, Breite `50.81° N`

WGS 84 eignet sich gut für die Speicherung und den Austausch weltweiter Positionsangaben. Die Einheit Grad ist jedoch für direkte Messungen von Strecken und Flächen unpraktisch: Ein Grad Länge entspricht am Äquator einer anderen Entfernung als in Deutschland.

## UTM

Das **Universal Transverse Mercator System**, kurz **UTM**, gliedert das Gebiet zwischen 80° Süd und 84° Nord in 60 Zonen. Eine Zone ist in der Regel 6 Längengrade breit. Für jede Zone wird eine passende Projektion verwendet. Dadurch bleiben die Verzerrungen innerhalb einer Zone vergleichsweise klein.

Deutschland liegt überwiegend in den UTM-Zonen 32 und 33. Marburg befindet sich in **Zone 32N**.

Eine Koordinateneinheit im UTM-Gitter entspricht einem **Meter**. Bei gleichem Nordwert liegen die Ostwerte 483 795 und 483 895 im Gitter **100 m** auseinander. Innerhalb der passenden Zone sind lokale Strecken nur wenig verzerrt. Für amtliche Geodaten in Deutschland wird häufig **ETRS89 / UTM** verwendet.

> **Achtung:** „UTM“ allein reicht als Angabe nicht aus. Auch Zone, Nord- oder Südhalbkugel und geodätisches Referenzsystem müssen bekannt sein.

<!-- Optional: Weltkarte mit den UTM-Zonen und Hervorhebung der Zonen 32N und 33N ergänzen. -->

## EPSG-Codes

Die vollständigen Namen von Koordinatenreferenzsystemen können lang und ähnlich klingen. In GIS-Anwendungen werden CRS deshalb häufig durch einen standardisierten **EPSG-Code** identifiziert.

| EPSG-Code | Koordinatenreferenzsystem | Einheit | typischer Einsatz |
|---:|---|---|---|
| `EPSG:4326` | WGS 84 | Grad | GPS-Positionen und weltweite Geodaten |
| `EPSG:25832` | ETRS89 / UTM Zone 32N | Meter | regionale Geodaten in West- und Mitteldeutschland |
| `EPSG:25833` | ETRS89 / UTM Zone 33N | Meter | regionale Geodaten in Ostdeutschland |
| `EPSG:3857` | WGS 84 / Pseudo-Mercator | Meter | Darstellung in vielen Webkarten |

Ein EPSG-Code ist eine eindeutige Kennung. Er ist keine Qualitätsbewertung und sagt nicht, dass ein CRS für jede Fragestellung geeignet ist.

**Web Mercator** (`EPSG:3857`) ist für die schnelle Darstellung vieler Kartenkacheln im Internet praktisch. Daraus folgt nicht, dass die darüber dargestellten Fachdaten ursprünglich in diesem CRS gespeichert sein müssen. Für genaue Flächen- oder Entfernungsmessungen ist Web Mercator insbesondere über größere Gebiete nicht die erste Wahl.

<!-- Die konkreten EPSG-Beispiele vor Veröffentlichung bei Änderungen des regionalen Anwendungsbeispiels prüfen. -->

## Welches CRS ist geeignet?

Die Wahl eines CRS hängt vor allem von drei Fragen ab:

1. **Wo liegt das Untersuchungsgebiet?**  
   Ein regional optimiertes CRS sollte zum räumlichen Ausschnitt passen.

2. **Was soll mit den Daten geschehen?**  
   Für eine reine Darstellung gelten andere Anforderungen als für die Berechnung von Flächen oder Entfernungen.

3. **Mit welchen weiteren Daten sollen sie kombiniert werden?**  
   Gemeinsam verwendete Layer müssen räumlich korrekt aufeinander bezogen werden können.

Als einfache Orientierung für diesen Kurs gilt:

* Für globale Positionsangaben in Längen- und Breitengraden begegnet uns häufig `EPSG:4326`.
* Für regionale Analysen rund um Marburg ist ein geeignetes projiziertes CRS in Metern, beispielsweise `EPSG:25832`, meist sinnvoller.
* Das CRS eines vorhandenen Datensatzes sollte zunächst aus dessen Metadaten übernommen und nicht geraten werden.

## CRS zuweisen oder Daten transformieren?

Die Beispieldatei aus den Folien enthält nur die Winkelwerte des gerundeten Kartenpunkts `(8.77, 50.81)`. Das Datenblatt nennt WGS 84 und gibt die Reihenfolge Länge, Breite an.

### CRS zuweisen

Beim **Zuweisen** wird einer GIS-Software mitgeteilt, in welchem CRS die vorhandenen Koordinaten bereits gespeichert sind. Die Koordinatenwerte selbst werden dabei nicht verändert.

Das ist nur dann richtig, wenn das CRS bekannt ist, aber in den Daten oder Metadaten fehlt beziehungsweise falsch eingetragen wurde.

### Daten transformieren

Beim **Transformieren** oder **Reprojizieren** werden die Koordinaten von einem bekannten CRS in ein anderes CRS umgerechnet. Dabei ändern sich die Zahlenwerte, die Position auf der Erde bleibt jedoch gleich.

| Vorgang | Koordinatenwerte | räumliche Position | Zweck |
|---|---|---|---|
| CRS zuweisen | bleiben gleich | lässt sich mit dem belegten CRS bestimmen | vorhandenes CRS korrekt angeben |
| transformieren | ändern sich | bleibt gleich | Daten in ein anderes CRS überführen |

> **Häufiger Fehler:** Ein falsches CRS lässt sich nicht dadurch reparieren, dass nacheinander verschiedene Systeme ausprobiert werden. Zuerst muss anhand der Datenquelle, der Metadaten und der Werte ermittelt werden, welches CRS die Koordinaten tatsächlich besitzen.

[![Zuweisen ergänzt bei unveränderten Zahlen das aus Metadaten bekannte EPSG:4326. Transformieren nach EPSG:25832 rechnet 8,77 und 50,81 Grad in gerundet 483 795 und 5 628 722 Meter um. Gradwerte nur als Meter zu etikettieren ist falsch.]({{ '/assets/images/unit09/zuweisen-transformieren.svg' | relative_url }})]({{ '/assets/images/unit09/zuweisen-transformieren.svg' | relative_url }})

*Verfolgen Sie Zahlen und CRS-Angabe getrennt: Beim korrekten Zuweisen bleibt das Zahlenpaar erhalten; beim Transformieren bleibt der Ort erhalten. Das Zahlenbeispiel verwendet x, y und ist auf ganze Meter gerundet.*

In Unit 10 legen wir in QGIS Gewässer und Geländehöhen für Marburg übereinander. Beim Gewässerlayer prüfen Sie, wie QGIS die Karte nach einem Wechsel des Projekt-CRS anzeigt. Unter den Layereigenschaften steht weiterhin das CRS der gespeicherten Gewässerdaten. [Projekt- und Layer-CRS in Unit 10 vergleichen]({{ '/unit10/unit10-02_qgigs.html' | relative_url }}#eigenschaften-und-crs-eines-layers-prüfen)

## Typische CRS-Probleme erkennen

Ein fehlendes, falsch zugewiesenes oder ungeeignetes CRS kann sich unterschiedlich bemerkbar machen:

* Ein Layer erscheint an einer offensichtlich falschen Stelle.
* Zwei Layer desselben Gebietes liegen nicht übereinander.
* Ein Layer ist nicht sichtbar, weil er weit außerhalb des Kartenausschnitts liegt.
* Entfernungen oder Flächen besitzen unplausible Werte.
* Koordinaten in Grad werden irrtümlich wie Meter behandelt.
* Die Karte zeigt starke Verzerrungen für das Untersuchungsgebiet.

In solchen Fällen sollten zunächst folgende Informationen geprüft werden:

1. Welche Zahlenbereiche besitzen die Koordinaten?
2. Welche Einheit wird verwendet?
3. Welches CRS nennen Datenquelle und Metadaten?
4. Passt der räumliche Gültigkeitsbereich des CRS zum Untersuchungsgebiet?
5. Wurde das CRS nur zugewiesen oder wurden die Daten tatsächlich transformiert?

## Beispiele für die Wahl eines CRS
{: id="kurze-übung"}

### 1. Koordinaten zuordnen

Zwei Beispieldatensätze beschreiben jeweils einen Punkt in der Nähe von Marburg. An den Zahlen lässt sich eine erste Vermutung prüfen:

* **A · `(8.77, 50.81)`** passt zu östlicher Länge und nördlicher Breite in Grad.
* **B · `(483000, 5629000)`** passt zu einem Rechts- und Hochwert in Metern, etwa in einem UTM-System.

Für eine verlässliche Kartendarstellung brauchen wir für jeden Datensatz die Achsenreihenfolge, die Einheit und das in der Quelle dokumentierte CRS. Bei UTM gehören auch Zone, Halbkugel und Referenzsystem dazu.

### 2. Ein CRS auswählen

| Zweck | Begründete Wahl für dieses Beispiel |
|---|---|
| Weltweite GPS-Beobachtungen als Länge und Breite speichern | **WGS 84 (EPSG:4326)** beschreibt Positionen weltweit in Grad. |
| Entfernungen zwischen Untersuchungsflächen rund um Marburg berechnen | **ETRS89 / UTM Zone 32N (EPSG:25832)** verwendet Meter. Marburg liegt innerhalb dieser Zone, wo die Projektion Strecken nur wenig verzerrt. |
| Eine Hintergrundkarte aus üblichen Webkartenkacheln darstellen | **Web Mercator (EPSG:3857)** ist auf die Darstellung solcher Kartenkacheln abgestimmt. Für eine Entfernungsmessung um Marburg eignet sich die regionale Projektion besser. |

### 3. Projektionen vergleichen

Im [Vergleich der Kartenprojektionen](#jede-kartenprojektion-verzerrt) vergrößert World Mercator die eingezeichnete Referenzfläche bei 70° Nord gegenüber der am Äquator. Equal Earth erhält das Flächenverhältnis, dabei verändern sich die Formen der Umrisse. Wer die Größen verschiedener Länder vergleichen möchte, kann daher eine flächentreue Karte verwenden. Aus den gezeichneten Flächen auf einer Mercator-Karte lässt sich dieser Vergleich nicht zuverlässig ablesen.

In den Kartendaten der Folien ist Afrika rund **14-mal so groß wie Grönland**. In World Mercator erscheinen beide auf der Karte ähnlich groß. Equal Earth gibt das Flächenverhältnis wieder. [Kartenvergleich aus den Folien]({{ '/slides/unit09/assets/afrika-groenland-projektionen.png' | relative_url }})

### 4. Stationsabstand Firmaneiplatz–Neuhöfe
{: id="stationsabstand-firmaneiplatz-neuhöfe"}

**Einzelarbeit.** Wählen Sie selbst zwei Koordinatensysteme aus. Wie gut eignet sich jedes, um auf der Karte die Luftlinie zwischen den [Stationen Firmaneiplatz und Neuhöfe]({{ '/assets/pdfs/Geodaten_Slides_Unit09.pdf' | relative_url }}#page=28) bei Marburg (50,81° N, 8,77° O) zu messen?

Öffnen Sie in der [ArcGIS-Übersicht „Unterstützte Kartenprojektionen“](https://doc.esri.com/de/arcgis-pro/latest/help/mapping/properties/list-of-supported-map-projections.html) die zum jeweiligen System gehörende Projektion. Bei UTM ist das die [transversale Mercator-Projektion](https://doc.esri.com/de/arcgis-pro/latest/help/mapping/properties/transverse-mercator.html). Lesen Sie unter „Verzerrung“ nach, wo die Projektion Strecken dehnt oder staucht.

Notieren Sie für jedes System **Name, Urteil und eine kurze Begründung**. Wenn Angaben fehlen, halten Sie fest, was Sie noch klären müssten.

**Freiwillige Vertiefung.** Bei Bedarf finden Sie auf [EPSG.io](https://epsg.io/) das Einsatzgebiet („Area of use“) und die Einheit („Unit“) des jeweiligen Systems.

Anschließend diskutieren wir Ihre Ergebnisse im Plenum.

<details markdown="block">
<summary>Beispiel für zwei Systeme und Kontrollwert anzeigen</summary>

Die Luftlinie auf dem WGS-84-Erdellipsoid beträgt rund **3 752,5 m**. Für dieselben Stationskoordinaten ergeben sich in zwei verschiedenen Kartengittern folgende Abstände.

| Koordinatensystem | Abstand im Kartengitter | Urteil für diese Strecke |
|---|---:|---|
| [ETRS89 / UTM 32N (EPSG:25832)](https://epsg.io/25832) | 3 751,0 m | **Geeignet.** Marburg liegt nahe der Zonenmitte bei 9° O. Die Strecke ist im Gitter nur rund 1,5 m kürzer. |
| [Web Mercator (EPSG:3857)](https://epsg.io/3857) | 5 929,0 m | **Ungeeignet.** Die [Streckendehnung in Web Mercator](https://doc.esri.com/de/arcgis-pro/latest/help/mapping/properties/mercator.html#web-mercator-koordinatensystem) nimmt mit der Entfernung vom Äquator zu. Bei Marburg ist die Strecke rund 58 % länger. |

Beide Systeme verwenden Meter. Entscheidend ist die **Längenverzerrung am Messort**. [Balkendiagramm auf Folie 29]({{ '/assets/pdfs/Geodaten_Slides_Unit09.pdf' | relative_url }}#page=29)

</details>

## Zusammenfassung

* Ein Koordinatenreferenzsystem legt fest, wie Koordinaten mit Positionen auf der Erde verknüpft werden.
* Bei der Übertragung der gekrümmten Erdoberfläche auf eine Ebene entstehen immer Verzerrungen.
* Geographische CRS verwenden Winkelkoordinaten; projizierte CRS verwenden lineare Koordinaten.
* WGS 84 ist ein global verbreitetes Referenzsystem; UTM arbeitet mit regionalen Zonen.
* EPSG-Codes identifizieren Koordinatenreferenzsysteme eindeutig.
* Das geeignete CRS hängt von Untersuchungsgebiet, Fragestellung und gewünschter Berechnung ab.
* Beim Zuweisen eines CRS bleiben Koordinatenwerte gleich; beim Transformieren werden sie umgerechnet.
* CRS-Angaben sollten aus verlässlichen Metadaten übernommen und nicht durch Ausprobieren geraten werden.
