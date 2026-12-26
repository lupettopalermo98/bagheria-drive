#!/usr/bin/env python3
"""Switch the browser runtime from Palermo's baked centre data to Bagheria's.

Run only after tools/bake.py has generated bagheria-data.js and tools/tiles.py
has replaced world/manifest.json and world/tiles/.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
core = ROOT / "src/core/core.js"
html = ROOT / "index.html"
data = ROOT / "bagheria-data.js"
manifest = ROOT / "world/manifest.json"

for required in (data, manifest):
    if not required.exists():
        raise SystemExit(f"Missing generated map asset: {required.relative_to(ROOT)}")

src = core.read_text(encoding="utf-8")
src = src.replace(
    "export const LAT0 = 38.11572, LON0 = 13.36126;",
    "export const LAT0 = 38.0789, LON0 = 13.5124;",
)
if "export const LAT0 = 38.0789, LON0 = 13.5124;" not in src:
    raise SystemExit("Could not locate the expected Palermo projection origin in src/core/core.js")
core.write_text(src, encoding="utf-8")

page = html.read_text(encoding="utf-8")
page = page.replace('<script src="palermo-data.js"></script>', '<script src="bagheria-data.js"></script>')
page = page.replace("Costruendo Palermo…", "Costruendo Bagheria…")
page = page.replace("<title>Palermo Drive - Il gioco gratis di Palermo in lapa</title>", "<title>MAFIA – TERRA DI BAGHERIA</title>")
page = page.replace('content="Palermo Drive"', 'content="MAFIA – TERRA DI BAGHERIA"')
page = page.replace('content="Palermo Drive - Il gioco gratis di Palermo in lapa"', 'content="MAFIA – TERRA DI BAGHERIA"')
page = page.replace('content="Gira tutta Palermo in lapa: gioco gratis nel browser, da telefono o PC, senza scaricare niente. 3 ruote, 2 frecce, 1 clacson, 0 dignità."', 'content="Esplora Bagheria, Aspra, Sant’Elia, Santa Flavia e Porticello in un gioco 3D di guida nel browser."')
page = page.replace('<h1>Palermo Drive</h1>', '<h1>MAFIA – TERRA DI BAGHERIA</h1>')
html.write_text(page, encoding="utf-8")
print("Runtime activated: Bagheria origin, Bagheria centre data, Bagheria tile manifest.")
