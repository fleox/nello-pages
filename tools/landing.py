"""Landing (promo) page of one language: /<lang>/index.html.

Called by build.py. Text: promo_<module>.py (dict P). Images: assets/img/
(made by tools/images.py). The App Store link is APP_STORE_URL in build.py.
"""
import html, os, struct

E = html.escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def dims(rel):
    """Width and height of a WebP or PNG file under assets/ (rel: path from assets/img/)."""
    with open(os.path.join(ROOT, "assets", "img", rel), "rb") as f:
        b = f.read(40)
    if b[12:16] == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if b[12:16] == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if b[12:16] == b"VP8L":
        v = int.from_bytes(b[21:25], "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    raise ValueError(rel)


def wh(rel):
    w, h = dims(rel)
    return f'width="{w}" height="{h}"'

DOMAINS = ["memory", "attention", "flexibility", "speed", "logic", "spatial", "language", "math"]
GALLERY = ["attention", "math", "spatial", "logic"]
FORMS = [("awake", 1), ("branched", 5), ("glowing", 10), ("myelin", 18),
         ("arbor", 27), ("radiant", 38), ("legend", 50), ("mythic", 60)]
OUTFITS = ["outfit-scholar", "outfit-explorer", "outfit-wizard", "outfit-royal"]

# Simple line icons (24 × 24, stroke = currentColor).
ICONS = {
    "once": '<path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/>',
    "nosub": '<path d="M20 11a8 8 0 0 0-14.5-4.6M4 5v4h4M4 13a8 8 0 0 0 14.5 4.6M20 19v-4h-4"/><path d="M4 4l16 16"/>',
    "noads": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 4l16 16"/>',
    "private": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><path d="M12 14.5v2.5"/>',
    "offline": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.2" r=".8"/><path d="M3 3l18 18"/>',
    "devices": '<rect x="2.5" y="4" width="11" height="16" rx="2"/><rect x="15.5" y="7" width="6" height="13" rx="1.5"/><path d="M8 17h0"/>',
    "langs": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "honest": '<path d="M12 3l7 3v5.5c0 4.4-3 8-7 9.5-4-1.5-7-5.1-7-9.5V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}


def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def badge(l, p, url, up):
    """Apple's official localized badge (black, preferred), shown 54 px high (minimum 40).
    url None: the app is not live yet, so a plain "coming soon" pill (no Apple artwork, no link)."""
    import re
    if not url:
        return f'<p class="soon"><span class="soon-dot" aria-hidden="true"></span>{E(p["soon"])}</p>'
    svg = open(os.path.join(ROOT, "assets", "badges", f'{l["dir"]}.svg'), encoding="utf-8").read(400)
    w, h = (float(x) for x in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
    return (f'<a class="badge" href="{url}">'
            f'<img src="{up}assets/badges/{l["dir"]}.svg" alt="{E(p["badge_alt"])}" width="{round(54 * w / h)}" height="54"></a>')


def screen(lang, name, alt, eager=False, cls="screen"):
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="../assets/img/{lang}/{name}.webp" alt="{E(alt)}" {wh(f"{lang}/{name}.webp")} {load}>'


def page(l, p, langs, head_html, url):
    """head_html: the <head> markup (built by build.py). Returns the full page."""
    up = "../"
    img = f"{up}assets/img"
    lang_dir = l["dir"]

    # Header language menu (no script: <details>).
    items = []
    for o in langs:
        if o is l:
            items.append(f'<li><span aria-current="true" lang="{o["hreflang"]}">{o["name"]}</span></li>')
        else:
            items.append(f'<li><a href="{up}{o["dir"]}/" hreflang="{o["hreflang"]}" lang="{o["hreflang"]}">{o["name"]}</a></li>')
    langmenu = (f'<details class="langmenu"><summary aria-label="{E(p["lang_label"])}: {E(l["name"])}">'
                f'{icon("langs", "ic-sm")}<span>{l["short"]}</span></summary><ul>{"".join(items)}</ul></details>')

    facts = "".join(f'<li><strong>{E(n)}</strong><span>{E(t)}</span></li>' for n, t in p["facts"])

    domains = "".join(
        f'<li class="domain d-{d}"><img src="{img}/domains/{d}.webp" alt="" {wh(f"domains/{d}.webp")} loading="lazy" decoding="async">'
        f'<div><h3>{E(p["domains"][d][0])}</h3><p>{E(p["domains"][d][1])}…</p></div></li>'
        for d in DOMAINS)

    gallery = "".join(
        f'<li><figure>{screen(lang_dir, g, p["gallery"][g][0] + ": " + p["gallery"][g][1])}'
        f'<figcaption><strong>{E(p["gallery"][g][0])}</strong><span>{E(p["gallery"][g][1])}</span></figcaption></figure></li>'
        for g in GALLERY)

    steps = "".join(
        f'<li><span class="step-n" aria-hidden="true">{i}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>'
        for i, (t, d) in enumerate(p["steps"], 1))

    forms = "".join(
        f'<li><img src="{img}/nello/form-{f}.webp" alt="" {wh(f"nello/form-{f}.webp")} loading="lazy" decoding="async">'
        f'<span>{E(p["level"])} {n}</span></li>'
        for f, n in FORMS)
    outfits = "".join(
        f'<img class="outfit o{i}" src="{img}/nello/{o}.webp" alt="" {wh(f"nello/{o}.webp")} loading="lazy" decoding="async">'
        for i, o in enumerate(OUTFITS, 1))
    points = "".join(f'<li>{icon("check", "ic-sm")}<span>{E(t)}</span></li>' for t in p["nello_points"])

    why = "".join(
        f'<li><span class="why-ic">{icon(k)}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>'
        for k, t, d in p["why"])

    faq = "".join(
        f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>'
        for q, a in p["faq"])

    legal = "".join(f'<li><a href="{k}/">{E(l["nav"][k])}</a></li>' for k in ["privacy", "terms", "support", "legal"])
    footlangs = "".join(
        (f'<li><span aria-current="true">{o["name"]}</span></li>' if o is l else
         f'<li><a href="{up}{o["dir"]}/" hreflang="{o["hreflang"]}" lang="{o["hreflang"]}">{o["name"]}</a></li>')
        for o in langs)

    body = f"""<body class="promo">
<a class="skip" href="#main">{l['skip']}</a>
<header class="top">
  <div class="shell top-in">
    <a class="brand" href="./" aria-current="page"><img src="{up}assets/logo-96.webp" alt="" width="40" height="40"><span class="brand-name">Nello</span></a>
    {langmenu}
  </div>
</header>

<main id="main">
<section class="hero" aria-labelledby="h-hero">
  <div class="shell hero-in">
    <div class="hero-copy">
      <p class="eyebrow">{E(p['eyebrow'])}</p>
      <h1 id="h-hero">{E(p['h1'])}</h1>
      <p class="lead">{E(p['lead'])}</p>
      <div class="cta">{badge(l, p, url, up)}<p class="cta-note">{E(p['cta_note'])}</p></div>
    </div>
    <div class="hero-art">
      <div class="glow" aria-hidden="true"></div>
      <div class="device">{screen(lang_dir, "today", p["hero_alt"], eager=True)}</div>
      <img class="hero-nello" src="{img}/nello/hero.webp" alt="{E(p['mascot_alt'])}" {wh("nello/hero.webp")} decoding="async">
    </div>
  </div>
  <div class="shell"><ul class="facts" aria-label="{E(p['facts_label'])}">{facts}</ul></div>
</section>

<section class="band" aria-labelledby="h-domains">
  <div class="shell">
    <header class="sec-head">
      <p class="kicker">{E(p['domains_kicker'])}</p>
      <h2 id="h-domains">{E(p['domains_h'])}</h2>
      <p class="sec-lead">{E(p['domains_lead'])}</p>
    </header>
    <ul class="domains">{domains}</ul>
    <ul class="gallery" aria-label="{E(p['gallery_label'])}">{gallery}</ul>
  </div>
</section>

<section class="band band-alt" aria-labelledby="h-how">
  <div class="shell split">
    <div>
      <header class="sec-head left">
        <p class="kicker">{E(p['how_kicker'])}</p>
        <h2 id="h-how">{E(p['how_h'])}</h2>
      </header>
      <ol class="steps">{steps}</ol>
      <p class="honest">{icon("honest", "ic-sm")}<span>{E(p['honest'])}</span></p>
    </div>
    <div class="pair">
      <figure class="pair-a">{screen(lang_dir, "result", p["result_alt"])}<figcaption>{E(p['result_cap'])}</figcaption></figure>
      <figure class="pair-b">{screen(lang_dir, "progress", p["progress_alt"])}<figcaption>{E(p['progress_cap'])}</figcaption></figure>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="h-nello">
  <div class="shell split split-rev">
    <div>
      <header class="sec-head left">
        <p class="kicker">{E(p['nello_kicker'])}</p>
        <h2 id="h-nello">{E(p['nello_h'])}</h2>
        <p class="sec-lead">{E(p['nello_lead'])}</p>
      </header>
      <ul class="points">{points}</ul>
    </div>
    <div class="nello-art">
      <div class="glow" aria-hidden="true"></div>
      <div class="device device-sm">{screen(lang_dir, "wardrobe", p["wardrobe_alt"])}</div>
      <div class="outfits" role="img" aria-label="{E(p['outfits_alt'])}">{outfits}</div>
    </div>
  </div>
  <div class="shell">
    <ol class="forms" aria-label="{E(p['forms_label'])}">{forms}</ol>
  </div>
</section>

<section class="band band-alt" aria-labelledby="h-why">
  <div class="shell">
    <header class="sec-head">
      <p class="kicker">{E(p['why_kicker'])}</p>
      <h2 id="h-why">{E(p['why_h'])}</h2>
    </header>
    <ul class="why">{why}</ul>
  </div>
</section>

<section class="band" aria-labelledby="h-faq">
  <div class="shell narrow">
    <header class="sec-head">
      <p class="kicker">{E(p['faq_kicker'])}</p>
      <h2 id="h-faq">{E(p['faq_h'])}</h2>
    </header>
    <div class="faq">{faq}</div>
    <p class="faq-more">{p['faq_more']}</p>
  </div>
</section>

<section class="final" aria-labelledby="h-final">
  <div class="shell">
    <div class="final-card">
      <img class="final-nello" src="{img}/nello/form-legend.webp" alt="" {wh("nello/form-legend.webp")} loading="lazy" decoding="async">
      <div>
        <h2 id="h-final">{E(p['final_h'])}</h2>
        <p>{E(p['final_lead'])}</p>
        <div class="cta">{badge(l, p, url, up)}</div>
      </div>
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="shell foot-in">
    <div class="foot-brand">
      <a class="brand" href="./"><img src="{up}assets/logo-96.webp" alt="" width="40" height="40" loading="lazy"><span class="brand-name">Nello</span></a>
      <p>{E(p['disclaimer'])}</p>
    </div>
    <nav aria-label="{E(p['legal_label'])}"><h2>{E(p['legal_label'])}</h2><ul>{legal}</ul></nav>
    <nav aria-label="{E(p['lang_label'])}"><h2>{E(p['lang_label'])}</h2><ul>{footlangs}</ul></nav>
  </div>
  <div class="shell foot-small">
    <p>© 2026 Frederic Leaux · {l['footer']}</p>
    <p>{E(p['tm'])}</p>
  </div>
</footer>
</body>
</html>
"""
    return head_html + "\n" + body
