"""Core of ARA 1002 River Atlas: places along a river, distances, profile."""
import math
from collections import Counter

TYPES = {"source", "mouth", "bridge", "station", "waterfall", "confluence", "dam", "port"}

def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1); dl = math.radians(lon2 - lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return round(2 * r * math.asin(math.sqrt(a)), 2)

def validate(places):
    if not places:
        raise ValueError("no places")
    for p in places:
        if not p.get("name"):
            raise ValueError("place without name")
        if p.get("type") not in TYPES:
            raise ValueError(f"unknown type: {p.get('type')}")
        if float(p["km"]) < 0:
            raise ValueError("negative km")
        if not (-90 <= float(p["lat"]) <= 90 and -180 <= float(p["lon"]) <= 180):
            raise ValueError(f"bad coordinates: {p['name']}")

def analyze(places):
    validate(places)
    ordered = sorted(places, key=lambda p: float(p["km"]))
    length = max(float(p["km"]) for p in places)
    elevs = [float(p["elevation_m"]) for p in places]
    drop = round(max(elevs) - min(elevs), 1)
    gradient = round(drop / length, 2) if length else 0.0
    by_type = dict(sorted(Counter(p["type"] for p in places).items()))
    rivers = sorted({p.get("river", "") for p in places if p.get("river")})
    # straight-line span between farthest pair (small N, exact)
    span = 0.0
    for i, a in enumerate(places):
        for b in places[i+1:]:
            span = max(span, haversine_km(a["lat"], a["lon"], b["lat"], b["lon"]))
    return {
        "agent": "ara1002", "date": "2026-12-17", "count": len(places),
        "length_km": length, "elevation_drop_m": drop, "gradient_m_per_km": gradient,
        "span_km": span, "by_type": by_type, "rivers": rivers,
        "places": ordered,
    }

def nearest(places, lat, lon):
    validate(places)
    best = min(places, key=lambda p: haversine_km(lat, lon, p["lat"], p["lon"]))
    return {"place": best["name"], "distance_km": haversine_km(lat, lon, best["lat"], best["lon"])}

def filter_places(places, type_=None, river=None):
    validate(places)
    return [p for p in sorted(places, key=lambda x: float(x["km"]))
            if (not type_ or p["type"] == type_) and (not river or p.get("river") == river)]

def demo_places():
    return [
        {"name":"Foz Serena","type":"mouth","river":"Verde","km":0,"lat":-22.10,"lon":-43.20,"elevation_m":4},
        {"name":"Porto Baixo","type":"station","river":"Verde","km":38,"lat":-22.28,"lon":-43.44,"elevation_m":31},
        {"name":"Bridge km 42","type":"bridge","river":"Verde","km":42,"lat":-22.31,"lon":-43.49,"elevation_m":36},
        {"name":"Cachoeira Alta","type":"waterfall","river":"Verde","km":96,"lat":-22.62,"lon":-43.88,"elevation_m":412},
        {"name":"Nascente do Verde","type":"source","river":"Verde","km":128,"lat":-22.84,"lon":-44.12,"elevation_m":980},
        {"name":"Encontro dos Rios","type":"confluence","river":"Azul","km":64,"lat":-22.45,"lon":-43.30,"elevation_m":120},
    ]

def chart_svg(places):
    s = analyze(places)
    ordered = s["places"]
    max_km = max(float(p["km"]) for p in ordered) or 1
    max_el = max(float(p["elevation_m"]) for p in ordered) or 1
    pts = []
    for p in ordered:
        x = 70 + float(p["km"]) / max_km * 740
        y = 390 - float(p["elevation_m"]) / max_el * 300
        pts.append((x, y, p))
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="River elevation profile">',
           '<rect width="880" height="460" fill="#06180f"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#eafff2">ARA 1002 — Elevation profile (mouth to source)</text>',
           f'<polyline points="{line}" fill="none" stroke="#a3e635" stroke-width="5" stroke-linejoin="round"/>']
    for x, y, p in pts:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#2dd4bf" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{x-30:.1f}" y="{y-16:.1f}" font-family="monospace" font-size="13" fill="#d9f99d">{p["name"]}</text>')
        out.append(f'<text x="{x-18:.1f}" y="428" font-family="monospace" font-size="13" fill="#99f6e4">{float(p["km"]):.0f} km</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
