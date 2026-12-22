#!/usr/bin/env python3
"""Generates the Nello website (static HTML) into the site root.

- /<lang>/            landing (promo) page: text in promo_<lang>.py, layout in landing.py
- /<lang>/<page>/     legal pages: text in <lang>.py (en.py, fr.py, de.py, es.py, it.py, ptbr.py)
Images come from tools/images.py (assets/img/). Run: python3 tools/build.py
"""
import html, importlib, json, os, re, sys

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nello.games/"          # custom domain (CNAME), always with the trailing slash
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LANGS = ["en", "fr", "de", "es", "it", "ptbr"]
PAGES = ["privacy", "terms", "support", "legal"]

# The app's Apple ID (digits only, App Store Connect › App Information › Apple ID).
# None while the app is not live: the landing pages then show a "Coming soon to the
# App Store" pill (no badge, no link) and no Smart App Banner. Once live, set it
# (e.g. "6712345678") and rebuild: the official badge and link, the Smart App
# Banner meta (apple-itunes-app) and the App Store URL in the JSON-LD all appear.
APP_STORE_ID = "6849631638"
APP_STORE_URL = f"https://apps.apple.com/app/id{APP_STORE_ID}" if APP_STORE_ID else None

# Last significant change, ISO dates, used as <lastmod> in sitemap.xml. Change
# "landing" when a landing text or image changes, "legal" when a legal text changes
# (together with the "Last updated" line of every tools/<lang>.py).
UPDATED = {"landing": "2026-12-19", "legal": "2026-12-19"}

PUBLISHER = "Frederic Leaux"
EMAIL = "frederic.leaux@gmail.com"

mods = {m: importlib.import_module(m) for m in LANGS}
L = [mods[m].L for m in LANGS]
PROMO = {mods[m].L["dir"]: importlib.import_module("promo_" + m).P for m in LANGS}
import landing
OG_LOCALE = {"en": "en_US", "fr": "fr_FR", "de": "de_DE", "es": "es_ES", "it": "it_IT", "pt-br": "pt_BR"}
CURRENCY = {"en": "USD", "fr": "EUR", "de": "EUR", "es": "EUR", "it": "EUR", "pt-br": "BRL"}
SCREENS = ["today", "attention", "math", "spatial", "logic", "result", "progress", "wardrobe"]
E = html.escape


def url(l, page=""):
    return f"{BASE}{l['dir']}/{page + '/' if page else ''}"


def alternates(page):
    out = [f'<link rel="alternate" hreflang="{l["hreflang"]}" href="{url(l, page)}">' for l in L]
    xd = url(L[0], page) if page else BASE
    out.append(f'<link rel="alternate" hreflang="x-default" href="{xd}">')
    return "\n  ".join(out)


def social(l, title, desc, page_url, img_alt):
    """Open Graph + Twitter card. The image is the 1200 × 630 card of the language."""
    img = f"{BASE}assets/img/{l['dir']}/og.jpg"
    others = "".join(f'\n  <meta property="og:locale:alternate" content="{OG_LOCALE[o["dir"]]}">' for o in L if o is not l)
    return f"""
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Nello">
  <meta property="og:title" content="{E(title)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="{page_url}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{E(img_alt)}">
  <meta property="og:locale" content="{OG_LOCALE[l['dir']]}">{others}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{E(title)}">
  <meta name="twitter:description" content="{E(desc)}">
  <meta name="twitter:image" content="{img}">
  <meta name="twitter:image:alt" content="{E(img_alt)}">"""


def ld(*nodes):
    """One JSON-LD <script> holding a @graph."""
    data = json.dumps({"@context": "https://schema.org", "@graph": list(nodes)}, ensure_ascii=False, indent=1)
    return '\n  <script type="application/ld+json">\n' + data.replace("</", "<\\/") + "\n  </script>"


def text(fragment):
    """Visible text of an HTML fragment (for JSON-LD answers and llms-full.txt)."""
    t = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


PERSON = {"@type": "Person", "@id": BASE + "#publisher", "name": PUBLISHER, "email": "mailto:" + EMAIL, "url": BASE}
WEBSITE = {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "Nello",
           "inLanguage": [l["hreflang"] for l in L], "publisher": {"@id": BASE + "#publisher"}}


