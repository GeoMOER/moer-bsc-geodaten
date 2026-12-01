---
title: Automatische Zählung von Tropennächten II
published: true
toc: true
header:
  image: assets/images/unit08/DataSwamp_Stage08.png
  image_description: "Streuobstwiese"
  caption: "Image: ulrichstill [CC BY-SA 2.0 DE] via [wikimedia.org](https://commons.wikimedia.org/wiki/File:Tuebingen_Streuobstwiese.jpg)"
---

<script src="https://cdn.datacamp.com/datacamp-light-latest.min.js"></script>
 
# Übung: Eine kleine Daten-Pipeline für Kenntage, Teil 2
 
In Teil 1 hat die Pipeline ein neues Paket angenommen, bereinigt und ausgewertet. Jetzt soll sie selbst entscheiden, ob gewarnt wird.
 
 
### Runde 3: Wenn … dann … sonst
 
Die Pipeline kann jetzt Pakete annehmen, bereinigen, auswerten und anhängen. Als Nächstes soll sie **selbst entscheiden**: Ist die Lage kritisch, ja oder nein? Dafür gibt es `if … else` („wenn … dann … sonst“).
 
**3a: Eine Entscheidung mit zwei Ausgängen.** Der Computer prüft die Bedingung in der Klammer. Stimmt sie, läuft der erste Block, sonst der zweite. Führen Sie das Skript aus und ändern Sie dann im Paket die 21 auf 17.
 
<div data-datacamp-exercise data-lang="r" data-height="auto">
<code data-type="pre-exercise-code"># no pec</code>
<code data-type="sample-code">
t_max_bisher <- c(24, 27, 29, 31, 33, 30, 26, 22, 28, 33, 35)
tnacht_min_bisher <- c(15, 16, 18, 19, 20, 21, 17, 14, 17, 20, 22)
#
# NEUES Paket von heute
paket <- c(22, 21, 22, 27, 30, 32, 28, 24)
paket[paket == -999] <- NA
tmax_neu <- max(paket)
tnacht_neu <- min(paket[c(1:2, 8)])
#
tmax <- c(t_max_bisher, tmax_neu)
tmin <- c(tnacht_min_bisher, tnacht_neu)
#
sommertage    <- sum(tmax >= 25, na.rm = TRUE)
tropennaechte <- sum(tmin >= 20, na.rm = TRUE)
#
cat("Heute: Tmax", tmax_neu, "| Tmin Nacht ", tnacht_neu, "\n")
cat("Sommertage:", sommertage, "\n")
cat("Tropennächte:", tropennaechte, "\n")
n    <- length(tmin)
# NEU: Warnung nach mehreren Tropennächten
t3 <- tmin[n]
t2 <- tmin[n-1]
text <- paste("Stand: Tag", n)
if (all(c(t2, t3) >= 20)) {
 text <- paste("Tag ", n, " Warnstufe 1")
}
# Diagramm: nur die letzten 7 Tage
tage <- (n - 6):n
plot(tage, tmax[tage], type = "b", col = "red", ylim = c(10, 36),
       xlab = "Tag", ylab = "°C", main = text)
lines(tage, tmin[tage], type = "b", col = "blue")
abline(h = 20, lty = 2)
</code>
<div data-type="hint">Die Bedingung in der Klammer prüft die Tmin von gestern und heute. Welche Zahl im paket entscheidet darüber, ob der Wert von heute über oder unter 20 liegt?</div>
</div>



**3b: Mehrere Ausgänge.** Mit `else if` lassen sich weitere Fälle anhängen. Der Computer prüft von oben nach unten und nimmt die **erste** Bedingung, die stimmt. Danach wird nicht weitergeprüft.

```r
if(Bedingung 1 prüfen){
     mache das eine 
} else if (Bedingung 2 prüfen) {
     mache das andere
} else {
     wenn beides nicht passt, mache etwas ganz anderes
}
```

 
Die Funktion `warnstufe()` schaut auf die **Tmin der letzten drei Tage** (`t1` vorvorgestern, `t2` gestern, `t3` heute). `all(c(t2, t3) >= 20)` bedeutet: Alle genannten Werte sind mindestens 20.
 
- **Warnstufe 1:** gestern und heute sind Tropennächte
- **Lücke:** Fehlt einer der drei Werte (`NA`), ist das Ergebnis `unbekannt`
- **Warnstufe 2:** alle drei Tage sind Tropennächte
- sonst: `keine Warnung`

Die Fälle stehen hier absichtlich nicht in der richtigen Reihenfolge.

Überlegen Sie, in welcher Reihenfolge der Computer die Fälle prüfen muss, und formulieren Sie die Bedingungen.

<!-- Lösung für die Kursleitung (nicht veröffentlichen):
warnstufe <- function(t1, t2, t3) {
  if (anyNA(c(t1, t2, t3))) {
    "unbekannt"
  } else if (all(c(t1, t2, t3) >= 20)) {
    "Warnstufe 2"
  } else if (all(c(t2, t3) >= 20)) {
    "Warnstufe 1"
  } else {
    "keine Warnung"
  }
}
Hinweis: Die Lücke steht zuerst, weil if (NA) einen Fehler ergibt (z. B. all(c(22, NA) >= 20)). Stufe 2 steht vor Stufe 1, weil wer drei Tropennächte hat auch gestern und heute erfüllt. -->