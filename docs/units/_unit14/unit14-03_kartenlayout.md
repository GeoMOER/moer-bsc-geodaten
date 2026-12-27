---
title: Eine Karte erstellen
published: true
toc: true
header:
  image: assets/images/unit14/DataSwamp_Stage14.png
  image_description: "Fertig gestaltete thematische Karte mit Höhenrelief, Flusslauf und kartographischen Nebenelementen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

> **Verbindlicher Praxisweg:** Die [QGIS-Kurzcheckliste für Unit 14]({{ '/material/qgis-kernpfade.html#unit14' | relative_url }}) bündelt Arbeitskopie, Klassifikationsvergleich, Layoutkontrolle, Export und Partnercheck. Das neue Anlegen eines Layouts bleibt Vertiefung.

## Kartenansicht und Kartenlayout

[![Beispiel eines fertigen A4-Kartenlayouts: dokumentierte Feuersalamander-Nachweise bei Marburg sind nach Geländehöhe klassifiziert; Titel, Legende, Maßstab, Quellen und Untersuchungsgebiet sind gemeinsam sichtbar.]({{ '/assets/data/marburg/abschlusskarte_beispiel.png' | relative_url }})]({{ '/assets/data/marburg/abschlusskarte_beispiel.png' | relative_url }})

*Die Beispielkarte lässt sich für die Kontrolle der Details in voller Auflösung öffnen.*

In der QGIS-Kartenansicht untersuchen und bearbeiten wir Layer. Für ein fertiges Kartenprodukt benötigen wir zusätzlich ein **Kartenlayout**.

Das Layout legt unter anderem fest:

* Seitenformat und Ausrichtung,
* Größe und Ausschnitt der Karte,
* Titel und erläuternde Texte,
* Legende,
* Maßstabsangabe,
* Quellen und Urheberschaft sowie
* Exportformat und Auflösung.

Eine gute Karte ist nicht die Kartenansicht mit möglichst vielen zusätzlichen Elementen. Sie ist eine gezielt gestaltete Antwort auf eine Frage.

## Zweck und Zielgruppe festlegen

Bevor Sie ein Layout anlegen, beantworten Sie:

1. Welche Frage soll die Karte beantworten?
2. Für wen ist die Karte bestimmt?
3. Welche Vorkenntnisse besitzt die Zielgruppe?
4. Wo wird die Karte verwendet – Bildschirm, Bericht, Poster oder Präsentation?
5. Welche Informationen sind dafür unbedingt notwendig?

Unsere Beispielkarte richtet sich an fachlich interessierte Personen ohne detaillierte Kenntnis des Datensatzes. Sie soll zeigen:

> **Wo liegen die dokumentierten Beobachtungen, und welchen Höhenklassen sind sie zugeordnet?**

## Karteninhalt vorbereiten

Bereiten Sie die Kartenansicht vor dem Layout vor:

* nur benötigte Layer sichtbar,
* eindeutige Layernamen,
* passende Symbolisierung,
* begründete Klassifizierung,
* geeignete Layerreihenfolge,
* sinnvolle Beschriftungen,
* gewünschter Kartenausschnitt und
* korrektes Projekt-CRS.

Unnötige Layer sollten nicht allein deshalb sichtbar bleiben, weil sie im Projekt vorhanden sind.

## Vorbereitetes Drucklayout verwenden

Für die gemeinsame Sitzung öffnen Sie `unit14_start.qgz` aus dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) und speichern sofort eine Arbeitskopie als `unit14_abschluss.qgz` im selben Hauptordner. Das vorhandene Layout `abschlusskarte_unit14` verwendet die vorbereitete Auswahl mit gültigen Höhenwerten aus `ersatz/unit14_results.gpkg`.

