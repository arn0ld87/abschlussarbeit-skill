# AGENTS.md

Pflegeanleitung für Agenten, die an diesem Repository arbeiten. `CLAUDE.md` verweist nur hierher.

## Was das ist

Quelle des Skills `abschlussarbeit` (FISI-Facharbeit und IHK-Projekt, IHK zu Leipzig). `~/.claude/skills/abschlussarbeit` ist ein Symlink auf dieses Verzeichnis: **Jede Änderung hier ist sofort live** in allen Sitzungen, die den Skill laden. Sprache aller Inhalte: Deutsch.

## Befehle

```bash
python3 tests/test_scripts.py                          # alle Skript-Regressionstests (unittest)
python3 tests/test_scripts.py CheckDoc.test_formmaengel # einzelner Test (Klasse.Methode)
python3 scripts/check_antrag.py <antrag> [--max-stunden N] [--strict] [--json]
python3 scripts/check_doc.py <doku> [--min-pages N] [--max-pages N] [--strict] [--json]
python3 scripts/wirtschaftlichkeit.py amort --investition 3710 --einsparung 385 --laufend 14.02
python3 scripts/wirtschaftlichkeit.py nwa examples/beispiel1-nwa.csv
scripts/export.sh <datei.md> docx|pdf|html              # braucht pandoc; PDF über PDF_ENGINE=lualatex|xelatex, TEXBIN=<bin-Ordner>, FORCE=1 ersetzt Ausgabe
scripts/dist.sh                                         # Upload-Paket ../abschlussarbeit.zip (ohne Laufarchiv, Caches, Git)
```

Externe Werkzeuge nur für Nicht-Markdown-Eingaben: `pandoc` (DOCX/ODT/RTF/HTML), `pdftotext` aus poppler (PDF mit Textebene).

## Architektur

- `SKILL.md` ist der Einstieg (Frontmatter mit `name`/`description` steuert das Triggern). Sie verweist auf `references/*.md`, die je Modus nur bei Bedarf geladen werden; welche Referenz zu welchem Modus gehört, steht in der Modus-Tabelle in `SKILL.md` und im Detail in `references/modi.md`. Wer eine Referenz umbenennt oder hinzufügt, muss beide Tabellen nachziehen.
- `commands/fisi-*.md` sind dünne Slash-Command-Wrapper, die nur den jeweiligen Modus des Skills aufrufen.
- `references/ihk-anforderungen.md` ist die einzige Quelle für IHK-Zahlen und -Fristen, jeweils mit Status V / V (soll) / P / E / A / NV. `references/antragspruefung-leipzig.md` enthält den Leipziger Beanstandungskatalog (P-A/P-H). Rohquellen dazu liegen in `research/`; neue Vorgaben kommen nur mit Fundstelle und Status hinein.
- `scripts/`: `check_antrag.py` und `check_doc.py` teilen sich den Lader `_textload.py` (Formatkonvertierung). **Exit-Code-Vertrag** (in den Tests festgeschrieben): 0 = keine Befunde der geprüften Art, nie „bestanden“; 1 = Befund (bei `check_doc.py` nur mit `--strict`); 2 = nichts geprüft (Datei fehlt, Format oder Konverter fehlt, PDF ohne Textebene). `--json` liefert `exit_code`, `profil`, `quelle` und Befunde mit `kategorie`.
- `templates/` (ausfüllbare Vorlagen) und `examples/` (vier ausdrücklich **fiktive** Lernbeispiele) dienen als Muster; `tests/test_scripts.py` prüft, dass die Beispiele keine Summenfehler oder Geheimnisse enthalten.
- `evals/evals.json` (Szenarien mit Prüfkriterien) und `evals/trigger.json` (Trigger-Set). Die Ergebnisse der Läufe liegen in `tests/runs/<szenario>/`, die Auswertung in `tests/TESTBERICHT.md`.

## Pflegeregeln (aus README)

- Nach Skriptänderungen `python3 tests/test_scripts.py` ausführen.
- Nach größeren Änderungen an `SKILL.md` oder den Referenzen die Szenarien aus `evals/evals.json` erneut laufen lassen und `tests/TESTBERICHT.md` fortschreiben; Versionseintrag in `CHANGELOG.md`.
- Die Grundsätze des Skills (nichts erfinden, Platzhalter `[[OFFEN|NACHWEIS|QUELLE|PRÜFEN: …]]`, Vorgaben nur mit Beleg) gelten auch für Änderungen an Referenzen und Beispielen.

## Nicht Teil des Skills

- Der Skill-Ordner enthält keine Projekte. Probeläufe und Arbeitsmaterial des Nutzers liegen daneben, zum Beispiel `../Projekt/bfwtest/` (IHK-Projekt „Monitoring BFW-Labor“ mit eigener `HANDOFF.md` und `projektakte.md`).
- Das Paket entsteht nur über `scripts/dist.sh`, nie über ein von Hand getipptes `zip`.
- Arbeitsbranch statt `main`: `~/.claude/skills/abschlussarbeit` zeigt auf dieses Verzeichnis, der ausgecheckte Stand ist also sofort in allen Sitzungen wirksam.
