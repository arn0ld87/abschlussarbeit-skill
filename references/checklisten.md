# Prüfchecklisten

Formale Zahlenwerte (Stunden, Seiten, Fristen, Minuten) nicht hier, sondern aus `ihk-anforderungen.md` mit Status übernehmen. Kennzeichnung: **[V]** = durch verifizierte Vorgabe gedeckt (siehe Referenz), **[E]** = Empfehlung/bewährte Praxis.

## Projektantrag (IHK)

- [ ] [V] Mindestinhalt nach VO § 20: Ausgangssituation, Projektziel, Zeitplanung
Kennzeichnung ergänzt: **[P-A]** / **[P-H]** = Prüferpraxis Leipzig (Ablehnungsgrund / Hinweis), Katalog und Textbausteine in `antragspruefung-leipzig.md`.
- [ ] [V/NV] Alle Felder des Portalformulars ausgefüllt (Pflicht ist V, die Feldliste selbst ist NV – vom Prüfling aus dem Portal holen); kein Feld leer (z. B. Anlagen)
- [ ] [P-H] Projekttitel passt zum Projektziel; nennt Problem/Ziel, nicht nur Produkt
- [ ] [P-H] Durchführungszeitraum passt zum Stundenumfang
- [ ] [P-A] Projektgegenstand verständlich (zwei Sätze: was existiert am Ende?)
- [ ] [V] Reales Projekt; keine Aufgabe, die Ungelernte nach kurzer Einweisung erledigen könnten (L-FISI) – **Hauptmaßstab**; die Erfahrungswerte in `dokumentarten.md` B.2 dienen nur zur Begründung
- [ ] [P-H] Ist-Zustand konkret: Systeme, Mengengerüst (Nutzer, Geräte, Datenvolumen), Probleme mit Zahlen; künftige Nutzer und ihre Anforderungen genannt
- [ ] [P-H/P-A] Abgrenzung vorhanden (was gehört dazu, was nicht); bei Teilprojekten mit Schnittstelle zu den anderen Teilen
- [ ] [P-H] Projektschnittstellen betrachtet (technisch, personell, organisatorisch)
- [ ] [P-H] Internes oder externes Projekt benannt
- [ ] [E] Ziel messbar formuliert, möglichst mit Ausgangs- und Zielwert
- [ ] [P-H] Alternativbetrachtung: Varianten oder Begründung, warum eine vorhandene Lösung nicht genügt; bei vorgegebener Lösung begründen
- [ ] [V] Zeitplanung mit Phasen und Stunden, Summe höchstens 40 h (VO § 20) – Überschreitung ist [P-A]; [E] Rahmen sinnvoll ausschöpfen
- [ ] [P-H] Teil- und Phasensummen rechnerisch korrekt (`check_antrag.py`); eine eindeutige Gesamtsumme, Puffer innerhalb des Rahmens
- [ ] [P-A] Gliederung der Phasen nachvollziehbar (Analyse, Konzept, Umsetzung, Test, Übergabe, Dokumentation), Aufgaben als Stichpunkte
- [ ] [P-H] Testdokumentation angekündigt; Admin-/Benutzerdokumentation angekündigt und im Zeitplan sichtbar (oder Verzicht begründet)
- [ ] [E] Planung, Test, Übergabe und Dokumentation angemessen im Zeitplan
- [ ] [E] Eigenleistung abgegrenzt (wer macht was)
- [ ] [P-H] Wirtschaftliche Betrachtung angekündigt (Kosten-Nutzen, Amortisation) und in der Beschreibung erwähnt
- [ ] [V] Präsentationsmittel angegeben, falls im Formular gefordert; [P-H] keine Smartphones/Tablets, kein Internet/WLAN eingeplant
- [ ] [P-H] Rechtschreibung und Grammatik
- [ ] [E] Keine Zweifelssätze und keine „ODER“-Varianten im Antragstext (nicht im L-CL-Katalog, daher E ohne Baustein)
- [ ] [E] FISI-Bezug klar (Systemintegration, nicht Softwareentwicklung)
- [ ] [E] Keine vertraulichen Daten (Kundennamen ggf. anonymisieren, Absprache mit Betrieb)

