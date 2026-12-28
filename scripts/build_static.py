"""Copy data.json into index.html's static HTML, so search engines and visitors without JavaScript
see the same placards, and write the pages behind the picture tiles: writing/ (one per publication, plus an index of every
article), research/ and community/ (one per entry in `collections`). Run after editing data.json:  python3 scripts/build_static.py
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
    if status in ("Accepted", "Presented"):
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


def cover_src(slug, up=""):
    """A photo cover (assets/covers/<slug>.webp) wins over the generated SVG when it exists."""
    ext = "webp" if (ROOT / "assets" / "covers" / f"{slug}.webp").exists() else "svg"
    return f"{up}assets/covers/{slug}.{ext}"


def tile(c, up=""):
    """One publication as a picture tile. `up` is '../' on pages inside writing/."""
    cover = cover_src(c["slug"], up)
    if c.get("external"):
        href, kind, more = c["url"], "Author profile", "Open the profile ↗"
    else:
        href, kind, more = f'{up}writing/{c["slug"]}.html', c.get("count_label") or count(c), c.get("more_label", "See all articles →")
    return (f'<a class="pub" href="{e(href)}"><img src="{e(cover)}" alt="" width="800" height="450" loading="lazy">'
            f'<div class="pub-body"><span class="kind">{e(kind)}</span><h3>{e(c["name"])}</h3>'
            f'<p>{e(c.get("blurb", c.get("meta", "")))}</p><span class="more">{more}</span></div></a>')


NEWSLETTER = {"slug": "newsletter", "name": "Substack newsletter", "url": "https://akshaysharma10.substack.com",
              "count_label": "Newsletter", "more_label": "See the issues →",
              "blurb": "One finding on AI agents that keep data correct, the numbers behind it, and something a data team can do on Monday."}
MONTH_NAMES = {v: k for k, v in MONTHS.items()}


def issues(d):
    """Newsletter issues from posts.json plus the features in data.json, oldest first."""
    nl = d.get("newsletter", {})
    try:
        posts = json.loads((ROOT / "posts.json").read_text(encoding="utf-8")).get("posts", [])
    except (OSError, ValueError):
        posts = []
    out = []
    for p in posts:
        m = re.match(r"(\d{4})-(\d{2})", p.get("date", ""))
        key = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
        out.append({"key": key, "kind": f"{MONTH_NAMES[key[1]]} {key[0]}" if m else "", "title": p["title"], "url": p["url"],
                    "summary": p.get("summary", ""), "image": nl.get("covers", {}).get(p["url"]) or p.get("image", ""),
                    "more": "Read the issue →"})
    for f in nl.get("featured", []):
        out.append({"key": when(f.get("when")), "kind": f'{f.get("when", "")} · {f["kind"]}'.strip(" ·"), "title": f["title"],
                    "url": f["url"], "summary": f.get("summary", ""), "image": f.get("image", ""),
                    "more": f.get("more", "Read the article →")})
    return sorted(out, key=lambda i: i["key"])


def issue_count(d):
    own = sum(1 for i in issues(d) if i["more"].startswith("Read the issue"))
    extra = len(issues(d)) - own
    label = f'{own} issue{"" if own == 1 else "s"}'
    return label + (f' and {extra} feature{"" if extra == 1 else "s"}' if extra else "")


def issue_card(i, up=""):
    src = i["image"] if i["image"].startswith("http") else up + i["image"]
    img = f'<img src="{e(src)}" alt="" width="960" height="720" loading="lazy">' if i["image"] else ""
    return (f'<a class="issue" href="{e(i["url"])}">{img}<div class="issue-body"><span class="kind">{e(i["kind"])}</span>'
            f'<h3>{e(i["title"])}</h3><p>{e(i["summary"])}</p><span class="more">{e(i["more"])}</span></div></a>')


def newsletter_front(d):
    return (f'<a class="nl-front" href="writing/newsletter.html"><img src="{e(cover_src("newsletter"))}" alt="Substack" width="800" '
            f'height="450" loading="lazy"><div class="nl-front-body"><span class="kind">Substack newsletter · {issue_count(d)}</span>'
            f'<h3>AI agents that keep data correct</h3><p>{e(NEWSLETTER["blurb"])}</p>'
            f'<span class="more">See the issues →</span></div></a>')


def write_newsletter(d, cards):
    items = issues(d)
    body = f"""<p class="crumb"><a href="../">Home</a> / <a href="./">Writing</a> / Newsletter</p>
<section class="pub-hero">
  <div>
    <p class="eyebrow">{issue_count(d)}</p>
    <h1>A newsletter on AI agents that keep data correct</h1>
    <p class="lede">{e(NEWSLETTER["blurb"])}</p>
    <a class="btn primary" href="{e(NEWSLETTER["url"])}">Subscribe on Substack ↗</a>
  </div>
  <img src="{e(cover_src("newsletter", "../"))}" alt="Substack" width="800" height="450">
