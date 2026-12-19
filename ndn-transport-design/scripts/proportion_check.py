#!/usr/bin/env python3
"""Vehicle proportion check in wheel units, with an optional side-view package diagram.

Part of the NDN Transport Design skill. Designed by Neural Deep Net. MIT licence.

Give the key side-view dimensions in any one unit (mm, inches, pixels measured
off an image, or wheel units with --wheel 1). The script converts them to
ratios, compares them with rule-of-thumb ranges for an archetype, and reports
what is out of family. With --svg it also draws a labelled package diagram.

Examples
    python proportion_check.py --list
    python proportion_check.py --archetype sports-coupe --length 4500 \
        --wheelbase 2600 --height 1280 --wheel 690 --front-overhang 900
    python proportion_check.py --archetype suv --length 6.3 --wheelbase 3.8 \
        --height 2.3 --wheel 1 --front-overhang 1.1 --svg side.svg --json

The ranges are teaching heuristics from typical production vehicles, not
engineering limits. A value outside a range is a question to ask of the design.
"""
import argparse
import json
import sys

# ratio ranges: (low, high). D = tyre outside diameter.
ARCHETYPES = {
    "city-car": {
        "label": "City car",
        "WB/D": (3.7, 4.2), "L/D": (5.8, 6.6), "H/D": (2.4, 2.8),
        "D/H": (0.36, 0.42), "FOH/WB": (0.25, 0.34), "ROH/WB": (0.20, 0.30),
        "DTA/D": (0.45, 0.80),
    },
    "compact-hatch": {
        "label": "Compact hatch",
        "WB/D": (3.9, 4.3), "L/D": (6.4, 7.1), "H/D": (2.2, 2.5),
        "D/H": (0.40, 0.46), "FOH/WB": (0.30, 0.38), "ROH/WB": (0.25, 0.33),
        "DTA/D": (0.50, 0.85),
    },
    "sedan": {
        "label": "Saloon / sedan",
        "WB/D": (4.0, 4.5), "L/D": (6.8, 7.5), "H/D": (2.0, 2.3),
        "D/H": (0.43, 0.50), "FOH/WB": (0.28, 0.36), "ROH/WB": (0.33, 0.42),
        "DTA/D": (0.60, 1.10),
    },
    "sports-coupe": {
        "label": "Sports coupé (front engine)",
        "WB/D": (3.6, 4.15), "L/D": (6.2, 7.0), "H/D": (1.8, 2.1),
        "D/H": (0.47, 0.56), "FOH/WB": (0.26, 0.36), "ROH/WB": (0.32, 0.42),
        "DTA/D": (0.85, 1.35),
    },
    "supercar": {
        "label": "Mid-engine supercar",
        "WB/D": (3.6, 4.0), "L/D": (6.2, 6.8), "H/D": (1.55, 1.8),
        "D/H": (0.56, 0.65), "FOH/WB": (0.36, 0.44), "ROH/WB": (0.26, 0.36),
        "DTA/D": (0.25, 0.65),
    },
    "suv": {
        "label": "SUV / crossover",
        "WB/D": (3.6, 4.1), "L/D": (6.0, 6.7), "H/D": (2.1, 2.5),
        "D/H": (0.40, 0.47), "FOH/WB": (0.28, 0.36), "ROH/WB": (0.30, 0.40),
        "DTA/D": (0.55, 1.05),
    },
    "pickup": {
        "label": "Pickup (double cab)",
        "WB/D": (3.9, 4.5), "L/D": (6.6, 7.4), "H/D": (2.2, 2.5),
        "D/H": (0.40, 0.46), "FOH/WB": (0.26, 0.32), "ROH/WB": (0.36, 0.46),
        "DTA/D": (0.55, 1.00),
    },
    "van": {
        "label": "Van / MPV",
        "WB/D": (4.1, 4.8), "L/D": (6.6, 7.6), "H/D": (2.4, 3.0),
        "D/H": (0.33, 0.42), "FOH/WB": (0.26, 0.34), "ROH/WB": (0.26, 0.36),
        "DTA/D": (0.20, 0.60),
    },
}

