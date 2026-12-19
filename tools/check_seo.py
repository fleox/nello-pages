#!/usr/bin/env python3
"""Checks the generated site for SEO basics. Run after tools/build.py:
  python3 tools/check_seo.py      (prints problems, exit 1 if any)

Every indexable page: one <title> (<= 60 chars), meta description (<= 155),
robots meta, canonical (absolute, on BASE, file exists), hreflang set with
x-default, reciprocal alternates, lang attribute, OG/Twitter image that exists
locally (1200 x 630), exactly one <h1>, alt + width + height on every <img>,
every local href/src resolves, JSON-LD parses (FAQ answers appear on the page).
sitemap.xml: every <loc> and alternate exists as a file; every page is listed.
404.html: noindex. robots.txt names the sitemap; llms.txt links resolve.
"""
import html, json, os, re, struct, sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nello.games/"
problems = []


def local(u):
    """https://nello.games/x/ -> file path, or None if not on the site."""
    if not u.startswith(BASE):
        return None
    p = u[len(BASE):].split("#")[0].split("?")[0]
    f = os.path.join(ROOT, p)
    return os.path.join(f, "index.html") if (p == "" or p.endswith("/")) else f


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta, self.links, self.imgs, self.refs, self.ld = {}, [], [], [], []
        self.h1 = 0; self.title = ""; self.lang = None; self._t = None; self._ld = None
        self.text = []

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "html": self.lang = a.get("lang")
        if tag == "title": self._t = ""
        if tag == "h1": self.h1 += 1
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k: self.meta.setdefault(k, []).append(a.get("content", ""))
        if tag == "link": self.links.append(a)
        if tag == "img": self.imgs.append(a)
        if tag == "script" and a.get("type") == "application/ld+json": self._ld = ""
        for k in ("href", "src"):
            if k in a: self.refs.append(a[k])

    def handle_endtag(self, tag):
        if tag == "title" and self._t is not None: self.title = self._t; self._t = None
        if tag == "script" and self._ld is not None: self.ld.append(self._ld); self._ld = None

    def handle_data(self, d):
        if self._t is not None: self._t += d
        elif self._ld is not None: self._ld += d
        else: self.text.append(d)


def jpeg_size(path):
    with open(path, "rb") as f:
        b = f.read()
    i = 2
    while i < len(b):
        if b[i] != 0xFF: i += 1; continue
        m = b[i + 1]
        if m in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
        i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]


pages = {}
for d, _, files in os.walk(ROOT):
    if "/." in d or "/tools" in d or "/assets" in d:
        continue
    for f in files:
        if f.endswith(".html"):
            path = os.path.join(d, f)
            p = Page(); p.feed(open(path, encoding="utf-8").read())
            pages[os.path.relpath(path, ROOT)] = p

