import argparse, json, sys
from .core import analyze, chart_svg, demo_places, nearest
from .server import serve

TITLES = {"en": "ARA 1002 — River Atlas (demo, 2026-12-17)",
          "pt": "ARA 1002 — Atlas de Rios (demo, 2026-12-17)",
          "es": "ARA 1002 — Atlas de Ríos (demo, 2026-12-17)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for p in summary["places"]:
        print(f"- {p['name']:<20} {p['type']:<11} km {float(p['km']):>6.0f}  {float(p['elevation_m']):>6.0f} m  {p.get('river','')}")
    print(f"{summary['count']} places · length {summary['length_km']} km · drop {summary['elevation_drop_m']} m · "
          f"gradient {summary['gradient_m_per_km']} m/km · span {summary['span_km']} km")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1002 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1002")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "atlas", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_places()), a.lang); return 0
    if a.cmd == "atlas":
        if not a.arg:
            print("usage: ara1002 atlas exemplo/lugares.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["places"]), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_places()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