</section>
<p class="sub-h">Issues, oldest first</p>
<div class="issues">{"".join(issue_card(i, "../") for i in items)}</div>
<p class="sub-h">More writing</p>
<div class="pubs">{"".join(tile(o, "../") for o in cards)}</div>"""
    (ROOT / "writing" / "newsletter.html").write_text(
        page("Newsletter | Akshay Sharma", "Issues of Akshay Sharma's Substack newsletter on AI agents that keep data correct.",
             "writing/newsletter.html", body), encoding="utf-8")
    return ["writing/newsletter.html"]


def page(title, description, path, body, current="writing"):
    here = {"research": "../#research", "writing": "../writing/", "community": "../#community"}
    cur = lambda name: ' aria-current="page"' if name == current else ""  # noqa: E731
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
<link rel="stylesheet" href="../assets/pages.css">
<script>try {{ var t = localStorage.getItem('theme'); if (t) document.documentElement.setAttribute('data-theme', t); }} catch (e) {{}}</script>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="../">Akshay Sharma</a>
    <nav aria-label="Main">
      <ul>
        <li><a href="{here["research"]}"{cur("research")}>Research</a></li>
        <li><a href="../#experience">Experience</a></li>
        <li><a href="{here["writing"]}"{cur("writing")}>Writing</a></li>
        <li><a href="{here["community"]}"{cur("community")}>Community</a></li>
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
    listen = f' · <a href="{e(it["listen"])}">Listen on Spotify ↗</a>' if it.get("listen") else ""
    src = f'<span class="src">{e(source)} · <a href="{e(it["url"])}">Read the article ↗</a>{listen}</span>' if source else \
          f'<span class="src"><a href="{e(it["url"])}">Read the article ↗</a>{listen}</span>'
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
  <img src="{e(cover_src(c["slug"], "../"))}" alt="" width="800" height="450">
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


SECTION_NAMES = {"research": "Research", "community": "Community"}


def collection_tile(col, up=""):
    return (f'<a class="pub" href="{up}{col["section"]}/{e(col["slug"])}.html">'
            f'<img src="{e(cover_src(col["slug"], up))}" alt="" width="800" height="450" loading="lazy">'
            f'<div class="pub-body"><span class="kind">{e(col.get("kicker", ""))}</span><h3>{e(col["name"])}</h3>'
            f'<p>{e(col.get("blurb", ""))}</p><span class="more">{e(col.get("more") or "Open the " + col["name"] + " page →")}</span></div></a>')


def group_rows(group, d):
    """The rows of one group: its own `rows`, or rows pulled from the cards named in `from`."""
    rows = [dict(r) for r in group.get("rows", [])]
    for key, name in group.get("from", []):
        found = [c for c in d[key] if c["name"] == name]
        if not found:
            raise SystemExit(f'collections: no card named "{name}" in {key}')
        c = found[0]
        tag = group.get("tag", c.get("status", ""))
        if not c.get("items"):
            rows.append({"title": c["name"], "url": c.get("url", ""), "tag": tag, "meta": c.get("meta", "")})
            continue
        for it in c["items"]:
            if "match" in group and group["match"] not in it["title"]:
                continue
            if "match_note" in group and group["match_note"] not in it.get("note", ""):
                continue
            generic = c["name"] in ("Preprints", "Earlier talks and workshops", "Judge and mentor", "IEEE and IET")
            meta = " · ".join(x for x in ([] if generic else [c["name"], c.get("meta", "")]) + [it.get("note", "")] if x)
            rows.append({"title": it["title"], "url": it.get("url", ""), "tag": tag, "meta": meta})
    return rows


def row_html(r):
    meta = f'<span class="src">{e(r["meta"])}</span>' if r.get("meta") else ""
    return (f'<li><span class="when">{e(r.get("tag", ""))}</span><div><h3>{link(r.get("url"), r["title"])}</h3>'
            f'{meta}</div></li>')


def project_html(b):
    """One repository as a card: name, what it does, how to get it, live GitHub stats."""
    chips = [f'<a href="https://github.com/{e(b["repo"])}">GitHub ↗</a>']
    if b.get("pypi"):
        chips.append(f'<a href="https://pypi.org/project/{e(b["pypi"])}/">PyPI ↗</a>')
    if b.get("doi"):
        chips.append(f'<a href="https://doi.org/{e(b["doi"])}">DOI {e(b["doi"])}</a>')
    install = f'<code class="install">pip install {e(b["pypi"])}</code>' if b.get("pypi") else ""
    return (f'<article class="project"><h3><a href="https://github.com/{e(b["repo"])}">{e(b["name"])}</a></h3>'
            f'<p>{e(b["summary"])}</p>{install}<p class="links">{" ".join(chips)}</p>'
            f'<span class="stats" data-repo="{e(b["repo"])}"></span></article>')


STATS_SCRIPT = """<script>
(function () {
  // Live stars and forks from GitHub's public API; the cards read fine without them.
  var month = new Intl.DateTimeFormat('en', { month: 'short', year: 'numeric' });
  document.querySelectorAll('.stats[data-repo]').forEach(function (s) {
    fetch('https://api.github.com/repos/' + s.getAttribute('data-repo'))
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (j) {
        var parts = [];
        if (j.stargazers_count) parts.push('★ ' + j.stargazers_count);
        if (j.forks_count) parts.push(j.forks_count + (j.forks_count === 1 ? ' fork' : ' forks'));
        if (j.pushed_at) parts.push('updated ' + month.format(new Date(j.pushed_at)));
        s.textContent = parts.join(' · ');
      }).catch(function () {});
  });
  // Combined PyPI downloads, refreshed daily in the profile repository.
  var box = document.getElementById('downloads');
  if (box) fetch('https://raw.githubusercontent.com/akshaysharma1088/akshaysharma1088/main/stats/ecosystem_metrics.json')
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (j) { if (j.total_downloads) { box.textContent = j.total_downloads.toLocaleString('en') + ' downloads on PyPI (DataRanger and pipeverify)'; box.hidden = false; } })
    .catch(function () {});
})();
</script>"""


def write_collections(d):
    made = []
    cols = d.get("collections", [])
    for col in cols:
        section = col["section"]
        (ROOT / section).mkdir(exist_ok=True)
        has_projects = any("projects" in g for g in col["groups"])
        projects = {g["title"]: [b for b in d["benchmarks"] if b.get("category") == g["projects"]]
                    for g in col["groups"] if "projects" in g}
        groups = [(g["title"], projects.get(g["title"]) or group_rows(g, d)) for g in col["groups"]]
        intros = {g["title"]: g.get("intro", "") for g in col["groups"]}
        counts = {g["title"]: g.get("count") for g in col["groups"]}  # a group may state its own count
        anchor = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")  # noqa: E731
        jump = "".join(f'<a href="#{anchor(t)}">{e(t)} <b>{counts[t] or len(rows)}</b></a>' for t, rows in groups)
        def block(t, rows):
            intro = f'<p class="group-intro">{e(intros[t])}</p>' if intros[t] else ""
            if t in projects:
                inner = f'<div class="projects">{"".join(project_html(b) for b in rows)}</div>'
            else:
                inner = f'<ul class="articles rows">{"".join(row_html(r) for r in rows)}</ul>'
            return f'<section class="group" id="{anchor(t)}"><h2>{e(t)}</h2>{intro}{inner}</section>'

        blocks = "".join(block(t, rows) for t, rows in groups)
        extra = '<p class="stat" id="downloads" hidden></p>' if has_projects else ""
        others = "".join(collection_tile(o, "../") for o in cols if o["section"] == section and o is not col)
        body = f"""<p class="crumb"><a href="../">Home</a> / <a href="../#{section}">{SECTION_NAMES[section]}</a> / {e(col["name"])}</p>