alts = {}
for rel, p in sorted(pages.items()):
    tag = rel
    self_url = BASE + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
    robots = (p.meta.get("robots") or [""])[0]
    if rel == "404.html":
        if "noindex" not in robots: problems.append(f"{tag}: 404 must be noindex")
    else:
        if "index" not in robots or "noindex" in robots: problems.append(f"{tag}: robots meta {robots!r}")
        can = [l["href"] for l in p.links if l.get("rel") == "canonical"]
        if can != [self_url]: problems.append(f"{tag}: canonical {can} != {self_url}")
        hl = {l["hreflang"]: l["href"] for l in p.links if l.get("rel") == "alternate" and l.get("hreflang")}
        if "x-default" not in hl or len(hl) != 7: problems.append(f"{tag}: hreflang set {sorted(hl)}")
        if self_url not in hl.values(): problems.append(f"{tag}: no self hreflang")
        alts[self_url] = hl
        for k in ("og:title", "og:description", "og:url", "og:image", "og:locale", "og:site_name", "og:type",
                  "twitter:card", "twitter:image", "description"):
            if not p.meta.get(k): problems.append(f"{tag}: missing {k}")
        for img in p.meta.get("og:image", []):
            f = local(img)
            if not f or not os.path.exists(f): problems.append(f"{tag}: og:image missing {img}")
            elif jpeg_size(f) != (1200, 630): problems.append(f"{tag}: og:image size {jpeg_size(f)}")
        if p.meta.get("og:url") != [self_url]: problems.append(f"{tag}: og:url {p.meta.get('og:url')}")
    if not p.lang: problems.append(f"{tag}: no lang")
    if not (0 < len(p.title) <= 60): problems.append(f"{tag}: title {len(p.title)} chars: {p.title}")
    d = (p.meta.get("description") or [""])[0]
    if not (40 <= len(d) <= 155): problems.append(f"{tag}: description {len(d)} chars")
    if p.h1 != 1: problems.append(f"{tag}: {p.h1} h1")
    for img in p.imgs:
        for k in ("alt", "width", "height"):
            if k not in img: problems.append(f"{tag}: img {img.get('src')} without {k}")
    base_url = self_url if rel != "404.html" else BASE
    for r in p.refs:
        if r.startswith(("mailto:", "#")) or (r.startswith("http") and not r.startswith(BASE)):
            continue
        f = local(urljoin(base_url, r))
        if f and not os.path.exists(f): problems.append(f"{tag}: broken link {r}")
    visible = re.sub(r"\s+", " ", "".join(p.text))
    for block in p.ld:
        try:
            data = json.loads(block)
        except ValueError as e:
            problems.append(f"{tag}: JSON-LD does not parse: {e}"); continue
        for node in data.get("@graph", [data]):
            if node.get("@type") == "FAQPage":
                for q in node["mainEntity"]:
                    for t in (q["name"], q["acceptedAnswer"]["text"]):
                        if t not in visible: problems.append(f"{tag}: FAQ text not visible: {t[:50]}")
    titles = {}
for rel, p in pages.items():
    if rel != "404.html":
        titles.setdefault(p.title, []).append(rel)
for t, rels in titles.items():
    if len(rels) > 1: problems.append(f"duplicate title {t!r}: {rels}")

# hreflang reciprocity
for u, hl in alts.items():
    for lang, target in hl.items():
        if lang == "x-default": continue
        back = alts.get(target)
        if back is None: problems.append(f"{u}: hreflang {lang} -> {target} is not a page")
        elif u not in back.values(): problems.append(f"{u}: {target} does not link back")

# sitemap
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", sm)
for u in set(locs) | set(re.findall(r'href="(.*?)"', sm)):
    f = local(u)
    if not f or not os.path.exists(f): problems.append(f"sitemap: {u} has no file")
for u in alts:
    if u not in locs: problems.append(f"sitemap: {u} not listed")
if len(locs) != len(set(locs)): problems.append("sitemap: duplicate <loc>")

robots = open(os.path.join(ROOT, "robots.txt")).read()
if f"Sitemap: {BASE}sitemap.xml" not in robots: problems.append("robots.txt: no sitemap line")
if re.search(r"^Disallow: /\s*$", robots, re.M): problems.append("robots.txt disallows everything")
for name in ("llms.txt", "llms-full.txt"):
    for u in re.findall(r"\]\((https://nello\.games/[^)]*)\)", open(os.path.join(ROOT, name), encoding="utf-8").read()):
        f = local(u)
        if not f or not os.path.exists(f): problems.append(f"{name}: {u} has no file")
for f in ("favicon.ico", "site.webmanifest", "assets/apple-touch-icon.png", "assets/icon-192.png", "assets/icon-512.png"):
    if not os.path.exists(os.path.join(ROOT, f)): problems.append(f"missing {f}")
json.load(open(os.path.join(ROOT, "site.webmanifest")))

# health claims in the texts written for machines
for name in ("llms.txt", "llms-full.txt"):
    low = open(os.path.join(ROOT, name), encoding="utf-8").read().lower()
    # positive claims only (the terms rightly say the app does not "prevent any disease")
    for pat in (r"improv\w* (your|the)? ?(brain|memory|mind|cognit|iq)", r"boost\w* (your )?(brain|memory|iq)",
                r"(?<!not )prevents? (cognitive|decline|dementia)", r"scientifically (proven|backed)",
                r"clinically", r"dementia", r"alzheimer"):
        m = re.search(pat, low)
        if m: problems.append(f"{name}: claim-like phrase '{m.group(0)}'")

print("\n".join(problems) if problems else f"OK: {len(pages)} pages, {len(locs)} sitemap URLs")
sys.exit(1 if problems else 0)
