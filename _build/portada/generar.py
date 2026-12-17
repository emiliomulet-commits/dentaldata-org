#!/usr/bin/env python3
"""Genera la portada (index.html) con el mapa de la UE.

Entradas (en esta carpeta): paises.json (países activos y textos),
mapa.json (trazados, creados por mapa.mjs) y plantilla.html (diseño).
Uso: python3 _build/portada/generar.py
"""
import json, os
from html import escape as e

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
NUM = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()


def leer(n):
    with open(os.path.join(AQUI, n), encoding="utf-8") as f:
        return f.read()


datos, mapa = json.loads(leer("paises.json")), json.loads(leer("mapa.json"))
activos = datos["paises"]
formas = {p["iso"]: p for p in mapa["paises"]}
puntos = {p["iso"]: p["punto"] for p in activos}

for p in activos:
    if p["iso"] not in formas:
        raise SystemExit(f'{p["iso"]} no es un país de la UE en mapa.json')
    for q in p["paginas"]:
        if not os.path.exists(os.path.join(RAIZ, q["url"].strip("/"), "index.html")):
            raise SystemExit(f'Falta la página {q["url"]}')

inactivos = "\n".join(f'<path class="off" data-n="{e(p["nativo"])}" data-x="{p["c"][0]}" data-y="{p["c"][1]}" d="{p["d"]}"/>'
                      for p in mapa["paises"] if p["iso"] not in puntos)

capas, etiquetas, lista = [], [], []
ORDEN_REC = {"Açores": 0, "Madeira": 1, "Canarias": 2}
for i, p in enumerate(activos):
    iso, pg = p["iso"], p["paginas"]
    x, y, ancla, sitio = p["etiqueta"]
    nombre = " / ".join(q["nombre"] for q in pg)
    rec = "".join(
        f'<g transform="translate(16 {506 + ORDEN_REC[r["nombre"]] * 66})"><rect class="rec" width="{r["w"]}" height="{r["h"]}" rx="6"/>'
        f'<path class="on" d="{r["d"]}"/><text class="recn" x="8" y="55">{r["nombre"]}</text></g>'
        for r in mapa["recuadros"] if r["iso"] == iso)
    if len(pg) == 1:
        attrs = f'href="{pg[0]["url"]}" aria-label="{e(p["en"])}: {e(nombre)}"'
    else:  # varios idiomas: abre la ficha; sin JavaScript lleva a su fila de la lista
        attrs = f'href="#l-{iso.lower()}" role="button" aria-expanded="false" aria-label="{e(p["en"])}: choose a language"'
    capas.append(f'<a class="pais" data-c="{iso}" style="--i:{i}" {attrs}>{rec}<path class="on" d="{formas[iso]["d"]}"/>'
                 f'<circle class="toque" cx="{p["punto"][0]}" cy="{p["punto"][1]}" r="20"/></a>')
    px, py = p["punto"]
    etiquetas.append(f'<g class="et {sitio}" data-c="{iso}" style="--i:{i}"><circle class="nodo" cx="{px}" cy="{py}" r="6"/>'
                     f'<text class="nom" x="{x}" y="{y}" text-anchor="{ancla}">{e(nombre)}</text>'
                     f'<text class="cod" x="{x}" y="{y + 6}" text-anchor="{ancla}">{iso}</text></g>')
    for k, q in enumerate(pg):
        idf = f' id="l-{iso.lower()}"' if k == 0 else ""
        lista.append(f'<li{idf}><a data-c="{iso}" href="{q["url"]}" hreflang="{q["hreflang"]}" lang="{q["lang"]}">'
                     f'<abbr title="{e(p["en"])}" lang="en">{iso}</abbr><span><b>{e(q["nombre"])}</b> <i>{e(q["mensaje"])}</i></span></a></li>')

arcos = []
for k, (a, b) in enumerate(datos["conexiones"]):
    (x1, y1), (x2, y2) = puntos[a], puntos[b]
    dx, dy = x2 - x1, y2 - y1
    cx, cy = (x1 + x2) / 2 + dy * .18, (y1 + y2) / 2 - dx * .18
    arcos.append(f'<path data-e="{a} {b}" style="--i:{k}" pathLength="1" d="M{x1} {y1}Q{cx:.0f} {cy:.0f} {x2} {y2}"/>')

n = len(activos)
info = {p["iso"]: {"p": p["punto"], "g": [[q["url"], q["lang"], q["nombre"], q["mensaje"], q.get("idioma", "")] for q in p["paginas"]]} for p in activos}
hreflang = "\n".join(f'<link rel="alternate" hreflang="{q["hreflang"]}" href="https://www.dentaldata.org{q["url"]}">' for p in activos for q in p["paginas"])
html = leer("plantilla.html")
for clave, valor in {
    "{{HREFLANG}}": hreflang, "{{NUM}}": NUM[n], "{{NUM_MAY}}": NUM[n].capitalize(), "{{W}}": str(mapa["ancho"]), "{{H}}": str(mapa["alto"]),
    "{{VECINOS}}": mapa["vecinos"], "{{INACTIVOS}}": inactivos, "{{CAPAS}}": "\n".join(capas), "{{ARCOS}}": "".join(arcos),
    "{{ETIQUETAS}}": "".join(etiquetas), "{{LISTA}}": "\n".join(lista), "{{INFO}}": json.dumps(info, ensure_ascii=False, separators=(",", ":")),
}.items():
    html = html.replace(clave, valor)
if "{{" in html:
    raise SystemExit("Queda una clave sin sustituir en la plantilla")
with open(os.path.join(RAIZ, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print(f"index.html: {n} países, {len(html.encode()) // 1024} KB")