EXPLAIN = {
    "WB/D": ("wheelbase in wheels",
             "short wheelbase for the type: looks stubby; stretch it or shrink the wheel",
             "long wheelbase for the type: reads larger or more formal than intended"),
    "L/D": ("overall length in wheels",
            "short overall: compact read; check overhangs are not starved of crash length",
            "long overall: overhangs are probably carrying the excess"),
    "H/D": ("height in wheels",
            "low for the type: sportier read; check headroom and H-point",
            "tall for the type: reads upright; lower the roof or raise wheel diameter"),
    "D/H": ("wheel-to-height (the stance number)",
            "wheels small against the body: the 'tiptoe' look; larger tyre diameter or lower body",
            "wheels very large against the body: concept-car or scale-model stance; confirm it is intended"),
    "FOH/WB": ("front overhang against wheelbase",
               "very short front overhang: strong stance; check crash structure and approach",
               "long front overhang: nose-heavy read; move the front axle forward or taper the nose in plan"),
    "ROH/WB": ("rear overhang against wheelbase",
               "short tail: cut-off, sporty read; check luggage and aero",
               "long tail: visually heavy; add wheelbase or lighten the tail in plan and section"),
    "DTA/D": ("dash-to-axle in wheels",
              "short dash-to-axle: cab-forward, front-drive or mid-engine read",
              "long dash-to-axle: rear-drive, long-bonnet read; confirm the layout supports it"),
}


def compute(a):
    d = a.wheel
    if a.rear_overhang is None and a.front_overhang is not None:
        a.rear_overhang = a.length - a.wheelbase - a.front_overhang
    if a.front_overhang is None and a.rear_overhang is not None:
        a.front_overhang = a.length - a.wheelbase - a.rear_overhang
    if a.front_overhang is None:
        # split what is left evenly and say so
        a.front_overhang = a.rear_overhang = (a.length - a.wheelbase) / 2
        a.assumed_overhangs = True
    r = {
        "WB/D": a.wheelbase / d,
        "L/D": a.length / d,
        "H/D": a.height / d,
        "D/H": d / a.height,
        "FOH/WB": a.front_overhang / a.wheelbase,
        "ROH/WB": a.rear_overhang / a.wheelbase,
    }
    if a.dash_to_axle is not None:
        r["DTA/D"] = a.dash_to_axle / d
    return r


def validate(a):
    errs = []
    for name in ("length", "wheelbase", "height", "wheel"):
        if getattr(a, name) is None or getattr(a, name) <= 0:
            errs.append(f"--{name} must be a positive number")
    if errs:
        return errs
    if a.wheelbase >= a.length:
        errs.append("wheelbase must be shorter than overall length")
    if a.wheel >= a.height:
        errs.append("wheel diameter must be smaller than overall height")
    if a.front_overhang is not None and a.rear_overhang is not None:
        total = a.front_overhang + a.wheelbase + a.rear_overhang
        if abs(total - a.length) > 0.02 * a.length:
            errs.append(
                f"front overhang + wheelbase + rear overhang = {total:g}, "
                f"but length = {a.length:g}; they should match within 2%")
    for name in ("front_overhang", "rear_overhang"):
        v = getattr(a, name)
        if v is not None and v < a.wheel / 2 * 0.9:
            errs.append(f"--{name.replace('_', '-')} is smaller than the wheel radius: the tyre would stick out past the body")
    return errs


def assess(ratios, key):
    spec = ARCHETYPES[key]
    rows = []
    for name, value in ratios.items():
        lo, hi = spec[name]
        span = hi - lo
        if value < lo:
            status, note = "LOW", EXPLAIN[name][1]
            off = (lo - value) / span
        elif value > hi:
            status, note = "HIGH", EXPLAIN[name][2]
            off = (value - hi) / span
        else:
            status, note, off = "in family", "", 0.0
        rows.append({"ratio": name, "meaning": EXPLAIN[name][0], "value": round(value, 3),
                     "range": [lo, hi], "status": status, "distance": round(off, 2), "note": note})
    return rows


def closest(ratios):
    best = []
    for key, spec in ARCHETYPES.items():
        score = 0.0
        for name, value in ratios.items():
            lo, hi = spec[name]
            if value < lo:
                score += (lo - value) / (hi - lo)
            elif value > hi:
                score += (value - hi) / (hi - lo)
        best.append((round(score, 2), key))
    best.sort()
    return best