<section class="pub-hero">
  <div>
    <p class="eyebrow">{e(col.get("kicker", ""))}</p>
    <h1>{e(col["name"])}</h1>
    <p class="lede">{e(col.get("blurb", ""))}</p>
    <nav class="jump" aria-label="On this page">{jump}</nav>
    {extra}
  </div>
  <img src="{e(cover_src(col["slug"], "../"))}" alt="" width="800" height="450">
</section>
{blocks}
<p class="sub-h">More in {SECTION_NAMES[section].lower()}</p>
<div class="pubs">{others}</div>{STATS_SCRIPT if has_projects else ""}"""
        path = f'{section}/{col["slug"]}.html'
        (ROOT / path).write_text(page(f'{col["name"]} | Akshay Sharma', f'Akshay Sharma: {col["name"]}. {col.get("blurb", "")}',
                                      path, body, current=section), encoding="utf-8")
        made.append(path)
    return made


def main():
    d = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    blocks = {
        "runlog": "".join(f'<li{" class=\"more\"" if i >= 5 else ""}><time>{e(r["date"])}</time><span>{e(r["text"])}</span></li>' for i, r in enumerate(d["runlog"])),
        "research-cards": "".join(collection_tile(c) for c in d["collections"] if c["section"] == "research"),
        "outlet-cards": "".join(tile(c) for c in d["outlet_cards"]),
        "community-tiles": "".join(collection_tile(c) for c in d["collections"] if c["section"] == "community"),
        "newsletter-front": newsletter_front(d),
    }
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    for name, body in blocks.items():
        pattern = re.compile(rf"(<!-- gen:{name} -->).*?(<!-- /gen:{name} -->)", re.S)
        if not pattern.search(home):
            raise SystemExit(f"marker gen:{name} not found in index.html")
        home = pattern.sub(lambda m: m.group(1) + body + m.group(2), home)
    (ROOT / "index.html").write_text(home, encoding="utf-8")
    made = write_pages(d["outlet_cards"]) + write_newsletter(d, d["outlet_cards"]) + write_collections(d)
    print(f"index.html and {len(made)} pages (writing/, research/, community/) updated from data.json")


if __name__ == "__main__":
    main()
