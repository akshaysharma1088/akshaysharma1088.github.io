"""Draw the cover picture for each tile on the site (assets/covers/<slug>.svg).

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


def ieee():
    """Circuit traces running between pads."""
    random.seed(21)
    out = []
    for i in range(9):
        y = 50 + i * 44
        x1, x2 = random.randint(40, 260), random.randint(520, 760)
        bend = random.randint(300, 480)
        y2 = y + random.choice([-44, 0, 44])
        out.append(f'<path d="M{x1} {y} H{bend} L{bend + 40} {y2} H{x2}" fill="none" stroke="#9fd0f5" '
                   f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>')
        out.append(f'<circle cx="{x1}" cy="{y}" r="9" fill="#f4c95d"/><circle cx="{x2}" cy="{y2}" r="9" fill="#ffffff"/>')
    out.append('<rect x="340" y="170" width="120" height="110" rx="12" fill="#0d2740" stroke="#9fd0f5" stroke-width="5"/>'
               '<rect x="368" y="198" width="64" height="54" rx="6" fill="#f4c95d"/>')
    return svg("#12395c", "".join(out))


def iet_wiley():
    """An open journal."""
    out = ['<path d="M400 96 C330 70 230 70 150 92 V366 C230 344 330 344 400 370 Z" fill="#fbf6ea"/>',
           '<path d="M400 96 C470 70 570 70 650 92 V366 C570 344 470 344 400 370 Z" fill="#f1e6cf"/>',
           '<line x1="400" y1="96" x2="400" y2="370" stroke="#1f5b57" stroke-width="5"/>']
    for i in range(7):
        y = 138 + i * 28
        out.append(f'<rect x="190" y="{y}" width="{170 - (i % 3) * 22}" height="8" rx="4" fill="#1f5b57" opacity=".55"/>')
        out.append(f'<rect x="440" y="{y}" width="{170 - ((i + 1) % 3) * 22}" height="8" rx="4" fill="#1f5b57" opacity=".55"/>')
    out.append('<rect x="440" y="138" width="150" height="8" rx="4" fill="#9a6b12"/>')
    return svg("#1f5b57", "".join(out))


def preprints():
    """A stack of working papers."""
    out = []
    for i, (dx, rot) in enumerate([(-36, -7), (10, 4), (-6, -2)]):
        out.append(f'<g transform="translate({dx} {i * 6}) rotate({rot} 400 225)"><rect x="270" y="70" width="260" height="320" rx="8" '
                   f'fill="{["#e4d8bf", "#efe6d2", "#fbf7ec"][i]}" stroke="#18201d" stroke-opacity=".18" stroke-width="2"/>'
                   + ("".join(f'<rect x="300" y="{112 + k * 30}" width="{200 - (k % 3) * 34}" height="9" rx="4.5" fill="#18201d" opacity=".5"/>'
                              for k in range(8)) if i == 2 else "") + "</g>")
    out.append('<rect x="294" y="106" width="150" height="14" rx="7" fill="#9a6b12" transform="rotate(-2 400 225)"/>')
    return svg("#cdbf9f", "".join(out))


def speaking():
    """Sound spreading from one voice."""
    out = [f'<circle cx="170" cy="225" r="{40 + i * 62}" fill="none" stroke="#e8f3ec" stroke-width="{7 - i * 0.6:.1f}" '
           f'opacity="{0.9 - i * 0.11:.2f}"/>' for i in range(8)]
    out.append('<circle cx="170" cy="225" r="28" fill="#f4c95d"/>')
    return svg("#234a3b", "".join(out))


def peer_review():
    """A manuscript with marks in the margin."""
    out = ['<rect x="230" y="50" width="340" height="350" rx="10" fill="#fbf7ec"/>']
    for k in range(9):
        y = 92 + k * 32
        out.append(f'<rect x="300" y="{y}" width="{230 - (k % 4) * 30}" height="9" rx="4.5" fill="#18201d" opacity=".45"/>')
    for y, kind in [(88, "check"), (184, "mark"), (280, "check")]:
        if kind == "check":
            out.append(f'<path d="M252 {y + 8} l9 10 l18 -22" fill="none" stroke="#2f6b45" stroke-width="5" '
                       'stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            out.append(f'<path d="M254 {y} q10 14 0 28" fill="none" stroke="#c2552d" stroke-width="5" stroke-linecap="round"/>'
                       f'<rect x="300" y="{y + 4}" width="170" height="9" rx="4.5" fill="#c2552d" opacity=".8"/>')
    return svg("#55633a", "".join(out))


def judging():
    """Score bars, one above the rest."""
    bars = [(150, 150), (270, 230), (390, 300), (510, 190), (630, 120)]
    out = [f'<rect x="{x - 40}" y="{390 - h}" width="80" height="{h}" rx="10" fill="{"#f4c95d" if h == 300 else "#3a4743"}"/>'
           for x, h in bars]
    out.append('<path d="M390 14 l11 23 l25 3 l-18 17 l5 25 l-23 -12 l-23 12 l5 -25 l-18 -17 l25 -3 z" fill="#f4c95d"/>')
    return svg("#18201d", "".join(out))


def memberships():
    """A seal with ribbons."""
    pts = " ".join(f"{400 + (118 if i % 2 else 100) * math.cos(math.radians(i * 15)):.1f},"
                   f"{200 + (118 if i % 2 else 100) * math.sin(math.radians(i * 15)):.1f}" for i in range(24))
    body = ('<path d="M352 280 L322 420 L372 388 L400 430 Z" fill="#b98a2e"/><path d="M448 280 L478 420 L428 388 L400 430 Z" fill="#9a6b12"/>'
            f'<polygon points="{pts}" fill="#f4c95d"/><circle cx="400" cy="200" r="74" fill="none" stroke="#1d3a5f" stroke-width="6"/>'
            '<path d="M366 200 l24 26 l46 -54" fill="none" stroke="#1d3a5f" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg("#1d3a5f", body)


def open_source():
    """A commit graph: branches leave the main line and merge back."""
    main_y, xs = 250, [90, 190, 290, 390, 490, 590, 700]
    out = [f'<line x1="60" y1="{main_y}" x2="740" y2="{main_y}" stroke="#7cc49a" stroke-width="7" stroke-linecap="round"/>']
    for x1, x2, y, col in [(190, 390, 150, "#f4c95d"), (290, 590, 350, "#9fd0f5"), (490, 700, 130, "#f4c95d")]:
        out.append(f'<path d="M{x1} {main_y} C{x1 + 40} {main_y} {x1 + 30} {y} {x1 + 80} {y} H{x2 - 80} C{x2 - 30} {y} {x2 - 40} {main_y} {x2} {main_y}" '
                   f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
        for k in range(1, int((x2 - x1 - 160) / 60) + 2):
            out.append(f'<circle cx="{x1 + 80 + (k - 1) * 60}" cy="{y}" r="11" fill="#10201a" stroke="{col}" stroke-width="5"/>')
    for x in xs:
        out.append(f'<circle cx="{x}" cy="{main_y}" r="14" fill="#10201a" stroke="#7cc49a" stroke-width="6"/>')
    out.append(f'<circle cx="700" cy="{main_y}" r="22" fill="#7cc49a"/><path d="M690 {main_y} l8 9 l14 -18" fill="none" stroke="#10201a" '
               'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg("#10201a", "".join(out))


def springer():
    """A journal article opening into branching ideas."""
    out = ['<rect x="250" y="60" width="300" height="330" rx="12" fill="#fbf7ec"/>',
           '<rect x="284" y="96" width="190" height="14" rx="7" fill="#1d4f3a"/>']
    for k in range(5):
        out.append(f'<rect x="284" y="{138 + k * 26}" width="{232 - (k % 3) * 36}" height="8" rx="4" fill="#18201d" opacity=".45"/>')
    nodes = [(330, 300), (400, 270), (470, 300), (400, 340)]
    for a, b in [(0, 1), (1, 2), (1, 3), (0, 3), (2, 3)]:
        out.append(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="#1d4f3a" stroke-width="3" opacity=".6"/>')
    for i, (x, y) in enumerate(nodes):
        out.append(f'<circle cx="{x}" cy="{y}" r="{11 if i == 1 else 8}" fill="{"#f4c95d" if i == 1 else "#1d4f3a"}"/>')
    out.append('<path d="M150 90 q-40 0 -40 40 v190 q0 40 40 40" fill="none" stroke="#9bd3b4" stroke-width="10" stroke-linecap="round"/>')
    out.append('<path d="M650 90 q40 0 40 40 v190 q0 40 -40 40" fill="none" stroke="#9bd3b4" stroke-width="10" stroke-linecap="round"/>')
    return svg("#1d4f3a", "".join(out))


def iet_engx():
    """Two near-identical rows, one ringed: the fix that needs proof."""
    out = []
    for i in range(6):
        y = 70 + i * 52
        w = 360 - i * 18
        out.append(f'<rect x="150" y="{y}" width="{w}" height="26" rx="13" fill="#ffffff" opacity="{0.25 + i * 0.05:.2f}"/>')
    out.append('<rect x="150" y="174" width="360" height="26" rx="13" fill="#f4c95d"/>')
    out.append('<rect x="150" y="226" width="342" height="26" rx="13" fill="#f4c95d" opacity=".55"/>')
    out.append('<ellipse cx="330" cy="200" rx="205" ry="48" fill="none" stroke="#ffffff" stroke-width="5"/>')
    out.append('<circle cx="640" cy="225" r="58" fill="none" stroke="#9bd3b4" stroke-width="10"/>')
    out.append('<path d="M612 226 l20 20 l40 -46" fill="none" stroke="#9bd3b4" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg("#12355b", "".join(out))


def aws_builder_center():
    """A key that opens the table, and one cell in it that is still wrong."""
    out = []
    for r in range(4):
        for c in range(5):
            x, y = 300 + c * 84, 86 + r * 72
            wrong = (r, c) == (2, 3)
            out.append(f'<rect x="{x}" y="{y}" width="70" height="56" rx="10" fill="{"#f4c95d" if wrong else "#ffffff"}" '
                       f'opacity="{1 if wrong else 0.18 + 0.03 * ((r + c) % 3):.2f}"/>')
    out.append('<circle cx="150" cy="225" r="54" fill="none" stroke="#9bd3b4" stroke-width="16"/>')
    out.append('<path d="M204 225 h70 m-22 0 v30 m-26 -30 v22" fill="none" stroke="#9bd3b4" stroke-width="16" '
               'stroke-linecap="round" stroke-linejoin="round"/>')
    return svg("#1f2a44", "".join(out))


def media():
    """Two voices in conversation."""
    body = ('<rect x="130" y="80" width="330" height="170" rx="28" fill="#f4c95d"/>'
            '<path d="M200 250 l-10 60 l70 -60 z" fill="#f4c95d"/>'
            '<g fill="#3b2a12"><rect x="170" y="125" width="250" height="14" rx="7"/>'
            '<rect x="170" y="160" width="190" height="14" rx="7" opacity=".75"/>'
            '<rect x="170" y="195" width="120" height="14" rx="7" opacity=".75"/></g>'
            '<rect x="350" y="210" width="320" height="150" rx="28" fill="#fbf7ec"/>'
            '<path d="M600 360 l14 52 l-74 -52 z" fill="#fbf7ec"/>'
            '<g fill="#5a3a1a"><rect x="390" y="250" width="240" height="14" rx="7" opacity=".7"/>'
            '<rect x="390" y="285" width="170" height="14" rx="7" opacity=".7"/></g>')
    return svg("#7a4b22", body)


COVERS = {"salesforce-engineering": salesforce_engineering, "hackernoon": hackernoon, "snowflake": snowflake,
          "dev-genius": dev_genius, "medium": medium, "dev-community": dev_community, "iet-engx": iet_engx, "aws-builder-center": aws_builder_center, "dzone": dzone,
          "newsletter": newsletter, "ieee": ieee, "iet-wiley": iet_wiley, "springer": springer,
          "preprints": preprints, "speaking": speaking, "peer-review": peer_review, "judging": judging,
          "memberships": memberships, "open-source": open_source, "media": media}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, draw in COVERS.items():
        (OUT / f"{slug}.svg").write_text(draw(), encoding="utf-8")
    print(f"{len(COVERS)} covers written to {OUT}")
