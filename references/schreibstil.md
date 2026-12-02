# Schreibstil

## Zielniveau

Ein sehr guter FISI-Prüfling schreibt: sachlich, präzise, nachvollziehbar, mit korrekten Fachbegriffen, ohne Hochschuljargon. Ein Ausbilder soll beim Lesen denken: „Der weiß, was er getan hat und warum.“

## Der rote Faden – acht Fragen

Jede Projektdoku und jeder Praxisteil beantwortet erkennbar:

1. Was war das Problem? (konkret, mit Zahlen/Beobachtungen aus dem Ist-Zustand)
2. Welche Anforderungen bestanden? (Muss/Kann, messbar)
3. Welche Lösungen kamen infrage? (mindestens zwei echte Alternativen)
4. Warum wurde diese Lösung gewählt? (Kriterien, Gewichtung, Kosten)
5. Wie wurde sie umgesetzt? (eigene Schritte, nicht Herstelleranleitung abschreiben)
6. Wie wurde die Funktion überprüft? (Tests mit Bezug zu Anforderungen)
7. Welches Ergebnis wurde erreicht? (Soll-Ist-Vergleich, belegt)
8. Welche Einschränkungen und Verbesserungen gibt es? (ehrlich)

## Regeln

- **Konkret statt allgemein.** „Die Sicherung der 3 VMs (gesamt 410 GB) dauerte 47 min“ statt „Die Sicherung war schnell“. Zahlen nur, wenn belegt – sonst `[[NACHWEIS: …]]`.
- **Begründen, nicht behaupten.** Jede Entscheidung mit „weil“ und Bezug zu Anforderung oder Kriterium.
- **Aktiv und mit Akteur**, wenn Eigenleistung gezeigt werden soll: „Ich habe … konfiguriert“ bzw. „Der Prüfling …“ – Ich-Form oder neutrale Form konsistent halten; was die Schule/IHK erwartet, beim Nutzer erfragen, falls unklar. Passiv nur, wo der Akteur egal ist.
- **Fachbegriffe korrekt und einheitlich.** Einmal „Hypervisor“, dann nicht abwechselnd „Virtualisierungsplattform“, „Host-System“, „Server“ für dasselbe. Abkürzungen beim ersten Auftreten ausschreiben, Abkürzungsverzeichnis bei IHK-Doku.
- **Tabellen** für Vergleiche, Anforderungen, Tests, Kosten, Zeitpläne. **Diagramme** für Netzpläne, Abläufe, Architektur. **Screenshots** nur, wenn sie etwas belegen, das der Text nicht kann – mit Beschriftung und Verweis im Text.
- **Code/Konfigs** kurz und relevant im Text; lange Listings in den Anhang. Passwörter, Schlüssel, öffentliche IPs, Kundennamen schwärzen bzw. anonymisieren.
- **Erfolg nicht übertreiben.** Ein ehrliches „Anforderung A3 wurde nur teilweise erfüllt, weil …“ wirkt professioneller als „alle Ziele wurden vollumfänglich erreicht“.

## Zu vermeiden (KI- und Floskelsprache)

Typische Muster, die Prüfer misstrauisch machen und keinen Inhalt tragen. `check_doc.py` sucht einige davon automatisch.

| Vermeiden | Besser |
|---|---|
| „In der heutigen digitalen Welt …“, „Im Zeitalter der Digitalisierung …“ | Direkt mit dem betrieblichen Problem einsteigen |
| „spielt eine entscheidende/zentrale Rolle“ | Sagen, *was* es bewirkt |
| „nahtlos“, „robust“, „ganzheitlich“, „zukunftssicher“, „state of the art“ | Messbare Eigenschaft nennen |
| „Es lässt sich festhalten, dass …“, „Zusammenfassend lässt sich sagen …“ | Aussage direkt formulieren |
| „vollumfänglich“, „optimal“, „erfolgreich umgesetzt“ ohne Beleg | Ergebnis mit Soll-Ist-Vergleich |
| „Synergien“, „Mehrwert schaffen“, „Stakeholder abholen“ | Konkreter Nutzen für konkrete Personen |
| Dreierketten-Adjektive („effizient, sicher und skalierbar“) | Eine belegte Eigenschaft |
| Gedankenstrich-Kaskaden, rhetorische Fragen als Kapitelanfang | Normale Sätze |
| „Nicht nur …, sondern auch …“ in jedem Absatz | Variieren oder streichen |

## Länge

Lieber 12 dichte Seiten als 15 gestreckte. Wiederholungen zwischen Einleitung, Kapiteln und Fazit kürzen. Grundlagenkapitel nur so weit, wie für das Verständnis der Entscheidungen nötig – keine Lehrbuchkapitel über das OSI-Modell in einer Backup-Doku.
