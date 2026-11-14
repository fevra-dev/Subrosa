#!/usr/bin/env python3
"""Build taxonomy/geo/map.json, the outlines the browsing site shades, from Natural Earth.

Natural Earth is public domain (https://www.naturalearthdata.com/about/terms-of-use/). The
GeoJSON files are read from a local copy of github.com/nvkelso/natural-earth-vector; nothing is
fetched here. The output is committed, so building the site needs no network and no copy of
Natural Earth. Re-run only to change the outlines:

    python3 tools/mapdata.py --ne PATH/TO/natural-earth-vector/geojson

Outlines and borders are Natural Earth's own (its de facto boundaries). Two layers:

  world  Equal Earth projection (Savric, Patterson and Jenny 2018), which keeps areas true,
         so a large country does not look more important than it is. Countries at 1:110m,
         except the United States (states, 1:110m) and Canada (provinces, 1:50m), whose laws
         differ by state and province. Antarctica is left out.
  us     The lower 48 states in an Albers equal-area conic (USGS parallels 29.5 and 45.5),
         large enough to tap a small state.
  ca     Canada's provinces and territories in Statistics Canada's Albers equal-area conic
         (parallels 49 and 77, central meridian 91°52'W).

Each outline is projected, simplified (Douglas-Peucker) and written as an SVG path in the
layer's own units, rounded to 0.1. Standard library only (ADR-0001).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "taxonomy" / "geo" / "map.json"
FILES = {
    "countries": "ne_110m_admin_0_countries.geojson",
    "states": "ne_110m_admin_1_states_provinces.geojson",
    "provinces": "ne_50m_admin_1_states_provinces.geojson",
}
WORLD_WIDTH = 1000.0
US_WIDTH = 600.0
TOLERANCE = 0.45          # layer units; about half a pixel at the layer's natural width
MIN_RING_AREA = 1.5       # square units; smaller islands are dropped unless they are the whole shape

# ---------- projections (input in degrees) ----------
_A1, _A2, _A3, _A4 = 1.340264, -0.081106, 0.000893, 0.003796
_M = math.sqrt(3) / 2


def equal_earth(lon: float, lat: float) -> tuple[float, float]:
    lam, phi = math.radians(lon), math.radians(lat)
    th = math.asin(_M * math.sin(phi))
    t2, t6 = th * th, th ** 6
    x = 2 * math.sqrt(3) * lam * math.cos(th) / (3 * (9 * _A4 * t6 * t2 + 7 * _A3 * t6 + 3 * _A2 * t2 + _A1))
    y = th * (_A1 + _A2 * t2 + t6 * (_A3 + _A4 * t2))
    return x, -y


def _albers(lon0: float, lat0: float, p1: float, p2: float):
    f1, f2, f0 = map(math.radians, (p1, p2, lat0))
    n = (math.sin(f1) + math.sin(f2)) / 2
    c = math.cos(f1) ** 2 + 2 * n * math.sin(f1)
    r0 = math.sqrt(c - 2 * n * math.sin(f0)) / n

    def proj(lon: float, lat: float) -> tuple[float, float]:
        r = math.sqrt(c - 2 * n * math.sin(math.radians(lat))) / n
        th = n * math.radians(lon - lon0)
        return r * math.sin(th), -(r0 - r * math.cos(th))
    return proj


albers_us = _albers(-96.0, 37.5, 29.5, 45.5)
albers_ca = _albers(-91.866667, 63.390675, 49.0, 77.0)


# ---------- geometry ----------
def _polygons(geom: dict) -> list[list[list[list[float]]]]:
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    if geom["type"] == "MultiPolygon":
        return geom["coordinates"]
    return []


def _simplify(pts: list[tuple[float, float]], tol: float) -> list[tuple[float, float]]:
    if len(pts) < 4:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (ax, ay), (bx, by) = pts[a], pts[b]
        dx, dy = bx - ax, by - ay
        norm = math.hypot(dx, dy)
        best, idx = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs(dy * px - dx * py + bx * ay - by * ax) / norm if norm else math.hypot(px - ax, py - ay)
            if d > best:
                best, idx = d, i
        if best > tol:
            keep[idx] = True
            stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(pts, keep) if k]


def _area(ring: list[tuple[float, float]]) -> float:
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]))) / 2


def _path(rings: list[list[tuple[float, float]]]) -> str:
    out = []
    for ring in rings:
        q = [(round(x * 10), round(y * 10)) for x, y in ring]
        pts = [q[0]] + [p for prev, p in zip(q, q[1:]) if p != prev]
        if len(pts) > 1 and pts[-1] == pts[0]:
            pts.pop()
        if len(pts) < 3:
            continue
        s = f"M{pts[0][0] / 10:g} {pts[0][1] / 10:g}"
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            s += f"l{(x1 - x0) / 10:g} {(y1 - y0) / 10:g}"
        out.append(s + "z")
    return "".join(out)


def build_layer(features: list[tuple[str, str, dict]], proj, width: float) -> dict:
    """features: (code, name, geometry). Returns {box, shapes, names} in layer units."""
    raw = []
    for code, name, geom in features:
        polys = [[[proj(lon, lat) for lon, lat in ring] for ring in poly] for poly in _polygons(geom)]
        raw.append((code, name, polys))
    xs = [x for _, _, ps in raw for poly in ps for ring in poly for x, _ in ring]
    ys = [y for _, _, ps in raw for poly in ps for ring in poly for _, y in ring]
    x0, y0 = min(xs), min(ys)
    k = width / (max(xs) - x0)
    height = (max(ys) - y0) * k
    shapes, names = {}, {}
    for code, name, polys in raw:
        rings = []
        for poly in polys:
            for ring in poly:
                pts = _simplify([((x - x0) * k, (y - y0) * k) for x, y in ring], TOLERANCE)
                if len(pts) >= 4:
                    rings.append(pts)
        if not rings:
            continue
        big = max(rings, key=_area)
        rings = [r for r in rings if r is big or _area(r) >= MIN_RING_AREA]
        shapes[code] = _path(rings)
        names[code] = name
    return {"box": [0, 0, round(width, 1), round(height, 1)], "shapes": dict(sorted(shapes.items())),
            "names": dict(sorted(names.items())), "origin": [x0, y0], "scale": k}


def project_point(layer: dict, proj, lon: float, lat: float) -> list[float]:
    x, y = proj(lon, lat)
    return [round((x - layer["origin"][0]) * layer["scale"], 1), round((y - layer["origin"][1]) * layer["scale"], 1)]


def build(ne: pathlib.Path) -> dict:
    src = {k: json.loads((ne / f).read_text(encoding="utf-8")) for k, f in FILES.items()}
    world = []
    for f in src["countries"]["features"]:
        p = f["properties"]
        if p["ADM0_A3"] in ("ATA", "USA", "CAN"):
            continue
        world.append((p["ADM0_A3"], p["NAME"], f["geometry"]))
    states = [(f["properties"]["iso_3166_2"], f["properties"]["name"], f["geometry"])
              for f in src["states"]["features"] if f["properties"]["adm0_a3"] == "USA"]
    provinces = [(f["properties"]["iso_3166_2"], f["properties"]["name"], f["geometry"])
                 for f in src["provinces"]["features"] if f["properties"]["adm0_a3"] == "CAN"]
    w = build_layer(world + states + provinces, equal_earth, WORLD_WIDTH)
    lower48 = [s for s in states if s[0] not in ("US-AK", "US-HI")]
    us = build_layer(lower48, albers_us, US_WIDTH)
    ca = build_layer(provinces, albers_ca, US_WIDTH)
    sums = {f: hashlib.sha256((ne / f).read_bytes()).hexdigest() for f in FILES.values()}
    return {
        "version": "1",
        "source": "Natural Earth (public domain), via github.com/nvkelso/natural-earth-vector",
        "sha256": dict(sorted(sums.items())),
        "world": {**w, "projection": "equal-earth"},
        "us": {**us, "projection": "albers-usgs"},
        "ca": {**ca, "projection": "albers-statcan"},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--ne", type=pathlib.Path, required=True, help="directory holding the Natural Earth GeoJSON files")
    ap.add_argument("--out", type=pathlib.Path, default=OUT)
    a = ap.parse_args(argv)
    doc = build(a.ne)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {a.out} ({a.out.stat().st_size} bytes; world {len(doc['world']['shapes'])} shapes, us {len(doc['us']['shapes'])}, ca {len(doc['ca']['shapes'])})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
