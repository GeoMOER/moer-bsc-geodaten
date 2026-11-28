---
title: Automatische Zählung von Tropennächten
published: true
toc: true
header:
  image: assets/images/unit08/DataSwamp_Stage08.png
  image_description: "Streuobstwiese"
  caption: "Image: ulrichstill [CC BY-SA 2.0 DE] via [wikimedia.org](https://commons.wikimedia.org/wiki/File:Tuebingen_Streuobstwiese.jpg)"
---
<script src="https://cdn.datacamp.com/datacamp-light-latest.min.js"></script>

Stellen Sie sich folgendes Szenario vor: 
Sie bekommen den Auftrag, für einen Online-Auftritt die Temperatur-Minima und Maxima der letzten Tage im Zeitverlauf darzustellen - und zwar jeden Tag neu. Dazu soll ein Script erstellt werden, welches automatisch täglich angestoßen wird. Die Sensoren ermitteln Ihnen in diesem Gedankenspiel ihre Werte direkt. Zudem soll in der Übersicht eine Warnung erscheinen. In unserem Beispiel sind die Warnstufen nur ein **Beispiel, nicht amtlich**. Für die Warnung zählen nur die **letzten Tage**: 2 Tropennächte in Folge ergeben Warnstufe 1 (Achtung, die Bevölkerung hatte schon unter der Hitze zu leiden), 3 in Folge Warnstufe 2 (vermutlich größere gesundheitliche Schwierigkeiten im Stadtgebiet).
 
 
 
# Übung: Eine kleine Daten-Pipeline für Kenntage
 
Jeden Tag kommt **ein neues Datenpaket** vom Mikroklima-Messnetz. Ein Paket besteht aus **8 Messwerten eines Tages** (alle 3 Stunden, 0 bis 21 Uhr). Alle Tage davor sind schon vorhanden und schon ausgewertet. Eine **Pipeline** macht jedes Mal dieselben Schritte, ohne dass jemand klickt.
 
<!--
**Paket annehmen → bereinigen → Tmax und Tmin bestimmen → an die bisherigen Tage anhängen → Kenntage zählen → Warnstufe entscheiden**
--> 
 
Die Daten sind erfunden (Julitage). Die Schwellen für Kenntage entsprechen dem DWD (Sommertag: Tmax ≥ 25 °C, Tropennacht: Tmin ≥ 20 °C, Frosttag: Tmin < 0 °C). Hier gilt als Vereinfachung: Tmax ist der höchste, Tmin der niedrigste Wert des Pakets.
 
---
 
### Runde 1: Die Pipeline läuft
 
Im Skript stehen die **bisherigen Tage** (`_bisher`, Tag 1 bis 11) und das **neue Paket** von heute (`paket`, Tag 12). Die Pipeline bestimmt daraus Tmax und Tmin, hängt den neuen Tag an und zählt. Im Diagramm ist der neue Tag der dicke Punkt.
 
Klicken Sie auf „Run“ und lesen Sie die Zahlen. Ändern Sie dann im Paket den Wert von 3 Uhr (die zweite Zahl, die 21) auf 17 und führen Sie das Skript erneut aus. Die übrigen Zeilen müssen Sie nicht anfassen.
 
<div data-datacamp-exercise data-lang="r" data-height="auto">
<code data-type="pre-exercise-code"># no pec</code>
<code data-type="sample-code">
# die Temperaturen der vergangenen Tage wurden schon ausgewertet
ttag_max_bisher <- c(24, 27, 29, 31, 33, 30, 26, 22, 28, 33, 35)
tnacht_min_bisher <- c(15, 16, 18, 19, 20, 21, 17, 14, 17, 20, 22)

# NEUES Paket von heute 
paket <- c(22, 21, 22, 27, 30, 32, 28, 24)
ttag_neu <- max(paket[c(1:3, 7:8)])
tnacht_neu <- min(paket[c(1:3, 7:8)])
  