def svg(a, ratios, path, key):
    d = a.wheel
    s = 100.0 / d                      # 1 wheel = 100 px
    L, H, WB = a.length * s, a.height * s, a.wheelbase * s
    FOH, ROH = a.front_overhang * s, a.rear_overhang * s
    pad, top = 70, 90
    W = L + 2 * pad
    ground = top + H
    fx, rx = pad + FOH, pad + FOH + WB           # axle x positions (nose at left)
    r = 50.0
    clear = max(0.16 * 100, 14)
    belt = ground - (H - clear) * 0.62 - clear    # belt at ~62% of body height
    dta = (a.dash_to_axle * s) if a.dash_to_axle is not None else None
    cowl_x = fx + (dta if dta is not None else 0.75 * 100)
    roof_y = top
    ink, bone, copper, gold, blue, cyan = "#141417", "#e7e1d7", "#cf6628", "#f6bd4f", "#217bb6", "#2bb4db"
    out = []
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {ground + 120:.0f}" '
               f'font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-size="13">')
    out.append(f'<rect width="100%" height="100%" fill="{ink}"/>')
    # wheel-unit grid
    x = pad
    i = 0
    while x <= pad + L + 0.1:
        out.append(f'<line x1="{x:.1f}" y1="{top - 20}" x2="{x:.1f}" y2="{ground}" stroke="{bone}" stroke-opacity=".10"/>')
        x += 100
        i += 1
    y = ground
    while y >= top - 0.1:
        out.append(f'<line x1="{pad}" y1="{y:.1f}" x2="{pad + L:.1f}" y2="{y:.1f}" stroke="{bone}" stroke-opacity=".10"/>')
        y -= 100
    # body envelope: lower body box + greenhouse trapezoid
    body_top = belt
    out.append(f'<rect x="{pad:.1f}" y="{body_top:.1f}" width="{L:.1f}" height="{ground - clear - body_top:.1f}" '
               f'fill="{bone}" fill-opacity=".10" stroke="{bone}" stroke-width="1.5"/>')
    gh_rear = min(rx + 0.35 * 100, pad + L - 20)
    roof_front = cowl_x + (belt - roof_y) * 0.95
    roof_rear = gh_rear - (belt - roof_y) * 0.55
    if roof_rear < roof_front + 30:
        mid = (roof_front + roof_rear) / 2
        roof_front, roof_rear = mid - 15, mid + 15
    out.append(f'<polygon points="{cowl_x:.1f},{belt:.1f} {roof_front:.1f},{roof_y:.1f} {roof_rear:.1f},{roof_y:.1f} {gh_rear:.1f},{belt:.1f}" '
               f'fill="{blue}" fill-opacity=".22" stroke="{blue}" stroke-width="1.5"/>')
    # wheels
    for cx in (fx, rx):
        out.append(f'<circle cx="{cx:.1f}" cy="{ground - r:.1f}" r="{r}" fill="{ink}" stroke="{copper}" stroke-width="3"/>')
        out.append(f'<circle cx="{cx:.1f}" cy="{ground - r:.1f}" r="4" fill="{copper}"/>')
    # ground
    out.append(f'<line x1="{pad - 30}" y1="{ground}" x2="{pad + L + 30:.1f}" y2="{ground}" stroke="{bone}" stroke-width="1.5"/>')

    def dim(x1, x2, yy, label, colour=bone):
        out.append(f'<line x1="{x1:.1f}" y1="{yy}" x2="{x2:.1f}" y2="{yy}" stroke="{colour}" stroke-width="1"/>')
        for xx in (x1, x2):
            out.append(f'<line x1="{xx:.1f}" y1="{yy - 5}" x2="{xx:.1f}" y2="{yy + 5}" stroke="{colour}" stroke-width="1"/>')
        out.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{yy + 18}" fill="{colour}" text-anchor="middle">{label}</text>')

    dim(pad, fx, ground + 28, f'FOH {a.front_overhang / d:.2f}')
    dim(fx, rx, ground + 28, f'wheelbase {ratios["WB/D"]:.2f} wheels', gold)
    dim(rx, pad + L, ground + 28, f'ROH {a.rear_overhang / d:.2f}')
    dim(pad, pad + L, ground + 68, f'length {ratios["L/D"]:.2f} wheels')
    if dta is not None:
        out.append(f'<line x1="{fx:.1f}" y1="{belt - 12:.1f}" x2="{cowl_x:.1f}" y2="{belt - 12:.1f}" stroke="{cyan}" stroke-width="2"/>')
        out.append(f'<text x="{(fx + cowl_x) / 2:.1f}" y="{belt - 20:.1f}" fill="{cyan}" text-anchor="middle">dash-to-axle {ratios["DTA/D"]:.2f}</text>')
    # height
    hx = pad + L + 22
    out.append(f'<line x1="{hx:.1f}" y1="{top}" x2="{hx:.1f}" y2="{ground}" stroke="{bone}" stroke-width="1"/>')
    out.append(f'<text x="{hx + 8:.1f}" y="{(top + ground) / 2:.1f}" fill="{bone}" transform="rotate(90 {hx + 8:.1f} {(top + ground) / 2:.1f})" text-anchor="middle">height {ratios["H/D"]:.2f}</text>')
    title = ARCHETYPES[key]["label"] if key else "Package"
    out.append(f'<text x="{pad}" y="34" fill="{bone}" font-size="20" font-weight="500">{title} · side-view package</text>')
    out.append(f'<text x="{pad}" y="56" fill="{bone}" fill-opacity=".7" font-size="12" letter-spacing="1.5">GRID = 1 WHEEL · WHEEL-TO-HEIGHT {ratios["D/H"]:.2f} · NOSE AT LEFT</text>')
    out.append(f'<text x="{pad + L:.1f}" y="{ground + 104}" fill="{bone}" fill-opacity=".6" font-size="10" letter-spacing="1.4" text-anchor="end">DESIGNED BY NEURAL DEEP NET</text>')
    out.append('</svg>')
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main(argv=None):
    p = argparse.ArgumentParser(description="Check vehicle side-view proportions in wheel units.")
    p.add_argument("--list", action="store_true", help="list archetypes and their ranges")
    p.add_argument("--archetype", choices=sorted(ARCHETYPES), help="family to compare against (omit to find the closest)")
    p.add_argument("--length", type=float)
    p.add_argument("--wheelbase", type=float)
    p.add_argument("--height", type=float)
    p.add_argument("--wheel", type=float, help="tyre outside diameter")
    p.add_argument("--front-overhang", type=float, dest="front_overhang")
    p.add_argument("--rear-overhang", type=float, dest="rear_overhang")
    p.add_argument("--dash-to-axle", type=float, dest="dash_to_axle",
                   help="front axle centre to windscreen base, horizontal")
    p.add_argument("--svg", help="write a side-view package diagram to this path")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    a = p.parse_args(argv)
    a.assumed_overhangs = False

    if a.list:
        for key, spec in ARCHETYPES.items():
            print(f"{key:14s} {spec['label']}")
            for name in ("WB/D", "L/D", "H/D", "D/H", "FOH/WB", "ROH/WB", "DTA/D"):
                lo, hi = spec[name]
                print(f"    {name:7s} {lo:g} – {hi:g}")
        return 0

    errs = validate(a)
    if errs:
        for e in errs:
            print("error: " + e, file=sys.stderr)
        return 2

    ratios = compute(a)
    ranking = closest(ratios)
    key = a.archetype or ranking[0][1]
    rows = assess(ratios, key)
    flagged = [r for r in rows if r["status"] != "in family"]
    flagged.sort(key=lambda r: -r["distance"])
    result = {
        "archetype": key,
        "archetype_label": ARCHETYPES[key]["label"],
        "archetype_was_inferred": a.archetype is None,
        "ratios": rows,
        "out_of_family": [r["ratio"] for r in flagged],
        "closest_archetypes": [{"archetype": k, "distance": s} for s, k in ranking[:3]],
        "overhangs_assumed_equal": a.assumed_overhangs,
    }
    if a.svg:
        svg(a, ratios, a.svg, key)
        result["svg"] = a.svg

    if a.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    print(f"Proportion check against: {ARCHETYPES[key]['label']}"
          + ("  (closest family; none was given)" if a.archetype is None else ""))
    print()
    print(f"{'ratio':8s} {'value':>6s}   {'family range':14s} status")
    for r in rows:
        lo, hi = r["range"]
        print(f"{r['ratio']:8s} {r['value']:6.2f}   {lo:g} – {hi:<8g} {r['status']}")
    print()
    if a.assumed_overhangs:
        print("Note: no overhang given, so the remainder was split equally front and rear.")
    if not flagged:
        print("All ratios sit inside the family. Proportion is not the problem; look at stance, surface and graphics.")
    else:
        print("Out of family, largest first:")
        for r in flagged:
            print(f"  - {r['ratio']} ({r['meaning']}) is {r['status']}: {r['note']}.")
    if a.archetype and ranking[0][1] != a.archetype and ranking[0][0] + 0.5 < dict((k, s) for s, k in ranking)[a.archetype]:
        print(f"\nThese numbers sit closer to: {ARCHETYPES[ranking[0][1]]['label']}. "
              f"If that is not the intent, the bones need to move.")
    if a.svg:
        print(f"\nDiagram written to {a.svg}")
    print("\nRanges are rules of thumb from typical production vehicles; outside is a question, not a verdict.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
