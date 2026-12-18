"""ara1670 — Marine Biology Explorer: ocean zones and marine life explorer.

Local-first, standard library only. Demo data is fictional and fixed
(reference date 2026-12-18) so output is deterministic offline.
value = Recorded species; secondary = Typical depth (m).
"""
PORT = 16700
DEMO = [
    {"name": "Sunlight zone", "value": 120, "secondary": 80},
    {"name": "Twilight zone", "value": 64, "secondary": 600},
    {"name": "Midnight zone", "value": 38, "secondary": 2500},
    {"name": "Abyssal zone", "value": 17, "secondary": 4500},
    {"name": "Coral reef", "value": 210, "secondary": 25},
    {"name": "Kelp forest", "value": 86, "secondary": 18},
]

def analyze(items):
    """Summarize records: total, average, top record and its share."""
    s = {"agent": "ara1670", "count": len(items), "total": 0, "average": 0,
          "top": "", "top_value": 0, "top_share_pct": 0,
          "secondary_average": 0, "reference_date": "2026-12-18"}
    if not items:
        return s
    total = sum(i["value"] for i in items)
    top = max(items, key=lambda i: i["value"])
    s.update(total=round(total, 2), average=round(total / len(items), 2),
             secondary_average=round(sum(i["secondary"] for i in items) / len(items), 2),
             top=top["name"], top_value=top["value"],
             top_share_pct=round(top["value"] / total * 100, 1) if total else 0)
    return s

def helper(a, b):
    """Light availability index (pts), from Depth (m) (a) and Water clarity (0-10) (b)."""
    return a * -0.04 + b * 4 + (60)

def level(v):
    """Classify a helper result: low / moderate / high."""
    return "low" if v < 30 else "moderate" if v < 70 else "high"

def demo():
    return {"agent": "ara1670", "name": "Marine Biology Explorer", "reference_date": "2026-12-18",
             "items": DEMO, "summary": analyze(DEMO)}

def grafico():
    """Deterministic SVG bar chart of the demo records."""
    mx = max(i["value"] for i in DEMO)
    bars = ""
    for idx, it in enumerate(DEMO):
        hgt = it["value"] / mx * 220
        x = 70 + idx * 105
        val = int(it["value"]) if float(it["value"]).is_integer() else it["value"]
        bars += (f'<rect x="{x}" y="{280-hgt:.1f}" width="62" height="{hgt:.1f}" rx="8" fill="#4ade80"/>'
                 f'<text x="{x+31}" y="302" fill="#dbe7ff" font-size="12" text-anchor="middle">{it["name"][:16]}</text>'
                 f'<text x="{x+31}" y="{268-hgt:.1f}" fill="#fff" font-size="14" text-anchor="middle">{val}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="340" viewBox="0 0 760 340">'
            '<rect width="760" height="340" fill="#070a12"/>'
            f'<text x="30" y="38" fill="#fff" font-size="24" font-family="sans-serif">ara1670 — Marine Biology Explorer</text>'
            f'<text x="30" y="62" fill="#4ade80" font-size="15" font-family="sans-serif">Recorded species</text>'
            + bars + "</svg>\n")
