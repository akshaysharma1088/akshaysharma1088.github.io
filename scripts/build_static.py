"""Copy data.json into index.html's static HTML, so search engines and visitors without JavaScript
see the same placards, and write the pages under writing/ (one per publication, plus an index of every
article). Run after editing data.json:  python3 scripts/build_static.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
e = html.escape


def link(url, text):
    return f'<a href="{e(url)}">{e(text)}</a>' if url else f"<span>{e(text)}</span>"


def tag_class(status):
    if status == "Published":
        return "tag pub"
    if status == "Preprint":
        return "tag pre"
    if status == "Accepted":
        return "tag acc"
    if re.search("keynote|talk", status, re.I):
        return "tag inv"
    return "tag"


def card(c):
    out = [f'<article class="card{" wide" if c.get("wide") else ""}">', '<div class="card-top">',
           f'<span class="kind">{e(c["kind"])}</span>']
    if c.get("status"):
        out.append(f'<span class="{tag_class(c["status"])}">{e(c["status"])}</span>')
    out.append("</div>")
    mark = c.get("mark") or c["name"][:3].upper()
    logo_file = ROOT / c["logo"] if c.get("logo") else None
    if logo_file and logo_file.exists():
        logo = f'<img src="{e(c["logo"])}" alt="">'
    else:
        logo = f"<b>{e(mark)}</b>"
    out.append(f'<div class="head"><div class="logo">{logo}</div><div>')
    out.append(f'<h3>{link(c.get("url"), c["name"])}</h3>')
    if c.get("meta"):
        out.append(f'<p class="where">{e(c["meta"])}</p>')
    out.append("</div></div>")
    if c.get("items"):
        out.append("<ul>")
        for it in c["items"]:
            note = f'<span class="note">{e(it["note"])}</span>' if it.get("note") else ""
            out.append(f'<li>{link(it.get("url"), it["title"])}{note}</li>')
        out.append("</ul>")
    out.append("</article>")
    return "".join(out)


def bench(b):
    parts = [f'<a href="https://github.com/{e(b["repo"])}"><b>{e(b["name"])}</b><span>{e(b["summary"])}</span>',
             f'<code>github.com/{e(b["repo"])}</code>']
    if b.get("doi"):
        parts.append(f'<code>DOI {e(b["doi"])}</code>')
    if b.get("pypi"):
        parts.append(f'<span class="pypi">pip install {e(b["pypi"])}</span>')
    parts.append("</a>")
    return "".join(parts)


MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
SITE = "https://akshaysharma1088.github.io/"


def when(note):
    """'Nov 2026' -> (2026, 11); anything else sorts last."""
    m = re.fullmatch(r"([A-Z][a-z]{2}) (\d{4})", note or "")
    return (int(m.group(2)), MONTHS[m.group(1)]) if m and m.group(1) in MONTHS else (0, 0)


def count(c):
    n = len(c.get("items", []))
    return f"{n} article" + ("" if n == 1 else "s")


def tile(c, up=""):
    """One publication as a picture tile. `up` is '../' on pages inside writing/."""
    cover = f'{up}assets/covers/{c["slug"]}.svg'
    if c.get("external"):
        href, kind, more = c["url"], "Author profile", "Open the profile ↗"
    else:
        href, kind, more = f'{up}writing/{c["slug"]}.html', count(c), "See all articles →"
    return (f'<a class="pub" href="{e(href)}"><img src="{e(cover)}" alt="" width="800" height="450" loading="lazy">'
            f'<div class="pub-body"><span class="kind">{e(kind)}</span><h3>{e(c["name"])}</h3>'
            f'<p>{e(c.get("blurb", c.get("meta", "")))}</p><span class="more">{more}</span></div></a>')


NEWSLETTER = {"slug": "newsletter", "name": "Substack newsletter", "url": "https://akshaysharma10.substack.com",
              "external": True, "blurb": "Every two weeks: one finding on AI agents that keep data correct."}


def page(title, description, path, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="author" content="Akshay Sharma">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,400;0,500;1,400&family=Public+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/writing.css">
<script>try {{ var t = localStorage.getItem('theme'); if (t) document.documentElement.setAttribute('data-theme', t); }} catch (e) {{}}</script>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="../">Akshay Sharma</a>
    <nav aria-label="Main">
      <ul>
        <li><a href="../#research">Research</a></li>
        <li><a href="../#experience">Experience</a></li>
        <li><a href="./" aria-current="page">Writing</a></li>
        <li><a href="../#community">Community</a></li>
        <li><a href="../#contact">Contact</a></li>
        <li><button type="button" class="theme" id="theme" aria-label="Switch light or dark theme">◐</button></li>
      </ul>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer>
  <div class="wrap">
    <span>© 2026 Akshay Sharma</span>
    <span>Views are my own.</span>
  </div>
</footer>
<script>
(function () {{
  var root = document.documentElement, btn = document.getElementById('theme');
  btn.addEventListener('click', function () {{
    var dark = root.getAttribute('data-theme') ? root.getAttribute('data-theme') === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    var next = dark ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try {{ localStorage.setItem('theme', next); }} catch (e) {{}}
  }});
}})();
</script>
</body>
</html>
"""


