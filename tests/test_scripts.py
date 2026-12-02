#!/usr/bin/env python3
"""Regressionstests für die Skripte. Aufruf: python3 tests/test_scripts.py"""
import json
import subprocess
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "tests" / "fixtures"


def check(name):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(FIX / name), "--json"],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def wirt(*args):
    return subprocess.run([sys.executable, str(ROOT / "scripts/wirtschaftlichkeit.py"), *args],
                          capture_output=True, text=True, check=True).stdout


class CheckDoc(unittest.TestCase):
    def test_techfehler(self):
        r = check("techfehler-doku.md")
        self.assertTrue(any(s["expected"] == 41 for s in r["sum_mismatches"]), "Zeitplan-Summe 41≠40")
        self.assertTrue(r["secrets"], "Passwort im Klartext")
        hits = " ".join(p["match"] for p in r["phrases"])
        for w in ["heutigen digitalen welt", "entscheidende rolle", "vollumfänglich", "zukunftssicher"]:
            self.assertIn(w, hits)

    def test_schwacher_antrag(self):
        r = check("schwacher-antrag.md")
        self.assertTrue(any(s["expected"] == 37 for s in r["sum_mismatches"]))

    def test_formmaengel(self):
        r = check("gute-doku-formmaengel.md")
        issues = " ".join(h["issue"] for h in r["heading_issues"])
        self.assertIn("2 → 4", issues)
        self.assertIn("6 → 8", issues)
        self.assertIn("nur ein Unterkapitel", issues)
        fig = " ".join(h["issue"] for h in r["figure_table_issues"])
        self.assertIn("Bild ohne Beschriftung", fig)
        self.assertIn("Abb. 2", fig)
        self.assertEqual(len(r["placeholders"]), 1)
        self.assertFalse(r["sum_mismatches"], "Summe 39 ist korrekt")

    def test_ki_text(self):
        r = check("ki-text-ohne-nachweise.md")
        self.assertGreaterEqual(len(r["unsupported_claims"]), 3)
        self.assertGreaterEqual(len(r["phrases"]), 5)

    def test_beispiele_sauber(self):
        for f in (ROOT / "examples").glob("*.md"):
            out = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(f), "--json"],
                                            capture_output=True, text=True, check=True).stdout)
            self.assertFalse(out["sum_mismatches"], f.name)
            self.assertFalse(out["secrets"], f.name)


def antrag(path, *extra):
    p = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(path), "--json", *extra],
                       capture_output=True, text=True)
    out = json.loads(p.stdout)
    assert out["exit_code"] == p.returncode, "JSON-exit_code muss dem Prozess-Exit-Code entsprechen"
    return p.returncode, out


def doc(path, *extra):
    p = subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(path), "--json", *extra],
                       capture_output=True, text=True)
    return p.returncode, json.loads(p.stdout)


def befund_text(r):
    return " ".join(f["befund"] for f in r["befunde"])


GOOD = (FIX / "antrag-gut-liste.md").read_text(encoding="utf-8")