1. Öffnen Sie nach der [Klassifizierung]({{ '/unit14/unit14-02_klassifizierung.html' | relative_url }}#klassifizierung-in-qgis) über **Projekt → Layouts** das Layout `abschlusskarte_unit14`. Es ist bereits im A4-Querformat eingerichtet.
2. Wählen Sie den Titel an. Ändern Sie unter **Elementeigenschaften** den Text, etwa in „Feuersalamandernachweise bei Marburg nach Geländehöhe“. Prüfen Sie, ob der Titel in den Rahmen passt.
3. Das Textfeld **Klassifizierung wählen und begründen** ist unabhängig von der Legende. Ersetzen Sie es durch „Gleiche Intervalle · 5 Klassen“ oder „Quantile · 5 Klassen“, passend zu Ihrer tatsächlich gewählten Methode.
4. Wählen Sie die Legende an. Prüfen Sie unter **Elementeigenschaften → Legendenelemente** die fünf Farben und Grenzen. Falls noch das einfache Symbol erscheint, aktualisieren Sie den Eintrag des Punktlayers. Behalten Sie nur den Höhenlayer in der Legende. Geben Sie ihm eine lesbare Bezeichnung mit der Einheit m.
5. Kontrollieren Sie Ausschnitt, Maßstabsbalken, Quellenblock und die Hinweise auf 35 dargestellte und 21 ausgelassene Nachweise. Speichern Sie die Arbeitskopie.

[Weiter zum Export](#export)

**Freiwillige Vertiefung mit eigenen Ergebnissen.** Wählen Sie im Layer `unit13_results.gpkg/gbif_mit_hoehe` zunächst `"hoehe_m" IS NOT NULL` aus und exportieren Sie nur diese Auswahl nach `data_output/unit14_results.gpkg` als `gbif_mit_hoehe_final`. Ersetzen Sie dann die Datenquelle des vorbereiteten Punktlayers durch diesen Layer und prüfen Sie Karte, Legende und die angegebenen Recordzahlen. Der ursprüngliche Unit-13-Layer mit den fehlenden Werten bleibt erhalten.

<a id="neues-drucklayout-anlegen"></a>

### Ein neues Drucklayout anlegen – Vertiefung

Die folgenden Schritte zum vollständigen Neuanlegen eines Layouts dienen als Nachschlagewerk und freiwillige Vertiefung:

1. Öffnen Sie **Projekt → Neues Drucklayout**.
2. Geben Sie einen eindeutigen Namen ein, beispielsweise `abschlusskarte_unit14`.
3. Wählen Sie in den Seiteneigenschaften das vorgegebene Format, zum Beispiel A4.
4. Entscheiden Sie zwischen Hoch- und Querformat passend zur Form des Untersuchungsgebiets.
5. Speichern Sie das QGIS-Projekt.

Das Drucklayout ist Bestandteil des QGIS-Projekts. Ein Projekt kann mehrere Layouts enthalten. Die folgenden Abschnitte erklären seine Bestandteile ausführlich; in der gemeinsamen Sitzung dienen sie als Checkliste für das bereits vorhandene Layout.

## Kartenelement hinzufügen

1. Wählen Sie **Karte hinzufügen**.
2. Ziehen Sie auf der Seite einen Rahmen für das Kartenelement auf.
3. Passen Sie Ausschnitt und Maßstab innerhalb dieses Elements an.
4. Prüfen Sie, ob das gesamte relevante Untersuchungsgebiet sichtbar ist.
5. Lassen Sie ausreichend Platz für Titel, Legende und Quellenangaben.

Das Kartenelement zeigt einen Ausschnitt des QGIS-Projekts. Änderungen an Layern oder Symbolisierung können sich deshalb im Layout aktualisieren.

Wenn das Layout weitgehend fertig ist, können Layer und Stile für das Kartenelement gesperrt werden. Prüfen Sie anschließend trotzdem, ob spätere Änderungen bewusst übernommen werden sollen.

## Kartenausschnitt und Maßstab

Der Ausschnitt entscheidet, was Teil der Aussage ist.

Ein guter Ausschnitt:

* zeigt alle für die Frage relevanten Daten,
* vermeidet große informationsleere Flächen,
* bietet ausreichend räumlichen Kontext und
* passt zum Seitenformat.

Je kleiner der Kartenmaßstab, desto größer ist das dargestellte Gebiet und desto weniger Details bleiben erkennbar. Symbole und Beschriftungen müssen deshalb bei der endgültigen Layoutgröße geprüft werden.

## Titel

Der Titel soll die wichtigste Aussage oder Frage der Karte benennen.

Wenig aussagekräftig:

> Karte Unit 14

Aussagekräftiger:

> Dokumentierte Feuersalamander-Beobachtungen nach Höhenlage im Raum Marburg

Ein Untertitel kann Zeitraum, Datenstand oder Untersuchungsgebiet ergänzen. Titel und Untertitel dürfen jedoch nicht mehr versprechen, als die Daten tatsächlich zeigen.

Vermeiden Sie deshalb Formulierungen wie **„Verbreitung der Art“**, wenn lediglich dokumentierte Beobachtungen dargestellt werden.

## Legende

Die Legende erklärt Symbole, Farben und Klassen. Sie sollte nur Inhalte enthalten, die zum Verständnis der Karte benötigt werden.

Überarbeiten Sie automatisch erzeugte Legenden:

* technische Dateinamen durch fachliche Begriffe ersetzen,
* nicht sichtbare oder selbsterklärende Layer entfernen,
* Einheiten ergänzen,
* Klassengrenzen verständlich runden,
* Reihenfolge an die Kartenlogik anpassen und
* unnötige Überschriften vermeiden.

Für die Karte mit gleichen Intervallen beginnt die Legende beispielsweise mit „178,5 bis 207,6 m“ und „über 207,6 bis 236,7 m“. Die Beschriftung ist gerundet.

Die Legende soll die tatsächliche Symbolisierung exakt wiedergeben.

## Maßstab

Ein grafischer **Maßstabsbalken** ermöglicht das Abschätzen von Entfernungen. Er ist mit einem bestimmten Kartenelement verknüpft und passt sich dessen Maßstab an.

Prüfen Sie:

* passende Einheit, zum Beispiel Kilometer,
* leicht lesbare Segmentwerte,
* ausreichenden Kontrast,
* angemessene Größe und
* korrekte Verknüpfung mit dem Kartenelement.

Eine numerische Maßstabsangabe wie `1 : 100.000` ist bei unveränderter Ausgabegröße hilfreich, kann aber durch nachträgliches Skalieren der Karte ungültig werden. Ein grafischer Maßstab wird gemeinsam mit der Karte skaliert.

## Nordpfeil

Ein Nordpfeil zeigt die Orientierung der Karte. Er ist sinnvoll, wenn:

* die Karte gedreht wurde,
* Norden nicht offensichtlich oben liegt,
* die Zielgruppe Orientierungshilfe benötigt oder
* das Kartenprodukt dies ausdrücklich verlangt.

Bei einer kleinen, ungedrehten Standardkarte mit Norden oben kann ein Nordpfeil redundant sein. Er ist kein automatisches Qualitätsmerkmal.

Wenn Sie ihn verwenden:

* verknüpfen Sie ihn mit dem richtigen Kartenelement,
* wählen Sie eine schlichte Form,
* stellen Sie ihn nicht größer als die Hauptinformation dar und
* prüfen Sie die korrekte Orientierung.

## Quellenangabe und Urheberschaft

Eine Karte muss erkennen lassen, woher ihre Daten stammen.

Nennen Sie mindestens:

* Datenquelle beziehungsweise Herausgeber,
* Datenstand, soweit relevant,
* Lizenz oder vorgeschriebene Namensnennung,
* Hintergrundkartendienst, falls verwendet,
* eigene Bearbeitung,
* Erstellungsdatum und
* Autorin oder Autor, wenn gefordert.

Beispielstruktur:

```text
Daten: GBIF.org ([Download-Datum]); DGM: [Herausgeber, Datenstand];
Schutzgebiete: [Herausgeber, Datenstand].
Bearbeitung: [Name], [Datum].
```

Übernehmen Sie die konkrete Zitierempfehlung und Lizenzangabe aus den Metadaten. Eine bloße Angabe wie „Quelle: Internet“ ist nicht ausreichend.

## CRS und Projektion angeben

Das verwendete CRS kann in der Quellen- oder Methodenangabe genannt werden, besonders wenn:

* räumliche Messungen dargestellt werden,
* mehrere Karten verglichen werden,
* eine fachliche Dokumentation gefordert ist oder
* die Projektion die sichtbare Form deutlich beeinflusst.

Ein EPSG-Code allein ist für viele Zielgruppen wenig verständlich. Kombinieren Sie ihn gegebenenfalls mit dem Namen des Koordinatenreferenzsystems.

### Freiwilliger Vergleich mit Unit 09

Eine modellierte Wegkreuzung bei 8,77° Ost und 50,81° Nord hat zwei je 50 m lange Schenkel mit den Anfangsrichtungen 45° und 135° gegen geografisch Nord. Der Ausgangswinkel ist 90°. Welches Gitter bewahrt ihn?

![Gleiche modellierte Kreuzung bei Marburg. Im UTM-Gitter beträgt der Winkel rund 90 Grad, in der flächentreuen Vergleichsprojektion 56,2 Grad.]({{ '/assets/images/unit14/wegkreuzung.svg' | relative_url }})

Das lokale UTM-Gitter erhält den Winkel hier praktisch vollständig. Im flächentreuen Gitter EPSG:6933 ergibt sich in der Karte ein Winkel von rund 56,2°. Die Aussage zur Winkeltreue gilt lokal an der Kreuzung. Sie garantiert keine unverzerrten Flächen oder Strecken über das ganze Kartenblatt.

## Koordinatengitter und Übersichtskarte

Ein Koordinatengitter oder eine zusätzliche Übersichtskarte kann die Orientierung verbessern. Beide Elemente benötigen jedoch Platz und erhöhen die Komplexität.

Verwenden Sie sie nur, wenn sie eine konkrete Frage beantworten:

* Wo liegt das Untersuchungsgebiet in Hessen oder Deutschland?
* Welche Koordinaten besitzt ein Kartenbereich?
* Muss eine Position ohne weitere Software bestimmbar sein?

Für eine einfache Abschlusskarte sind diese Elemente optional.

## Visuelle Hierarchie im Layout

Nicht nur die Layer, sondern auch die Layoutelemente benötigen eine Hierarchie.

Eine mögliche Reihenfolge der Aufmerksamkeit:

1. Karte und Hauptthema,
2. Titel,
3. Legende,
4. räumliche Orientierung,
5. Quellen- und Methodenangaben.

Hilfreich sind:

* ausreichend Weißraum,
* klare Ausrichtung von Elementen,
* wenige Schriftgrößen,
* einheitliche Schriftfamilie,
* zurückhaltende Rahmen und
* kurze Texte.

Ein Element sollte nicht allein durch Schatten, Rahmen oder kräftige Farbe hervorgehoben werden, wenn es fachlich unwichtig ist.

## Lesbarkeit prüfen

Betrachten Sie die Karte in ihrer tatsächlichen Ausgabegröße.

Prüfen Sie:

* Sind Titel und Legende ohne Vergrößerung lesbar?
* Lassen sich alle Symbolklassen unterscheiden?
* Sind Punkte oder Linien zu klein?
* Verdecken sich Beschriftungen?
* Ist der Hintergrund zu dominant?
* Bleiben wichtige Unterschiede in Graustufen oder bei eingeschränktem Farbsehen erkennbar?
* Sind Einheiten und Quellen vollständig?

Bitten Sie nach Möglichkeit eine andere Person, die Kernaussage der Karte ohne zusätzliche Erklärung zu beschreiben.

## Export

QGIS kann Layouts unter anderem als PDF, SVG oder Bilddatei exportieren.

### PDF

Geeignet für:

* Berichte,
* Druck,
* Weitergabe eines vollständigen Kartenprodukts.

Vektorelemente können dabei scharf skalierbar bleiben, sofern sie nicht als Raster ausgegeben werden.

### PNG

Geeignet für:

* Präsentationen,
* Webseiten,
* schnelle Vorschau.

Exportieren Sie das PNG in der gemeinsamen Sitzung mit **150 dpi**. Das genügt für Bildschirmdarstellung und hält den Export zügig. Für eine spätere druckfähige Ausgabe können beispielsweise **300 dpi** sinnvoll sein.

Wählen Sie im Layout **Als PDF exportieren** und danach **Als Bild exportieren** mit dem Dateityp PNG. Verwenden Sie diese beiden Pfade im Arbeitsordner.

```text
figures/abschlusskarte_unit14.pdf
figures/abschlusskarte_unit14.png
```

Öffnen Sie beide Dateien außerhalb von QGIS in der vorgesehenen Größe. Lassen Sie eine zweite Person ohne Erklärung eine Punktfarbe deuten und Methode, Einheit und Auslassungen nennen. Übernehmen Sie eine begründete Korrektur. Speichern Sie die Arbeitskopie, exportieren und öffnen Sie beide Dateien erneut. Halten Sie die Änderung und eine Aussagegrenze in `documentation/unit14.txt` fest. [Vollständiger Workflow und Qualitätskontrolle]({{ '/unit14/unit14-05_workflow.html' | relative_url }})

## Häufige Probleme

| Problem | Wirkung | Verbesserung |
|---|---|---|
| Titel benennt nur das Thema | Aussage bleibt unklar | räumliche Frage oder Inhalt konkret benennen |
| automatische Legende bleibt unverändert | Dateinamen und unnötige Layer sichtbar | Legende fachlich überarbeiten |
| zu viele Kartenelemente | Hauptkarte wird klein und unruhig | nur funktional notwendige Elemente verwenden |
| Nordpfeil dominiert | Dekoration konkurriert mit Daten | verkleinern oder weglassen |
| Maßstabsbalken mit ungeeigneter Einheit | schwer interpretierbare Werte | Kilometer oder Meter passend wählen |
| Quellen fehlen | Datenherkunft nicht nachvollziehbar | Quellen- und Lizenzangaben ergänzen |
| Schrift erst beim Zoomen lesbar | Karte funktioniert in Ausgabegröße nicht | tatsächliche Größe prüfen |
| Export wird nicht geöffnet | abgeschnittene oder fehlende Elemente bleiben unbemerkt | Exportdatei kontrollieren |

<a id="kurze-übung"></a>

## Am Marburger Beispiel

Steht über fünf gleich breiten Wertebereichen noch „Quantile“, führt die Karte in die Irre. Vergleichen Sie den Text mit der gewählten Methode und den tatsächlichen Grenzen. Korrigieren Sie das Layout, speichern Sie das Projekt und prüfen Sie beide neuen Dateien.

## Zusammenfassung

* Das Drucklayout überführt die QGIS-Kartenansicht in ein fertiges Kartenprodukt.
* Zweck, Zielgruppe und Ausgabeformat bestimmen die Gestaltung.
* Titel und Legende müssen die tatsächliche fachliche Aussage verständlich benennen.
* Maßstabsbalken, Nordpfeil, Gitter und Übersichtskarte werden nach Funktion eingesetzt.
* Datenquellen, Lizenz und Bearbeitung müssen nachvollziehbar angegeben werden.
* Weißraum, Ausrichtung und visuelle Hierarchie verbessern die Lesbarkeit.
* PDF- und Bildexport müssen nach dem Erstellen in der endgültigen Größe geprüft werden.

## Weiterführende Informationen

* [QGIS-Dokumentation: Überblick über das Drucklayout](https://docs.qgis.org/latest/en/docs/user_manual/print_layout/overview_layout.html)
* [QGIS-Dokumentation: Legenden im Drucklayout](https://docs.qgis.org/latest/en/docs/user_manual/print_layout/layout_items/layout_legend.html)
* [QGIS-Dokumentation: Maßstabsbalken](https://docs.qgis.org/latest/en/docs/user_manual/print_layout/layout_items/layout_scale_bar.html)
* [QGIS-Dokumentation: Karten exportieren](https://docs.qgis.org/latest/en/docs/user_manual/print_layout/create_output.html)