def app_node(l, p):
    node = {
        "@type": "MobileApplication", "@id": BASE + "#app", "name": "Nello",
        "description": p["desc"], "url": url(l),
        "applicationCategory": "GameApplication",
        "operatingSystem": "iOS 18.0 or later, iPadOS 18.0 or later",
        "availableOnDevice": "iPhone, iPad",
        "inLanguage": [o["hreflang"] for o in L],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": CURRENCY[l["dir"]], "category": "free"},
        "image": BASE + "assets/icon-512.png",
        "screenshot": [f"{BASE}assets/img/{l['dir']}/{s}.webp" for s in SCREENS],
        "featureList": [t for _, t, _ in p["why"]],
        "author": {"@id": BASE + "#publisher"}, "publisher": {"@id": BASE + "#publisher"},
    }
    if APP_STORE_URL:
        node.update({"installUrl": APP_STORE_URL, "downloadUrl": APP_STORE_URL, "sameAs": [APP_STORE_URL]})
    return node


def faq_node(page_url, l, pairs):
    """FAQPage from question/answer pairs shown on the page (answers as plain text)."""
    return {"@type": "FAQPage", "@id": page_url + "#faq", "inLanguage": l["hreflang"],
            "mainEntity": [{"@type": "Question", "name": text(q),
                            "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in pairs]}


def head(l, title, desc, page, up, extra="", robots="index, follow, max-image-preview:large, max-snippet:-1",
         canonical=True, banner=True):
    """<head> of every page. up: path prefix to the site root ("../", "../../", "" or "/")."""
    lang = l["hreflang"] if l else "en"
    links = ""
    if canonical:
        links = f'\n  <link rel="canonical" href="{url(l, page) if l else BASE}">\n  {alternates(page)}'
    smart = f'\n  <meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">' if (APP_STORE_ID and banner) else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}">
  <meta name="robots" content="{robots}">
  <meta name="author" content="{PUBLISHER}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#F4F1FF" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#120E24" media="(prefers-color-scheme: dark)">
  <meta name="referrer" content="no-referrer">{smart}{links}
  <link rel="icon" href="{up}favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="32x32" href="{up}assets/favicon-32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="{up}assets/favicon-16.png">
  <link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
  <link rel="manifest" href="{up}site.webmanifest">
  <link rel="preload" href="{up}assets/fonts/Manrope-ExtraBold.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{up}assets/style.css">{extra}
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
    <a class="brand" href="{hub}"><img src="{up}assets/logo-96.webp" alt="" width="48" height="48"><span class="brand-name">Nello</span></a>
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




# ---------------------------------------------------------------- pages

for l in L:
    # Landing (promo) page = language hub
    p = PROMO[l["dir"]]
    u = url(l)
    og_alt = f"{p['og_title']} · {p['h1']}"
    extra = (f'\n  <link rel="preload" as="image" href="../assets/img/{l["dir"]}/today.webp" fetchpriority="high">'
             '\n  <link rel="stylesheet" href="../assets/promo.css">'
             + social(l, p["og_title"], p["og_desc"], u, og_alt)
             + ld(WEBSITE, PERSON,
                  {"@type": "WebPage", "@id": u, "url": u, "name": p["title"], "description": p["desc"],
                   "inLanguage": l["hreflang"], "isPartOf": {"@id": BASE + "#website"},
                   "about": {"@id": BASE + "#app"}, "mainEntity": {"@id": BASE + "#app"},
                   "primaryImageOfPage": f"{BASE}assets/img/{l['dir']}/og.jpg"},
                  app_node(l, p),
                  faq_node(u, l, p["faq"])))
    h = head(l, p["title"], p["desc"], "", "../", extra)
    write(f"{OUT}/{l['dir']}/index.html", landing.page(l, p, L, h, APP_STORE_URL))

    for pg in PAGES:
        t = l["pages"][pg]
        u = url(l, pg)
        title = f"{t['title']} · {PROMO[l['dir']]['og_title']}"  # unique in every language
        nodes = [WEBSITE, PERSON,
                 {"@type": "WebPage", "@id": u, "url": u, "name": title, "description": t["desc"],
                  "inLanguage": l["hreflang"], "isPartOf": {"@id": BASE + "#website"},
                  "about": {"@id": BASE + "#app"}, "dateModified": UPDATED["legal"],
                  "breadcrumb": {"@id": u + "#breadcrumb"}},
                 {"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": [
                     {"@type": "ListItem", "position": 1, "name": "Nello", "item": url(l)},
                     {"@type": "ListItem", "position": 2, "name": t["title"], "item": u}]}]
        if pg == "support":
            pairs = re.findall(r"<details><summary>(.*?)</summary>\s*(.*?)</details>",
                               "".join(b for _, b in t["sections"]), re.S)
            if pairs:
                nodes.append(faq_node(u, l, pairs))
        extra = social(l, title, t["desc"], u, f"{PROMO[l['dir']]['og_title']} · {PROMO[l['dir']]['h1']}") + ld(*nodes)
        body = sections(t["sections"])
        intro = f'<p class="lead">{t["intro"]}</p>\n' if t.get("intro") else ""
        page = head(l, title, t["desc"], pg, "../../", extra) + header(l, pg, 2) + f"""
<main id="main" class="wrap">
<h1>{t['title']}</h1>
<p class="updated">{l['updated']}</p>
{intro}{body}
</main>
""" + footer(l, 2)
        write(f"{OUT}/{l['dir']}/{pg}/index.html", page)


# ---------------------------------------------------------------- root and 404

def chooser(prefix):
    return "".join(
        f'<li><a class="card" href="{prefix}{l["dir"]}/" hreflang="{l["hreflang"]}" lang="{l["hreflang"]}"><span class="card-title">{l["name"]}</span><p>'
        + E(PROMO[l["dir"]]["eyebrow"]) + "</p></a></li>"
        for l in L)


def brand(prefix):
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{prefix}"><img src="{prefix}assets/logo-96.webp" alt="" width="48" height="48"><span class="brand-name">Nello</span></a>
  </div>
</header>"""


EN = PROMO["en"]
ROOT_TITLE = "Nello: Brain Games for iPhone and iPad"
ROOT_DESC = "Nello: 58 smart games that train memory, attention, logic and five more abilities, in six languages. Choose your language."
REDIRECT = """
  <script>
    (function () {
      var have = {en: "en", fr: "fr", de: "de", es: "es", it: "it", pt: "pt-br"};
      var list = navigator.languages || [navigator.language || "en"];
      for (var i = 0; i < list.length; i++) {
        var code = String(list[i] || "").toLowerCase().split("-")[0];
        if (have[code]) { location.replace(have[code] + "/"); return; }
      }
      location.replace("en/");
    })();
  </script>"""

# Root (x-default): redirects to the browser language, lists every language.
root_extra = social(L[0], ROOT_TITLE, ROOT_DESC, BASE, f"{EN['og_title']} · {EN['h1']}")
root_extra += ld(WEBSITE, PERSON, app_node(L[0], EN)) + REDIRECT
root = head(None, ROOT_TITLE, ROOT_DESC, "", "", root_extra) + f"""
<body>
{brand("")}
<main id="main" class="wrap">
<h1>Nello: Brain Games</h1>
<p class="lead">Choose your language.</p>
<ul class="cards">{chooser("")}</ul>
</main>
</body>
</html>
"""
write(f"{OUT}/index.html", root)

# 404: served at any missing path, so every link is absolute from the site root.
en_links = "".join(f'<li><a href="/en/{pg}/">{E(L[0]["nav"][pg])}</a></li>' for pg in PAGES)
notfound = head(None, "Page not found · Nello", "This page does not exist on the Nello website.", "", "/",
                robots="noindex, follow", canonical=False, banner=False) + f"""
<body>
{brand("/")}
<main id="main" class="wrap">
<h1>Page not found</h1>
<p class="lead">This page does not exist. Choose your language:</p>
<ul class="cards">{chooser("/")}</ul>
<section class="card" aria-labelledby="s-help">
<h2 id="s-help">Help and legal</h2>
<ul>{en_links}</ul>
</section>
</main>
</body>
</html>
"""
write(f"{OUT}/404.html", notfound)


# ---------------------------------------------------------------- crawlers

def sitemap():
    """All pages of all languages with their hreflang alternates (xhtml:link)."""
    groups = [("", UPDATED["landing"])] + [(pg, UPDATED["legal"]) for pg in PAGES]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']

    def alts(pg):
        a = [f'    <xhtml:link rel="alternate" hreflang="{o["hreflang"]}" href="{url(o, pg)}"/>' for o in L]
        a.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url(L[0], pg) if pg else BASE}"/>')
        return a

    out += ["  <url>", f"    <loc>{BASE}</loc>", f"    <lastmod>{UPDATED['landing']}</lastmod>", *alts(""), "  </url>"]
    for pg, date in groups:
        for l in L:
            out += ["  <url>", f"    <loc>{url(l, pg)}</loc>", f"    <lastmod>{date}</lastmod>", *alts(pg), "  </url>"]
    out.append("</urlset>")
    return "\n".join(out) + "\n"


AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot",
           "meta-externalagent", "Amazonbot", "DuckAssistBot", "MistralAI-User"]
ROBOTS = ("# nello.games: every page is public. Search engines and AI assistants are welcome:\n"
          "# we want Nello to be found and described correctly (see /llms.txt).\n\n"
          "User-agent: *\nAllow: /\n\n"
          "# AI crawlers, explicitly allowed (search, answers and training).\n"
          + "".join(f"User-agent: {b}\n" for b in AI_BOTS) + "Allow: /\n\n"
          f"Sitemap: {BASE}sitemap.xml\n")

MANIFEST = json.dumps({
    "name": "Nello: Brain Games", "short_name": "Nello",
    "description": EN["desc"], "start_url": "/", "scope": "/", "display": "browser",
    "background_color": "#F4F1FF", "theme_color": "#7B5CFF", "lang": "en",
    "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"}],
}, ensure_ascii=False, indent=2) + "\n"

HUMANS = f"""/* TEAM */
Developer and publisher: {PUBLISHER}
Contact: {EMAIL}

/* SITE */
Language: English, French, German, Spanish, Italian, Portuguese (Brazil)
Standards: HTML5, CSS3
Components: none (static pages generated by tools/build.py)
Font: Manrope (SIL Open Font License)
Hosting: GitHub Pages
"""


# ---------------------------------------------------------------- llms.txt

def md(fragment, base):
    """HTML fragment of a legal page -> plain Markdown (links made absolute)."""
    s = fragment
    s = re.sub(r'<a href="([^"]+)">(.*?)</a>',
               lambda m: f"[{m.group(2)}]({m.group(1) if re.match(r'(https?:|mailto:)', m.group(1)) else base + m.group(1)})", s)
    s = re.sub(r"<details><summary>(.*?)</summary>", r"\n#### \1\n", s)
    s = re.sub(r"<li>", "\n- ", s)
    s = re.sub(r"<br>", "\n", s)
    s = re.sub(r"</?(strong|b)>", "**", s)
    s = re.sub(r"<[^>]+>", "\n", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def llms(full=False):
    p, en = EN, L[0]
    store = (f"On the App Store: {APP_STORE_URL}" if APP_STORE_URL
             else "Coming soon to the App Store (not live yet).")
    lines = [
        "# Nello",
        "",
        "> Nello is a brain-training game app for iPhone, iPad and iPhone Duo by independent developer "
        f"{PUBLISHER}. It has 58 smart games that train and measure 8 abilities (memory, attention, "
        "flexibility, speed, logic, spatial thinking, language and math) in about 10 minutes a day. "
        "Free to download and to play every day; one optional one-time purchase (Nello Unlimited). "
        "No subscription, no ads, no tracking, no account, works offline.",
        "",
        "Key facts:",
        "",
        "- 58 games in 8 abilities, each game built on a classic task of cognitive psychology and turned into a polished 3D game.",
        "- 30 adaptive levels per game: the difficulty follows the player on every turn, up and down; a practice round comes first and never counts.",
        "- Daily programme: Nello picks 4 games for the player's goals, about 10 minutes.",
        "- Benchmark every four weeks: the same eight short tasks (one per ability, about 9 minutes) with the same rules and new content. "
        "The first benchmark is worth 100; later ones are shown with their margin of error, and a change is called real only when it is bigger than chance would explain.",
        "- Nello, the mascot, is a little purple neuron that grows over 60 levels and 8 forms, with a wardrobe of outfits. "
        "Sparks are earned for playing, never for scoring; nothing is sold for money and nothing is left to chance.",
        "- Price: free download; the free version includes every game, the daily programme plus 10 more minutes of play a day, and 2 benchmarks. "
        "Nello Unlimited is an optional in-app purchase paid once (Family Sharing included) that removes these limits. No subscription, no ads.",
        "- Privacy: no account, no sign-in, no analytics, no third-party code, no network connection; progress stays on the device. App Store privacy label: Data Not Collected.",
        "- Devices: iPhone and iPad with iOS/iPadOS 18 or later, including the foldable iPhone Duo (rules on one side, game on the other); portrait or landscape, light or dark.",
        "- Languages: English, French, German, Spanish, Italian and Portuguese (Brazil), with content written for each.",
        f"- {store}",
        f"- Publisher: {PUBLISHER}. Contact: {EMAIL}.",
        "- What Nello claims, and does not: it trains and measures how you do in its own games and tasks, and says so plainly. "
        "It makes no medical or health claim and does not promise effects outside its games.",
        "",
        "## Website (one landing page per language)",
        "",
        *[f"- [{l['name']}]({url(l)}): {PROMO[l['dir']]['title']}" for l in L],
        "",
        "## Support and legal (English; every page exists in each language, replace /en/)",
        "",
        *[f"- [{en['pages'][pg]['title']}]({url(en, pg)}): {en['pages'][pg]['desc']}" for pg in ["support", "privacy", "terms", "legal"]],
        "",
        "## Optional",
        "",
        f"- [Full text]({BASE}llms-full.txt): the English landing page, FAQ, support, privacy, terms and legal notice as plain text",
        f"- [Sitemap]({BASE}sitemap.xml): every page in every language",
        "",
    ]
    if not full:
        return "\n".join(lines)
    out = lines  # the index first, then the texts
    out += ["", "## Landing page (English)", "", f"Source: {url(en)}", "",
            f"### {p['h1']}", "", p["lead"], "",
            "Nello in numbers: " + ", ".join(f"{n} {t}" for n, t in p["facts"]) + ".", "",
            f"### {p['domains_h']}", "", p["domains_lead"], ""]
    out += [f"- {v[0]}: {v[1]}…" for v in p["domains"].values()]
    out += ["", f"### {p['how_h']}", ""]
    out += [f"- {t}: {d}" for t, d in p["steps"]]
    out += ["", p["honest"], "", f"### {p['nello_h']}", "", p["nello_lead"], ""]
    out += [f"- {t}" for t in p["nello_points"]]
    out += ["", f"### {p['why_h']}", ""]
    out += [f"- {t}: {d}" for _, t, d in p["why"]]
    out += ["", f"### {p['faq_h']}", ""]
    for q, a in p["faq"]:
        out += [f"#### {q}", "", a, ""]
    out += [p["disclaimer"], ""]
    for pg in ["support", "privacy", "terms", "legal"]:
        t = en["pages"][pg]
        base = url(en, pg)
        out += ["", f"## {t['title']} (English)", "", f"Source: {base}", "", en["updated"], ""]
        if t.get("intro"):
            out += [text(t["intro"]), ""]
        for title, body in t["sections"]:
            out += [f"### {title.lstrip('!')}", "", md(body, base), ""]
    return "\n".join(out).rstrip() + "\n"


write(f"{OUT}/sitemap.xml", sitemap())
write(f"{OUT}/robots.txt", ROBOTS)
write(f"{OUT}/site.webmanifest", MANIFEST)
write(f"{OUT}/humans.txt", HUMANS)
write(f"{OUT}/llms.txt", llms())
write(f"{OUT}/llms-full.txt", llms(full=True))
print("ok")