class CheckAntrag(unittest.TestCase):
    """Befunde, Stufen und Fehlerbehandlung von check_antrag.py (Heuristik, siehe Exit-Code-Vertrag)."""

    def test_listenformat_fehler(self):
        code, r = antrag(FIX / "antrag-listenformat-fehler.md")
        text = befund_text(r)
        self.assertEqual(code, 1)
        self.assertIn("12 h, die Teilaufgaben ergeben 11 h", text)
        self.assertIn("Mehrere Gesamtsummen", text)
        self.assertIn("Feld „7. Anlagen“ ist leer", text)
        stufen = {f["befund"]: f["stufe"] for f in r["befunde"]}
        self.assertEqual(stufen["Feld „7. Anlagen“ ist leer."], "E", "leeres Feld steht nicht im L-CL-Katalog")
        self.assertTrue(all(s == "E" for b, s in stufen.items() if b.startswith("Mehrere Gesamtsummen")))
        for w in ["Mobile Geräte", "Kein Internet/WLAN", "Testdokumentation", "Mengengerüst"]:
            self.assertIn(w, text)
        self.assertEqual(r["gesamt_stunden"], 40)

    def test_puffer_stimmig(self):
        _, r = antrag(FIX / "antrag-listenformat-fehler.md")
        self.assertNotIn("passt nicht zu den Phasen", befund_text(r))

    def test_tabelle_summe(self):
        code, r = antrag(FIX / "schwacher-antrag.md")
        self.assertEqual(code, 1)
        self.assertTrue(any("ergeben 37 h" in f["befund"] for f in r["befunde"]))

    # --- berechtigte Anträge dürfen nichts Schwerwiegendes auslösen ---------------------
    def test_gute_antraege_ohne_befund(self):
        for f in [FIX / "antrag-gut-liste.md", FIX / "antrag-gut-nummeriert.md",
                  ROOT / "examples" / "beispiel-4-projektantrag-logging.md"]:
            for extra in ([], ["--strict"]):
                code, r = antrag(f, *extra)
                self.assertEqual(code, 0, f"{f.name} {extra}: {r['befunde']}")
                self.assertEqual(r["befunde"], [], f.name)

    def test_unter_rahmen_ist_kein_fehler(self):
        for f, h in [(FIX / "antrag-gut-liste.md", 38), (FIX / "antrag-gut-nummeriert.md", 38)]:
            _, r = antrag(f)
            self.assertEqual(r["gesamt_stunden"], h)
            self.assertFalse([b for b in r["befunde"] if b["kategorie"] == "rahmen"])

    def test_profil_und_rahmen_parameter(self):
        code, r = antrag(FIX / "antrag-gut-liste.md", "--max-stunden", "30")
        self.assertEqual(code, 1)
        self.assertIn("überschreitet den Rahmen von 30 h", befund_text(r))
        self.assertIn("IHK zu Leipzig", r["profil"])
        code, r = antrag(ROOT / "examples" / "beispiel-4-projektantrag-logging.md", "--max-stunden", "80")
        self.assertEqual(code, 0)
        txt = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(FIX / "antrag-gut-liste.md")],
                             capture_output=True, text=True).stdout
        self.assertIn("Profil: FISI, IHK zu Leipzig", txt)
        self.assertIn("NICHT „Antrag bestanden“", txt)

    # --- Exit-Code-Vertrag: je Befundkategorie --------------------------------------------
    def _variant(self, old, new, *extra):
        self.assertIn(old, GOOD)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.md"
            p.write_text(GOOD.replace(old, new), encoding="utf-8")
            return antrag(p, *extra)

    def test_exit_rechnen(self):
        for extra in ([], ["--strict"]):
            code, r = self._variant("Analyse – 6 Stunden", "Analyse – 7 Stunden", *extra)
            self.assertEqual(code, 1)
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "rechnen" and f["stufe"] == "P-H"])

    def test_exit_rahmen_keine_stunden(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.md"
            p.write_text("# Antrag\n\nUmfangreiches Projekt ohne Stundenangaben mit Abgrenzung, Schnittstellen, Alternativen.\n", encoding="utf-8")
            code, r = antrag(p)
            self.assertEqual(code, 1)
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "rahmen" and f["stufe"] == "P-A"])

    def test_exit_rahmen_ueberschritten(self):
        p = FIX / "antrag-zu-lang.md"
        p.write_text("# Antrag\n\nPhase A – 30 Stunden\n\n- Aufgabe (30 h)\n\nPhase B – 20 Stunden\n\n- Aufgabe (20 h)\n\nGesamt: 50 Stunden\n", encoding="utf-8")
        try:
            code, r = antrag(p)
            self.assertEqual(code, 1)
            self.assertTrue(any(f["stufe"] == "P-A" and "überschreitet" in f["befund"] for f in r["befunde"]))
        finally:
            p.unlink()

    def test_exit_inhalt_nur_strict(self):
        # Rechnung stimmt, Inhaltsthemen fehlen: P-H-Befunde der Kategorie inhalt
        mini = "# Antrag\n\nAnalyse – 10 Stunden\n\n- Aufgabe (10 h)\n\nGesamt: 10 Stunden\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.md"
            p.write_text(mini, encoding="utf-8")
            code, r = antrag(p)
            self.assertEqual(code, 0, "Inhaltsbefunde ändern den Exit-Code nur mit --strict")
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "inhalt" and f["stufe"] == "P-H"])
            code, r = antrag(p, "--strict")
            self.assertEqual(code, 1)

    def test_exit_praesentation_nur_strict(self):
        old = "Eigener Laptop mit HDMI-Anschluss"
        code, r = self._variant(old, "Smartphone für die Vorführung, Eigener Laptop mit HDMI-Anschluss")
        self.assertEqual(code, 0)
        self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "praesentation" and f["stufe"] == "P-H"])
        code, _ = self._variant(old, "Smartphone für die Vorführung, Eigener Laptop mit HDMI-Anschluss", "--strict")
        self.assertEqual(code, 1)

    def test_exit_text_nur_strict(self):
        old = "externes Kundenprojekt"
        code, r = self._variant(old, "externes externes Kundenprojekt")
        self.assertEqual(code, 0)
        self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "text" and f["stufe"] == "P-H"])
        code, _ = self._variant(old, "externes externes Kundenprojekt", "--strict")
        self.assertEqual(code, 1)

    def test_exit_stufe_e_nie(self):
        # leeres Feld (E) und Zweifel/ODER (E): auch mit --strict kein Exit 1
        for extra in ([], ["--strict"]):
            code, r = self._variant("## 6. Anlagen", "## 6. Leeres Feld\n\n## 6b. Anlagen", *extra)
            self.assertEqual(code, 0)
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "leeres_feld" and f["stufe"] == "E"])
            code, r = self._variant("externes Kundenprojekt", "externes Kundenprojekt (offen ODER intern?)", *extra)
            self.assertEqual(code, 0)
            self.assertTrue([f for f in r["befunde"] if f["stufe"] == "E" and f["kategorie"] == "text"])

    # --- Eingabeformate und Fehlerbehandlung (Exit 2) --------------------------------------
    def test_exit2_eingabefehler(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "bad.md").write_bytes(b"\xff\xfe\x00 kein utf8 \xff")
            (d / "x.xyz").write_text("Text", encoding="utf-8")
            (d / "kaputt.docx").write_bytes(b"das ist keine docx-Datei")
            (d / "kaputt.pdf").write_bytes(b"%PDF-1.4 abgeschnitten")
            for name, wort in [("fehlt.md", "nicht gefunden"), ("bad.md", "UTF-8"), ("x.xyz", "nicht unterstützt"),
                               ("kaputt.docx", "pandoc"), ("kaputt.pdf", "pdftotext")]:
                p = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(d / name)],
                                   capture_output=True, text=True)
                self.assertEqual(p.returncode, 2, name)
                self.assertIn(wort, p.stderr, name)
                self.assertIn("nichts geprüft", p.stderr, name)
                q = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(d / name), "--json"],
                                   capture_output=True, text=True)
                self.assertEqual(q.returncode, 2)
                self.assertEqual(json.loads(q.stdout)["exit_code"], 2)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_docx_eingabe(self):
        with tempfile.TemporaryDirectory() as d:
            docx = Path(d) / "b4.docx"
            subprocess.run(["pandoc", str(ROOT / "examples/beispiel-4-projektantrag-logging.md"), "-o", str(docx)], check=True)
            code, r = antrag(docx)
            self.assertEqual(code, 0)
            self.assertEqual(r["gesamt_stunden"], 40)
            self.assertTrue(r["quelle"]["konvertiert"])
            self.assertEqual(r["quelle"]["format"], "DOCX")
            self.assertTrue(any("Tabellen" in w for w in r["quelle"]["warnungen"]))
            fehler = Path(d) / "f.docx"
            subprocess.run(["pandoc", str(FIX / "antrag-listenformat-fehler.md"), "-o", str(fehler)], check=True)
            code, r = antrag(fehler)
            self.assertEqual(code, 1)

    @unittest.skipUnless(shutil.which("pandoc") and shutil.which("pdftotext") and shutil.which("lualatex"),
                         "pandoc, pdftotext oder lualatex fehlt")
    def test_pdf_eingabe(self):
        with tempfile.TemporaryDirectory() as d:
            pdf = Path(d) / "gut.pdf"
            r = subprocess.run(["pandoc", str(FIX / "antrag-gut-liste.md"), "-o", str(pdf), "--pdf-engine=lualatex",
                                "-V", "mainfont=Libertinus Serif"], capture_output=True, text=True)
            if r.returncode != 0:
                self.skipTest("PDF-Erzeugung nicht möglich: " + r.stderr[:120])
            code, res = antrag(pdf)
            self.assertEqual(res["quelle"]["format"], "PDF")
            self.assertTrue(any("Fließtext" in w for w in res["quelle"]["warnungen"]))
            self.assertEqual(res["gesamt_stunden"], 38)
            self.assertEqual(code, 0, res["befunde"])