## Projektdokumentation (IHK)

Formales
- [ ] [V] Umfang innerhalb der Vorgabe (Zählweise beachten: inkl./exkl. Anlagen)
- [ ] [V] Deckblatt mit den geforderten Angaben
- [ ] [V] Persönliche Erklärung/Eigenständigkeitserklärung, falls gefordert, unterschrieben
- [ ] [V] KI-Einsatz an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum ausgewiesen und im Literaturverzeichnis als „Hilfsmittel“ aufgeführt (IHK zu Leipzig, L-KI; Prüfpunkt in `qualitaetspruefung.md`)
- [ ] [E] Inhalts-, Abbildungs-, Tabellen-, Abkürzungs-, Quellenverzeichnis
- [ ] [E] Nummerierte Überschriften, Seitenzahlen, Kopf-/Fußzeile
- [ ] [E] Alle Abbildungen/Tabellen beschriftet und im Text referenziert
- [ ] [V] Abgabeformat/-weg (z. B. PDF, Upload) eingehalten

Inhalt
- [ ] [E] Projektumfeld, Ziel, Begründung, Abgrenzung
- [ ] [E] Ist-Analyse mit Fakten
- [ ] [E] Anforderungen (Muss/Kann), messbar
- [ ] [E] Alternativen + Entscheidung (Nutzwertanalyse o. Ä.)
- [ ] [E] Wirtschaftlichkeit/Amortisation nachvollziehbar und korrekt
- [ ] [E] Umsetzung zeigt eigene Arbeit und Entscheidungen im Detail, keine kopierte Herstelleranleitung
- [ ] [E] Tests mit Anforderungsbezug und Nachweisen
- [ ] [E] Übergabe/Abnahme, Kunden- bzw. Admindoku (Anhang)
- [ ] [E] Soll-Ist-Vergleich (Zeit, Kosten, Ziele) mit Begründung der Abweichungen
- [ ] [E] Fazit ehrlich, Ausblick realistisch
- [ ] [E] Abweichungen vom genehmigten Antrag erklärt
- [ ] [E] Keine Passwörter, privaten Schlüssel, ungeschwärzten sensiblen Daten

## Präsentation

- [ ] [V] Dauer gemäß Vorgabe eingeplant (Probe mit Stoppuhr)
- [ ] [V] Zielgruppe bzw. Rolle des Prüfungsausschusses (Kunde, Geschäftsleitung, Projektteam …) vor der Präsentation angegeben und die Präsentation darauf zugeschnitten
- [ ] [V] Keine erneute Verlaufsbeschreibung: Projektumfeld, fachliche Entscheidungen und Handlungen, Ergebnis
- [ ] [P-H] Nur Laptop als Gerät, kein Internet/WLAN, Demos als Aufzeichnung
- [ ] [E] Aufbau: Ausgangslage → Ziel → Entscheidung → Umsetzung (Highlights) → Ergebnis → Fazit
- [ ] [E] Folien unterstützen, nicht vorlesen; max. eine Kernaussage pro Folie
- [ ] [E] Netzplan/Architektur als Grafik; Zahlen aus der Doku identisch
- [ ] [E] Technik vorab getestet, Ausweichplan (PDF auf Stick)

## Schulische Facharbeit

- [ ] Vorgaben der Lehrkraft (Umfang, Form, Abgabe, Zitierweise) erfragt und eingehalten
- [ ] Leitfrage präzise, im Fazit beantwortet
- [ ] Grundlagen auf das Nötige beschränkt
- [ ] Praxisteil reproduzierbar (Versionen, Aufbau)
- [ ] Ergebnisse getrennt von Interpretation
- [ ] Einheitliche Zitierweise, Quellenverzeichnis vollständig

## Technische Dokumentation

- [ ] Zielgruppe, Geltungsbereich, Version, Änderungshistorie
- [ ] Voraussetzungen, Schritte, Prüfschritte, Rollback
- [ ] Keine Geheimnisse im Dokument
- [ ] Verantwortliche und Kontakte
- [ ] Getestet (Schritte von Dritten nachvollzogen?)