tmax <- c(ttag_max_bisher, ttag_neu)
tmin <- c(tnacht_min_bisher, tnacht_neu)
 
 
# Kenntage zählen
sommertage    <- sum(tmax >= 25, na.rm = TRUE)
tropennaechte <- sum(tmin >= 20, na.rm = TRUE)
 
cat("Heute: Tmax", max(paket), "| Tmin", min(paket), "\n")
cat("Sommertage:", sommertage, "\n")
cat("Tropennächte:", tropennaechte, "\n")
 
# Diagramm (dicker Punkt = neuer Tag)
plot(tmax, type = "b", col = "red", ylim = range(tmax, tmin, na.rm = TRUE),
     xlab = "Tag", ylab = "Temperatur in °C")
lines(tmin, type = "b", col = "blue")
abline(h = 20, lty = 2)
points(length(tmin), tmin[length(tmin)], pch = 19, cex = 2, col = "blue")
 
# AUFGABE: Ändern Sie oben im paket die 21 (3 Uhr) auf 17.
</code>
</div>
---
 
### Runde 2: Das neue Paket ist fehlerhaft
 
Heute kommt ein Paket mit einem **Fehlwert**: Der Sensor hat um 12 Uhr `-999` gesendet. Führen Sie das Skript einmal unverändert aus. Was stimmt nicht (Tmin? Frosttage? Diagramm)?
 
Nur das **neue** Paket muss geprüft werden, die bisherigen Tage sind schon sauber. Eine der folgenden Zeilen löst das Problem sauber:
 
- A: `paket[paket == -999] <- 0`
- B: `paket[paket == -999] <- NA`
- C: `paket <- paket[paket != -999]`
> Diskussion in der Klasse
 
 
Tippen Sie die richtige Zeile an einer passenden Stelle ins Script. Die Reihenfolge entscheidet. Ist ein Wert unbekannt, ist auch Tmax und Tmin dieses Tages unbekannt, und die Zählung überspringt den Tag (`na.rm = TRUE`).
 
<div data-datacamp-exercise data-lang="r" data-height="auto">
<code data-type="pre-exercise-code"># no pec</code>
<code data-type="sample-code">tmax_bisher <- c(24, 27, 29, 31, 33, 30, 26, 22, 28, 33, 35)
tmin_bisher <- c(15, 16, 18, 19, 20, 21, 17, 14, 17, 20, 22)

# NEUES Paket von heute (Tag 12): um 12 Uhr kam -999
paket <- c(22, 21, 22, 27, -999, 32, 28, 24)
 
ttag_neu <- max(paket[c(1:3, 7:8)])
tnacht_neu <- min(paket[c(1:3, 7:8)])
  
tmax <- c(ttag_max_bisher, ttag_neu)
tmin <- c(tnacht_min_bisher, tnacht_neu)
 
  
 
sommertage    <- sum(tmax >= 25, na.rm = TRUE)
tropennaechte <- sum(tmin >= 20, na.rm = TRUE)
frosttage     <- sum(tmin < 0, na.rm = TRUE)
 
cat("Heute: Tmax", max(paket), "| Tmin", min(paket), "\n")
cat("Sommertage:", sommertage, "\n")
cat("Tropennächte:", tropennaechte, "\n")
cat("Frosttage:", frosttage, "\n")
 
n    <- length(tmin)
 
# Diagramm: nur die letzten 7 Tage
tage <- (n - 6):n
plot(tage, tmax[tage], type = "b", col = "red", ylim = c(10, 36),
       xlab = "Tag", ylab = "°C", main = paste("Stand: Tag", n))
lines(tage, tmin[tage], type = "b", col = "blue")
abline(h = 20, lty = 2)
</code>
<div data-type="hint">Bereinigen kommt immer vor dem Rechnen, also vor der Zeile mit max() und min(). Frage: Welche Zeile markiert den Fehlwert als unbekannt?</div>
</div>
---
 