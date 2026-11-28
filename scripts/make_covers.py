"""Draw the cover picture for each publication tile (assets/covers/<slug>.svg).

Original abstract artwork, one motif per publication; no logos. Run once, or again after
changing a motif:  python3 scripts/make_covers.py
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "covers"
W, H = 800, 450


def svg(bg, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f'<defs>{defs}</defs><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>')


def salesforce_engineering():
    """Layers of context narrowing to the one that matters."""
    out = []
    for i in range(7):
        x, y, w = 150 + i * 46, 60 + i * 34, 420 - i * 26
        op = 0.16 + i * 0.1
        fill = "#f4c95d" if i == 6 else "#ffffff"
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="120" rx="14" fill="{fill}" opacity="{min(op, 1):.2f}"/>')
    out.append('<g fill="#173a5e"><rect x="452" y="292" width="150" height="10" rx="5"/>'
               '<rect x="452" y="316" width="210" height="10" rx="5" opacity=".7"/>'
               '<rect x="452" y="340" width="110" height="10" rx="5" opacity=".7"/></g>')
    return svg("#1f4e79", "".join(out))


def hackernoon():
    """A terminal grid with a few cells lit."""
    random.seed(11)
    out = []
    for r in range(9):
        for c in range(16):
            lit = random.random() < 0.22
            col = "#8fe36b" if lit else "#2c5a3d"
            out.append(f'<rect x="{40 + c * 46}" y="{28 + r * 45}" width="34" height="34" rx="5" fill="{col}" '
                       f'opacity="{1 if lit else .55}"/>')
    out.append('<rect x="408" y="208" width="34" height="34" rx="5" fill="#f4f1e6"/>')
    return svg("#16301f", "".join(out))


def snowflake():
    """A hexagonal lattice, like frost on glass."""
    out = []
    s = 46
    for r in range(-1, 8):
        for c in range(-1, 12):
            cx = c * s * 1.5 + 60
            cy = r * s * math.sqrt(3) + (s * math.sqrt(3) / 2 if c % 2 else 0) + 20
            pts = " ".join(f"{cx + s * math.cos(math.radians(a)):.1f},{cy + s * math.sin(math.radians(a)):.1f}"
                           for a in range(0, 360, 60))
            d = math.hypot(cx - 560, cy - 210)
            op = max(0.12, 0.9 - d / 520)
            fill = "#2f7fc1" if d < 70 else "none"
            out.append(f'<polygon points="{pts}" fill="{fill}" stroke="#2f7fc1" stroke-width="2.2" opacity="{op:.2f}"/>')
    return svg("#e2eff7", "".join(out))


def dev_genius():
    """Brackets around a small graph of ideas."""
    nodes = [(320, 150), (430, 110), (500, 210), (380, 260), (300, 330), (470, 320)]
    edges = [(0, 1), (1, 2), (0, 3), (2, 3), (3, 4), (3, 5), (2, 5)]
    out = [f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="#e9d8f2" '
           'stroke-width="3" opacity=".55"/>' for a, b in edges]
    for i, (x, y) in enumerate(nodes):
        out.append(f'<circle cx="{x}" cy="{y}" r="{22 if i == 3 else 14}" fill="{"#f4c95d" if i == 3 else "#e9d8f2"}"/>')
    out.append('<path d="M210 70 q-50 0 -50 50 v60 q0 45 -40 45 q40 0 40 45 v60 q0 50 50 50" fill="none" '
               'stroke="#e9d8f2" stroke-width="12" stroke-linecap="round"/>')
    out.append('<path d="M590 70 q50 0 50 50 v60 q0 45 40 45 q-40 0 -40 45 v60 q0 50 -50 50" fill="none" '
               'stroke="#e9d8f2" stroke-width="12" stroke-linecap="round"/>')
    return svg("#4a2f5a", "".join(out))


def medium():
    """Columns of text and one line underlined."""
    random.seed(5)
    out = []
    for col in range(3):
        x = 90 + col * 220
        for row in range(11):
            w = random.randint(110, 185)
            y = 70 + row * 30
            mark = (col, row) == (1, 4)
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="4.5" fill="{"#9a6b12" if mark else "#18201d"}" '
                       f'opacity="{1 if mark else .5}"/>')
    out.append('<rect x="306" y="206" width="196" height="3" fill="#9a6b12"/>')
    return svg("#efe6d5", "".join(out))


def dev_community():
    """Lines of code in a dark editor."""
    random.seed(8)
    cols = ["#7dd3fc", "#f4c95d", "#f9a8d4", "#a7f3d0", "#e5e7eb"]
    out = []
    for row in range(10):
        x = 90 + (row % 3) * 34
        y = 70 + row * 33
        for _ in range(random.randint(2, 4)):
            w = random.randint(50, 150)
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="11" rx="5.5" fill="{random.choice(cols)}" opacity=".9"/>')
            x += w + 14
        out.append(f'<rect x="48" y="{y}" width="18" height="11" rx="5.5" fill="#4b5563"/>')
    return svg("#1c1f24", "".join(out))


def dzone():
    """Zones: a quilt of tiles in warm tones."""
    random.seed(3)
    tones = ["#f3d9b8", "#e8a86b", "#d9783f", "#fbeedd", "#8a3a1a"]
    out = []
    for r in range(5):
        for c in range(8):
            out.append(f'<rect x="{c * 100 + 6}" y="{r * 90 + 6}" width="88" height="78" rx="10" '
                       f'fill="{random.choice(tones)}" opacity=".95"/>')
    return svg("#b5532a", "".join(out))


def newsletter():
    """An envelope of findings, for the Substack newsletter."""
    body = ('<rect x="200" y="110" width="400" height="250" rx="16" fill="#fbf6ea"/>'
            '<path d="M200 126 L400 262 L600 126" fill="none" stroke="#9a6b12" stroke-width="7" stroke-linejoin="round"/>'
            '<circle cx="610" cy="118" r="34" fill="#9a6b12"/><rect x="596" y="113" width="28" height="10" rx="5" fill="#fbf6ea"/>'
            '<g fill="#18201d" opacity=".45"><rect x="250" y="292" width="180" height="9" rx="4.5"/>'
            '<rect x="250" y="316" width="120" height="9" rx="4.5"/></g>')
    return svg("#2f4a3c", body)


COVERS = {"salesforce-engineering": salesforce_engineering, "hackernoon": hackernoon, "snowflake": snowflake,
          "dev-genius": dev_genius, "medium": medium, "dev-community": dev_community, "dzone": dzone,
          "newsletter": newsletter}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, draw in COVERS.items():
        (OUT / f"{slug}.svg").write_text(draw(), encoding="utf-8")
    print(f"{len(COVERS)} covers written to {OUT}")
