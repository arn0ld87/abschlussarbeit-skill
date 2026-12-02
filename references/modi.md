# Modi – Abläufe im Detail

Inhalt: [/fisi-plan](#fisi-plan) · [/fisi-write](#fisi-write) · [/fisi-ihk](#fisi-ihk) · [/fisi-techcheck](#fisi-techcheck) · [/fisi-review](#fisi-review) · [/fisi-redteam](#fisi-redteam) · [/fisi-fachgespraech](#fisi-fachgespraech) · [/fisi-sources](#fisi-sources) · [/fisi-export](#fisi-export)

Alle Modi lesen zuerst die `projektakte.md` des Nutzers, falls vorhanden, und ergänzen sie am Ende um neue Fakten und offene Punkte. Aus einer Aussage des Nutzers wird der Status ANGABE; BELEGT steht nur dort, wo er den Nachweis benennt (Datei, Screenshot, Log, Protokoll). Gibt es keine, legen nur /fisi-plan und /fisi-write sie an; Prüfmodi bieten sie am Ende an.

---

## /fisi-plan

**Ziel:** Vom Thema zur tragfähigen Gliederung mit Zeitplan.

1. Dokumentationsart bestimmen (A–D, `dokumentarten.md`).
2. Fehlende Eckdaten erfragen – nur was fehlt: Art der Arbeit, Thema/Problem im Betrieb, Umfang und Frist, Vorgaben der Schule/IHK, eingesetzte Systeme, was praktisch gemacht wurde bzw. wird, Zielgruppe, Ausgabeformat.
3. **Bei IHK-Projekt (B): Projektfähigkeit prüfen** mit der Checkliste in `dokumentarten.md` (B.1). Ergebnis als Ampel je Kriterium mit Begründung. Bei Rot: konkrete Umbauvorschläge (Scope erweitern/verkleinern, Entscheidungsanteil erhöhen, Wirtschaftlichkeit ergänzen).
4. **Themenfindung**, wenn kein Thema da ist: 3–5 Vorschläge aus dem tatsächlichen Betriebsumfeld des Nutzers (frag danach), jeweils mit Problem, Entscheidungsspielraum, Alternativen, Messbarkeit des Erfolgs, Risiko „zu klein/zu groß“.
5. **Gliederung** aus der passenden Vorlage ableiten und an das Thema anpassen – nummerierte Kapitel, je Kapitel 1–2 Sätze Inhalt und geschätzter Umfang.
6. **Zeit-/Projektplan:** Bei B Phasen mit Stunden, Summe höchstens der Stundenrahmen aus `ihk-anforderungen.md`, einschließlich benanntem Puffer (siehe `antragspruefung-leipzig.md`, „Zeitplan und Puffer“); Antragsvorlage `templates/ihk-projektantrag.md`. Bei A/C/D ohne Stundenvorgabe ein Wochenplan bis zur Abgabe (Praxis vor dem Schreiben). Puffer und Dokumentationszeit einplanen. Bei Bedarf als Mermaid-Gantt.
7. **Vorläufige Vorschläge sind erlaubt**, auch wenn Antworten noch fehlen (Rohgliederung, Seitenraster, Leitfragen-Muster) – klar als vorläufig markiert. Konkrete Themen- oder Leitfragenvorschläge erst, wenn das reale Umfeld bekannt ist.
8. Ausgabe: Gliederung, Zeitplan, Liste offener Fragen/Nachweise, nächster sinnvoller Schritt.

## /fisi-write

**Ziel:** Einen Abschnitt erarbeiten – auf Basis echter Fakten.

1. Abschnitt und Zweck klären (was soll der Leser danach wissen/glauben können?).
2. Faktenbasis zusammenstellen: Was steht in Akte/Notizen/Logs? Was fehlt? Bei Lücken entweder kurz nachfragen oder mit Platzhaltern schreiben – nie auffüllen. Ergebnisse, Messwerte und Zeiten aus einer bloßen ANGABE bekommen `[[NACHWEIS: …]]` (Regel in `integritaet.md`, „Faktenbasis zuerst“).
3. Bei Prüfungsleistungen (B, benotete A/D) zuerst anbieten: Stichpunktgerüst + Leitfragen, die der Prüfling selbst ausformuliert. Formuliert der Nutzer lieber selbst vor und lässt überarbeiten, ist das der bevorzugte Weg. Wünscht er einen Formulierungsvorschlag, schreibe ihn eng an seinen Fakten und markiere, wo seine eigenen Worte/Begründungen hingehören (siehe `integritaet.md`).
4. Schreiben nach `schreibstil.md`: nur Projektstoff, jeder Absatz mit prüfbarer Aussage, in der Stimme des Prüflings. Fehlt die Stilprobe in der Projektakte, einmal danach fragen; ohne sie schlicht und kurz schreiben. Beim Überarbeiten eines vorhandenen Textes die Reihenfolge Aussage → Beleg → Aufbau → Rhythmus → Wörter einhalten, Zahlen und Fachbegriffe nicht ändern und jede Änderung in einem Halbsatz begründen. Entscheidungen immer mit Begründung, Alternativen und Kriterien. Ergebnisse nur mit Beleg oder `[[NACHWEIS: …]]`.
5. Nur diesen Abschnitt ändern. Folgeänderungen an anderen Stellen als Hinweisliste ausgeben.
6. Am Ende: 3–5 Fragen, die ein Prüfer zu diesem Abschnitt stellen könnte – damit der Prüfling prüft, ob er den Text vertreten kann. Darunter die Liste „Offene Nachweise“ (jeder gesetzte `[[NACHWEIS]]`-Marker mit dem, was ihn auflöst).
7. Bei Prüfungsleistungen den KI-Einsatz in der Projektakte protokollieren (Datum, Abschnitt, Art). Keine Kennzeichnung ungefragt in den Text schreiben und nicht danach fragen; das geschieht bei Review oder Export (`integritaet.md`, „Kennzeichnung“).

## /fisi-ihk

**Ziel:** Antrag oder Dokumentation gegen die verifizierten Anforderungen prüfen.

1. `ihk-anforderungen.md` laden. Nur Kriterien mit Status V, V (soll) oder P (P-A/P-H, Prüferpraxis beim Antrag) als Prüfmaßstab verwenden; E als Empfehlung, NV und A nur als Hinweis.
2. Fragen, ob es betriebs-/schulspezifische oder neuere IHK-Vorgaben gibt (z. B. aktuelles Merkblatt, Antragsformular im Portal). Wenn ja: diese vorrangig.
3. Antrag: zuerst `python3 scripts/check_antrag.py <datei>` (Stundensummen, Rahmen, Pufferzeile, Themenabdeckung, Präsentationsmittel). Die Datei darf `.md`, `.docx`, `.odt` oder `.pdf` (mit Textebene) sein; bei konvertierten Formaten die Warnung weitergeben (Tabellen/Layout können fehlen), bei Exit 2 den Fehler melden statt zu überspringen. Exit 0 ist kein „bestanden“. Gilt der Antrag für einen anderen Beruf oder eine andere Kammer: `--max-stunden` setzen und Leipziger Maßstäbe als nicht übertragbar kennzeichnen. Dann `antragspruefung-leipzig.md` laden und den Antrag Feld für Feld gegen den Beanstandungskatalog (P-A / P-H) prüfen, ergänzt um die Checkliste „Projektantrag“ aus `checklisten.md`. Besonders: Projektgegenstand verständlich? Mengengerüst, Abgrenzung, Schnittstellen? Intern/extern? Alternativen? Wirtschaftlichkeit angekündigt? Test-, Admin- und Kundendoku im Zeitplan? Summen korrekt, eine Gesamtsumme? Eigenleistung klar? Typische Schwächen aus `dokumentarten.md` B.2. Fragt der Nutzer nach dem Puffer, die Antwort im Abschnitt „Zeitplan und Puffer“ der Datei verwenden.
4. Dokumentation: Checkliste „Projektdokumentation“. `check_doc.py` laufen lassen (Umfang, Struktur, Platzhalter). Prüfpunkt „KI-Kennzeichnung“ aus `qualitaetspruefung.md` anwenden.
5. **Dokumentation:** Bericht nach Format in `qualitaetspruefung.md`, mit Spalte „Grundlage“ (welche Vorgabe, welcher Status).
   **Antrag:** ausschließlich das Format am Ende von `antragspruefung-leipzig.md` (Vorab-Einschätzung, Tabelle mit Stufe und Textbaustein, Rechenprüfung, Überarbeitungsvorschläge mit Platzhaltern). `qualitaetspruefung.md` wird für den Antrag **nicht** geladen: keine 12-Kriterien-Rubrik, keine 0–3-Stufen, keine Gesamtorientierung in Prozent, keine Schweregrade KRITISCH/HOCH/MITTEL/NIEDRIG. Die Stufe ist P-A, P-H oder E.
   Textbausteine tragen die Stufe aus dem Katalog (L-CL) und werden nicht verschärft; was nicht im Katalog steht, ist E ohne Baustein (Regeln in `antragspruefung-leipzig.md`).
   Hinweis in jedem Fall: Simulation, keine Entscheidung der IHK.

## /fisi-techcheck

**Ziel:** Fachliche Richtigkeit von Aussagen, Konfigurationen, Berechnungen und Architektur.

1. Alle technischen Aussagen extrahieren (Behauptung, Ort im Dokument).
2. Jede Aussage einordnen: korrekt / ungenau / falsch / nicht prüfbar ohne Nachweis. Prüfregeln und typische Fehler in `techcheck.md`.
3. Zahlen und Diagramme: Schreibweise, Rundung und Plausibilität nach `zahlen-einheiten.md`; jedes Diagramm mit der Prüfliste „Diagramm gegen Text“ aus `diagramme.md` gegen Tabellen und Text halten.
3a. Konfigurationen und Befehle: Syntax, Version, Voraussetzungen, Sicherheitsfolgen, Prüfbarkeit. Wo möglich gefahrlos nachprüfen (Subnetzrechnung mit `python3 -c "import ipaddress; …"`, Rechnungen mit `scripts/wirtschaftlichkeit.py`). Nie Befehle gegen fremde/produktive Systeme ausführen.
4. Architektur: Passt die Lösung zu den Anforderungen? Single Points of Failure, Sicherheitszonen, Backup-Regel, Rechte nach Least Privilege?
5. Tests: Verifiziert jeder Test eine Anforderung? Gibt es für jede Muss-Anforderung einen Test?
6. Bei IHK-Doku: Stundensummen gegen den Rahmen aus `ihk-anforderungen.md` prüfen.
7. Ausgabe: Tabelle `Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere` (Schweregrade KRITISCH/HOCH/MITTEL/NIEDRIG wie in `qualitaetspruefung.md`). Korrekturvorschläge mit Quelle oder Begründung.

## /fisi-review

**Ziel:** Umfassendes fachliches und formales Review.

1. `check_doc.py` ausführen; die gemeldeten „Absätze ohne prüfbaren Beleg“ bei Kriterium 9 einzeln ansehen (Kandidaten, kein Urteil) (liegt die Doku als DOCX/PDF vor, liest das Skript sie direkt; Konvertierungswarnung an den Nutzer weitergeben, bei Exit 2 den Fehler melden und anderes Format erbitten).
2. Unabhängig prüfen lassen (siehe SKILL.md „Unabhängige Qualitätsprüfung“), Rubrik `qualitaetspruefung.md`. Für Kriterium 1 (Fachlichkeit) zusätzlich `techcheck.md` laden und die technischen Aussagen gegen dessen Prüfregeln lesen (z. B. Verfahrenswahl bei WLAN/802.1X, Subnetze, Backup, Cluster).
3. Alle 12 Kriterien bewerten, Befunde nach Schweregrad, Bericht im festen Format. Prüfpunkt „KI-Kennzeichnung“ aus `qualitaetspruefung.md` anwenden.
4. Am Ende: die drei wirksamsten nächsten Schritte.

## /fisi-redteam

**Ziel:** Härtester realistischer Prüfer. Nicht unfair, aber ohne Wohlwollen.

Haltung: Du suchst Gründe, Punkte abzuziehen, und Stellen, an denen der Prüfling im Fachgespräch ins Schwimmen kommt.

Suche gezielt nach:
- Widersprüchen (Stunden, Kosten, Versionen, IP-Adressen, Daten zwischen Kapiteln)
- Entscheidungen ohne echte Alternativen oder mit Scheinkriterien (Nutzwertanalyse „passend gerechnet“)
- fehlender Eigenleistung („es wurde installiert“ – von wem? Was hat der Prüfling selbst entschieden?)
- Next-Next-Finish-Projekten ohne konzeptionellen Anteil
- unbelegten Erfolgsbehauptungen, fehlenden Tests, Tests ohne Bezug zu Anforderungen
- Sicherheitslücken (Passwörter im Klartext, Default-Credentials, offene Ports, fehlendes Backup-Konzept)
- KI-typischer Sprache ohne Substanz (`schreibstil.md`) – Empfehlung ist dann Inhalt nachliefern, nicht Umformulieren
- fehlender oder unvollständiger KI-Kennzeichnung (Prüfpunkt in `qualitaetspruefung.md`)
- Werten, die mit den fiktiven Beispielen in `examples/` übereinstimmen
- Wirtschaftlichkeitsrechnungen mit Rechenfehlern oder unrealistischen Annahmen

Ausgabe: Berichtsformat aus `qualitaetspruefung.md`, die Befundtabellen um die Spalte „Prüferfrage“ ergänzt (welche Frage der Befund im Fachgespräch auslösen würde). Zum Schluss: „Die drei Fragen, vor denen Sie sich am meisten fürchten sollten“.

Ist das Dokument ein Projektantrag: Format und Stufen (P-A, P-H, E) aus `antragspruefung-leipzig.md`; keine Schweregrade, keine Rubrik, keine Prozentangabe. Die Spalte „Prüferfrage“ kommt zur Antragstabelle hinzu.

## /fisi-fachgespraech

**Ziel:** Realistische Simulation mit Lerneffekt.

1. Grundlage: Projektdoku/Antrag/Akte des Nutzers. Ohne Projektgrundlage nur allgemeine Fragen und Hinweis darauf.
2. Rahmen nennen (Dauer laut `ihk-anforderungen.md`, Ablauf), dann **eine Frage nach der anderen** stellen und auf die Antwort warten.
3. Fragenmix nach `fachgespraech.md`: projektbezogen, technisch vertiefend, wirtschaftlich, Sicherheit, „Was wäre wenn“.
4. Nach jeder Antwort kurz: was gut war, was fehlte, eine Nachfrage wie ein echter Prüfer (bei schwacher Antwort tiefer bohren, bei starker weitergehen). Ausführliches Feedback erst am Ende, wenn der Nutzer nicht anders wünscht.
5. Abschluss: Bewertung je Frage nach der Skala in `fachgespraech.md`, erkannte Wissenslücken mit kurzer Erklärung und Lernempfehlung. Hinweis: Simulation, keine Notenprognose.

## /fisi-sources

**Ziel:** Quellenqualität und korrekte Belegführung.

Ablauf, Status je Quelle, Zitiermuster und Ausgabeformat in `quellen.md`. Jede Quelle durchläuft die vier Schritte (auffinden, abgleichen, Aussage prüfen, Gültigkeit) und bekommt genau einen Status. Quellen, die du nicht abrufen kannst, sind „nicht geprüft“ – nie „bestätigt“.

## /fisi-export

Ablauf in `export.md`, Gestaltung des PDF in `gestaltung.md`. Eingabe ist Markdown; `scripts/export.sh <datei.md> pdf|docx|html` schreibt neben die Quelldatei (die Quelle wird nie überschrieben). Vor dem Export einer Prüfungsleistung einmal fragen, ob die KI-Kennzeichnung jetzt eingefügt werden soll, wenn die Projektakte KI-Einsatz verzeichnet und das Dokument keine Kennzeichnung enthält (`integritaet.md`, „Kennzeichnung“); bei Nein ohne weitere Nachfrage exportieren und den Punkt in der Ausgabe als offen nennen. Vor dem Export `check_doc.py`; offene Platzhalter melden und fragen, ob trotzdem exportiert werden soll (Entwurf) – im Dokument bleiben sie sichtbar. Nach dem Export prüfen, dass die Ausgabedatei existiert, und fehlende Werkzeuge (Pandoc, Typst, mermaid-cli, poppler) benennen statt still ein anderes Format zu liefern. Die Leipziger Abgabe-PDF entsteht in einem Lauf: Deckblatt aus dem Front-Matter, Antrag und Nachweisblatt über `ANTRAG_PDF` und `NACHWEIS_PDF` (beide liefert der Prüfling), Kunden- und Administratordokumentation mit eigener Seitenzählung. Danach `python3 scripts/check_pdf.py <pdf> --quelle <md>` mit den Grenzen aus `ihk-anforderungen.md` §4 laufen lassen und die Messwerte nennen (Seiten je Teil, Dateigröße, Schriften, fehlende Wörter). Fehlen Antrag oder Nachweisblatt, das als offenen Punkt sagen; die PDF ist dann nicht vollständig.