class CheckDocFormate(unittest.TestCase):
    """Eingabeformate und Exit-Code-Vertrag von check_doc.py."""

    def test_exit_vertrag(self):
        code, r = doc(FIX / "techfehler-doku.md")
        self.assertEqual(code, 0, "Befunde ändern den Exit-Code ohne --strict nicht")
        code, r = doc(FIX / "techfehler-doku.md", "--strict")
        self.assertEqual(code, 1, "Geheimnis im Klartext + --strict")
        code, r = doc(FIX / "gute-doku-formmaengel.md", "--strict")
        self.assertEqual(code, 1, "ein offener Platzhalter + --strict")
        code, r = doc(ROOT / "examples/beispiel-1-backup-pbs.md", "--strict")
        self.assertEqual(code, 0)

    def test_exit2(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "x.xyz").write_text("Text", encoding="utf-8")
            (d / "kaputt.pdf").write_bytes(b"%PDF-1.4 abgeschnitten")
            for name in ["fehlt.md", "x.xyz", "kaputt.pdf"]:
                p = subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(d / name)],
                                   capture_output=True, text=True)
                self.assertEqual(p.returncode, 2, name)
                self.assertIn("nichts geprüft", p.stderr)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_docx(self):
        with tempfile.TemporaryDirectory() as d:
            docx = Path(d) / "t.docx"
            subprocess.run(["pandoc", str(FIX / "techfehler-doku.md"), "-o", str(docx)], check=True)
            code, r = doc(docx)
            self.assertEqual(code, 0)
            self.assertTrue(r["quelle"]["konvertiert"])
            self.assertTrue(r["secrets"], "Klartext-Passwort auch nach DOCX-Konvertierung gefunden")

    @unittest.skipUnless(shutil.which("pandoc") and shutil.which("pdftotext") and shutil.which("lualatex"),
                         "pandoc, pdftotext oder lualatex fehlt")
    def test_pdf(self):
        with tempfile.TemporaryDirectory() as d:
            pdf = Path(d) / "t.pdf"
            r = subprocess.run(["pandoc", str(FIX / "techfehler-doku.md"), "-o", str(pdf), "--pdf-engine=lualatex",
                                "-V", "mainfont=Libertinus Serif"], capture_output=True, text=True)
            if r.returncode != 0:
                self.skipTest("PDF-Erzeugung nicht möglich: " + r.stderr[:120])
            code, res = doc(pdf)
            self.assertEqual(code, 0)
            self.assertEqual(res["quelle"]["format"], "PDF")
            self.assertTrue(res["secrets"])


class Wirtschaftlichkeit(unittest.TestCase):
    def test_amort(self):
        self.assertIn("10.00 Monate", wirt("amort", "--investition", "3710", "--einsparung", "385", "--laufend", "14.02"))

    def test_keine_amortisation(self):
        self.assertIn("Keine monetäre Amortisation", wirt("amort", "--investition", "1000", "--einsparung", "10", "--laufend", "20"))

    def test_nwa(self):
        out = wirt("nwa", str(ROOT / "examples/beispiel1-nwa.csv"))
        self.assertIn("**8.40**", out)
        self.assertIn("**6.85**", out)

    def test_nwa_gewichte(self):
        p = FIX / "nwa-falsch.csv"
        p.write_text("Kriterium;Gewicht;A;B\nX;50;5;6\nY;40;7;3\n", encoding="utf-8")
        try:
            self.assertIn("WARNUNG", wirt("nwa", str(p)))
        finally:
            p.unlink()

    def test_kosten(self):
        self.assertIn("3.710,00 €", wirt("kosten", "--posten", "P:40h*15", "M:4h*55", "HW:2890"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
