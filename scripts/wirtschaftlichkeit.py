#!/usr/bin/env python3
"""Wirtschaftlichkeitsrechnungen für FISI-Projekte nachrechnen.

Unterbefehle:
  amort  --investition 4200 --einsparung 350 [--laufend 40] [--periode Monat]
         Statische Amortisation: Investition / (Einsparung - laufende Zusatzkosten)
  kosten --posten "Prüfling:40h*15" "Fachgespräche:4h*55" "Hardware:1890"
         Projektkosten aus Posten (Stunden*Satz oder Betrag)
  nwa    datei.csv
         Nutzwertanalyse. CSV: Kriterium;Gewicht;Alternative1;Alternative2;...
         Gewicht in % (Summe 100), Punkte je Alternative.
  tco    --jahre 5 --alt "A:einmalig=5000,jaehrlich=1200" --alt "B:einmalig=0,jaehrlich=2400"
         Gesamtkosten über Zeitraum je Alternative.
  strom  --watt 180 [--stunden 8760] --preis 0.32
         Jährliche Stromkosten.

Alle Ergebnisse sind nur so gut wie die Annahmen – Quellen der Werte im Dokument angeben.
"""
from __future__ import annotations

import argparse
import csv
import math
import re
import sys


def eur(x: float) -> str:
    return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def num(s: str) -> float:
    s = s.strip().replace("€", "").replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    return float(s)


def cmd_amort(a):
    netto = a.einsparung - a.laufend
    print(f"Investition: {eur(a.investition)}")
    print(f"Einsparung je {a.periode}: {eur(a.einsparung)}; zusätzliche laufende Kosten: {eur(a.laufend)}")
    print(f"Netto-Einsparung je {a.periode}: {eur(netto)}")
    if netto <= 0:
        print("Keine monetäre Amortisation (Netto-Einsparung ≤ 0). Qualitative Gründe darstellen.")
        return
    t = a.investition / netto
    print(f"Amortisationsdauer: {t:.2f} {a.periode}e (Formel: {a.investition} / ({a.einsparung} - {a.laufend}))")
    print(f"→ ab {a.periode} {math.ceil(t)} positiv")
    print(f"\n| {a.periode} | kumulierte Einsparung | Saldo |\n|---|---|---|")
    for p in range(0, math.ceil(t) + 2):
        print(f"| {p} | {eur(netto * p)} | {eur(netto * p - a.investition)} |")


def cmd_kosten(a):
    total = 0.0
    print("| Posten | Rechnung | Betrag |\n|---|---|---|")
    for p in a.posten:
        name, expr = p.split(":", 1)
        m = re.fullmatch(r"\s*([\d.,]+)\s*h\s*\*\s*([\d.,]+)\s*", expr)
        if m:
            h, rate = num(m.group(1)), num(m.group(2))
            val, calc = h * rate, f"{h:g} h × {eur(rate)}"
        else:
            val, calc = num(expr), "Betrag"
        total += val
        print(f"| {name} | {calc} | {eur(val)} |")
    print(f"| **Summe** | | **{eur(total)}** |")


def cmd_nwa(a):
    with open(a.datei, encoding="utf-8") as f:
        sample = f.read(2048)
        f.seek(0)
        delim = ";" if sample.count(";") >= sample.count(",") else ","
        rows = [r for r in csv.reader(f, delimiter=delim) if r and any(c.strip() for c in r)]
    header, data = rows[0], rows[1:]
    alts = header[2:]
    wsum = sum(num(r[1]) for r in data)
    if abs(wsum - 100) > 0.01:
        print(f"WARNUNG: Gewichte summieren auf {wsum:g} %, nicht 100 %.")
    totals = [0.0] * len(alts)
    print("| Kriterium | Gewicht | " + " | ".join(f"{x} (P / TN)" for x in alts) + " |")
    print("|---|---|" + "---|" * len(alts))
    for r in data:
        w = num(r[1])
        cells = []
        for i, x in enumerate(r[2:2 + len(alts)]):
            p = num(x)
            tn = w / 100 * p
            totals[i] += tn
            cells.append(f"{p:g} / {tn:.2f}")
        print(f"| {r[0]} | {w:g} % | " + " | ".join(cells) + " |")
    print("| **Nutzwert** | 100 % | " + " | ".join(f"**{t:.2f}**" for t in totals) + " |")
    best = max(range(len(alts)), key=lambda i: totals[i])
    ranked = sorted(totals, reverse=True)
    print(f"\nHöchster Nutzwert: {alts[best]} ({totals[best]:.2f})")
    if len(ranked) > 1 and ranked[0] - ranked[1] < 0.3:
        print("Hinweis: Abstand < 0,3 – Ergebnis empfindlich gegenüber Gewichtung; Sensitivität diskutieren.")


def cmd_tco(a):
    print(f"Betrachtungszeitraum: {a.jahre} Jahre\n\n| Alternative | einmalig | jährlich | TCO |\n|---|---|---|---|")
    for spec in a.alt:
        name, rest = spec.split(":", 1)
        vals = dict(kv.split("=") for kv in rest.split(","))
        e, j = num(vals.get("einmalig", "0")), num(vals.get("jaehrlich", vals.get("jährlich", "0")))
        print(f"| {name} | {eur(e)} | {eur(j)} | {eur(e + j * a.jahre)} |")


def cmd_strom(a):
    kwh = a.watt / 1000 * a.stunden
    print(f"{a.watt:g} W × {a.stunden:g} h = {kwh:,.1f} kWh × {a.preis:g} €/kWh = {eur(kwh * a.preis)} pro Jahr")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("amort")
    p.add_argument("--investition", type=float, required=True)
    p.add_argument("--einsparung", type=float, required=True)
    p.add_argument("--laufend", type=float, default=0.0)
    p.add_argument("--periode", default="Monat")
    p.set_defaults(fn=cmd_amort)
    p = sub.add_parser("kosten")
    p.add_argument("--posten", nargs="+", required=True)
    p.set_defaults(fn=cmd_kosten)
    p = sub.add_parser("nwa")
    p.add_argument("datei")
    p.set_defaults(fn=cmd_nwa)
    p = sub.add_parser("tco")
    p.add_argument("--jahre", type=int, required=True)
    p.add_argument("--alt", action="append", required=True)
    p.set_defaults(fn=cmd_tco)
    p = sub.add_parser("strom")
    p.add_argument("--watt", type=float, required=True)
    p.add_argument("--stunden", type=float, default=8760)
    p.add_argument("--preis", type=float, required=True)
    p.set_defaults(fn=cmd_strom)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
