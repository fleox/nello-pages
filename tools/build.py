#!/usr/bin/env python3
"""Generates the Nello legal pages (static HTML) into the site root.

Text lives in one module per language (en.py, fr.py, de.py, es.py, it.py, ptbr.py).
Run: python3 tools/build.py
"""
import html, importlib, os, sys

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://fleox.github.io/nello-pages/"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LANGS = ["en", "fr", "de", "es", "it", "ptbr"]
PAGES = ["privacy", "terms", "support", "legal"]

mods = {m: importlib.import_module(m) for m in LANGS}
L = [mods[m].L for m in LANGS]


def alternates(page):
    path = f"{page}/" if page else ""
    out = []
    for l in L:
        out.append(f'<link rel="alternate" hreflang="{l["hreflang"]}" href="{BASE}{l["dir"]}/{path}">')
    xd = f"{BASE}en/{path}" if page else BASE
    out.append(f'<link rel="alternate" hreflang="x-default" href="{xd}">')
    return "\n  ".join(out)


def head(l, title, desc, page, depth):
    up = "../" * depth
    path = f"{page}/" if page else ""
    return f"""<!doctype html>
<html lang="{l['hreflang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#F4F1FF" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#120E24" media="(prefers-color-scheme: dark)">
  <meta name="referrer" content="no-referrer">
  <link rel="canonical" href="{BASE}{l['dir']}/{path}">
  {alternates(page)}
  <link rel="icon" type="image/png" href="{up}assets/favicon-64.png">
  <link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{up}assets/style.css">
</head>"""


def header(l, page, depth):
    up = "../" * depth
    hub = "./" if depth == 1 else "../"
    items = []
    for o in L:
        target = f"{up}{o['dir']}/{page + '/' if page else ''}"
        if o is l:
            items.append(f'<li><span aria-current="true" title="{o["name"]}" aria-label="{o["name"]}">{o["short"]}</span></li>')
        else:
            items.append(f'<li><a href="{target}" hreflang="{o["hreflang"]}" lang="{o["hreflang"]}" title="{o["name"]}" aria-label="{o["name"]}">{o["short"]}</a></li>')
    nav = []
    for p in PAGES:
        href = f"{hub}{p}/"
        cur = ' aria-current="page"' if p == page else ""
        nav.append(f'<li><a href="{href}"{cur}>{l["nav"][p]}</a></li>')
    return f"""<body>
<a class="skip" href="#main">{l['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{hub}"><img src="{up}assets/icon-192.png" alt="" width="48" height="48"><span class="brand-name">Nello</span></a>
    <nav aria-label="{l['langs_label']}"><ul class="lang-switch">
      {''.join(items)}
    </ul></nav>
  </div>
  <div class="wrap">
    <nav class="nav" aria-label="{l['pages_label']}"><ul>
      {''.join(nav)}
    </ul></nav>
  </div>
</header>"""


def footer(l, depth):
    hub = "./" if depth == 1 else "../"
    links = "".join(f'<li><a href="{hub}{p}/">{l["nav"][p]}</a></li>' for p in PAGES)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <ul>{links}</ul>
    <p>© 2026 Frederic Leaux · {l['footer']}</p>
  </div>
</footer>
</body>
</html>
"""


def sections(secs):
    out = []
    for i, (title, body) in enumerate(secs, 1):
        cls = "card summary" if title.startswith("!") else "card"
        title = title.lstrip("!")
        out.append(f'<section class="{cls}" aria-labelledby="s{i}">\n<h2 id="s{i}">{title}</h2>\n{body.strip()}\n</section>')
    return "\n".join(out)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


for l in L:
    # Language hub
    cards = "".join(
        f'<li><a class="card" href="{p}/"><span class="card-title">{l["nav"][p]}</span><p>{l["blurb"][p]}</p></a></li>'
        for p in PAGES)
    page = head(l, f"Nello · {l['hub_title']}", l["hub_desc"], "", 1) + header(l, "", 1) + f"""
<main id="main" class="wrap">
<h1>{l['hub_title']}</h1>
<p class="lead">{l['hub_lead']}</p>
<ul class="cards">{cards}</ul>
</main>
""" + footer(l, 1)
    write(f"{OUT}/{l['dir']}/index.html", page)

    for p in PAGES:
        t = l["pages"][p]
        body = sections(t["sections"])
        intro = f'<p class="lead">{t["intro"]}</p>\n' if t.get("intro") else ""
        page = head(l, f"{t['title']} · Nello", t["desc"], p, 2) + header(l, p, 2) + f"""
<main id="main" class="wrap">
<h1>{t['title']}</h1>
<p class="updated">{l['updated']}</p>
{intro}{body}
</main>
""" + footer(l, 2)
        write(f"{OUT}/{l['dir']}/{p}/index.html", page)

# Root: redirect to the browser language, list every language.
langs = "".join(
    f'<li><a class="card" href="{l["dir"]}/" hreflang="{l["hreflang"]}" lang="{l["hreflang"]}"><span class="card-title">{l["name"]}</span><p>'
    + " · ".join(f'<span>{l["nav"][p]}</span>' for p in PAGES) + "</p></a></li>"
    for l in L)
root = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Nello · Legal and support</title>
  <meta name="description" content="Privacy policy, terms of use, support and legal notice of the Nello app.">
  <meta name="color-scheme" content="light dark">
  <meta name="referrer" content="no-referrer">
  <link rel="canonical" href="{BASE}">
  {alternates("")}
  <link rel="icon" type="image/png" href="assets/favicon-64.png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="stylesheet" href="assets/style.css">
  <script>
    (function () {{
      var have = {{en: "en", fr: "fr", de: "de", es: "es", it: "it", pt: "pt-br"}};
      var list = navigator.languages || [navigator.language || "en"];
      for (var i = 0; i < list.length; i++) {{
        var code = String(list[i] || "").toLowerCase().split("-")[0];
        if (have[code]) {{ location.replace(have[code] + "/"); return; }}
      }}
      location.replace("en/");
    }})();
  </script>
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <span class="brand"><img src="assets/icon-192.png" alt="" width="48" height="48"><span class="brand-name">Nello</span></span>
  </div>
</header>
<main id="main" class="wrap">
<h1>Legal and support</h1>
<p class="lead">Choose your language.</p>
<ul class="cards">{langs}</ul>
</main>
</body>
</html>
"""
write(f"{OUT}/index.html", root)

notfound = root.replace("<title>Nello · Legal and support</title>", "<title>Nello · Page not found</title>")
notfound = notfound.split("<script>")[0] + "</head>" + notfound.split("</head>", 1)[1]
notfound = notfound.replace('<link rel="canonical" href="' + BASE + '">', "").replace(alternates(""), "")
notfound = notfound.replace('href="assets/', 'href="/nello-pages/assets/').replace('src="assets/', 'src="/nello-pages/assets/')
for l in L:
    notfound = notfound.replace(f'href="{l["dir"]}/"', f'href="/nello-pages/{l["dir"]}/"')
notfound = notfound.replace("<h1>Legal and support</h1>\n<p class=\"lead\">Choose your language.</p>",
                            "<h1>Page not found</h1>\n<p class=\"lead\">This page does not exist. Choose your language:</p>")
write(f"{OUT}/404.html", notfound)
print("ok")