def article_row(it, source=None):
    src = f'<span class="src">{e(source)} · <a href="{e(it["url"])}">Read the article ↗</a></span>' if source else \
          f'<span class="src"><a href="{e(it["url"])}">Read the article ↗</a></span>'
    return (f'<li><span class="when">{e(it.get("note", ""))}</span><div><h2>{link(it["url"], it["title"])}</h2>'
            f'{src}</div></li>')


def write_pages(cards):
    out = ROOT / "writing"
    out.mkdir(exist_ok=True)
    inner = [c for c in cards if not c.get("external")]
    for c in inner:
        items = sorted(c["items"], key=lambda it: when(it.get("note")), reverse=True)
        others = "".join(tile(o, "../") for o in cards if o is not c)
        body = f"""<p class="crumb"><a href="../">Home</a> / <a href="./">Writing</a> / {e(c["name"])}</p>
<section class="pub-hero">
  <div>
    <p class="eyebrow">{e(count(c))}</p>
    <h1>{e(c["name"])}</h1>
    <p class="lede">{e(c.get("blurb", ""))}</p>
    <a class="btn" href="{e(c["url"])}">Visit {e(c["name"])} ↗</a>
  </div>
  <img src="../assets/covers/{e(c["slug"])}.svg" alt="" width="800" height="450">
</section>
<ul class="articles">{"".join(article_row(it) for it in items)}</ul>
<p class="sub-h">More writing</p>
<div class="pubs">{others}</div>"""
        (out / f'{c["slug"]}.html').write_text(
            page(f'{c["name"]} articles | Akshay Sharma', f'Articles by Akshay Sharma in {c["name"]}. {c.get("blurb", "")}',
                 f'writing/{c["slug"]}.html', body), encoding="utf-8")
    everything = sorted(((it, c["name"]) for c in inner for it in c["items"]),
                        key=lambda p: when(p[0].get("note")), reverse=True)
    body = f"""<p class="crumb"><a href="../">Home</a> / Writing</p>
<p class="eyebrow">{len(everything)} articles in {len(inner)} publications</p>
<h1>Writing</h1>
<p class="lede">Articles on data engineering, Snowflake and AI agents that keep production data correct. Pick a publication, or scroll for everything, newest first.</p>
<div class="pubs">{"".join(tile(c, "../") for c in cards)}{tile(NEWSLETTER, "../")}</div>
<p class="sub-h">Everything, newest first</p>
<ul class="articles">{"".join(article_row(it, name) for it, name in everything)}</ul>"""
    (out / "index.html").write_text(
        page("Writing | Akshay Sharma", "Every article by Akshay Sharma, by publication: Salesforce Engineering, "
             "HackerNoon, Snowflake Builders Blog and more.", "writing/", body), encoding="utf-8")
    return [f'writing/{c["slug"]}.html' for c in inner] + ["writing/"]


def main():
    d = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    blocks = {
        "runlog": "".join(f'<li><time>{e(r["date"])}</time><span>{e(r["text"])}</span></li>' for r in d["runlog"]),
        "research-cards": "".join(card(c) for c in d["research_cards"]),
        "bench": "".join(bench(b) for b in d["benchmarks"]),
        "outlet-cards": "".join(tile(c) for c in d["outlet_cards"]),
        "speaking-cards": "".join(card(c) for c in d["speaking_cards"]),
        "service-cards": "".join(card(c) for c in d["service_cards"]),
    }
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    for name, body in blocks.items():
        pattern = re.compile(rf"(<!-- gen:{name} -->).*?(<!-- /gen:{name} -->)", re.S)
        if not pattern.search(home):
            raise SystemExit(f"marker gen:{name} not found in index.html")
        home = pattern.sub(lambda m: m.group(1) + body + m.group(2), home)
    (ROOT / "index.html").write_text(home, encoding="utf-8")
    made = write_pages(d["outlet_cards"])
    print(f"index.html and {len(made)} pages under writing/ updated from data.json")


if __name__ == "__main__":
    main()
