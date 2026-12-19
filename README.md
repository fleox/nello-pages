# nello-pages

Website of the Nello iOS app (landing pages and legal and support pages),
served by GitHub Pages on the custom domain https://nello.games/ (repository
`fleox/nello-pages`, `CNAME` = `nello.games`).
Static HTML and CSS only: no cookies, no analytics, no external requests.

## Structure

```
index.html              language chooser (hreflang x-default); a tiny script
                        redirects to the browser language (fallback: English)
404.html                page not found, noindex (links to every language and help)
robots.txt              allows every crawler, AI crawlers named explicitly; sitemap link
sitemap.xml             every page of every language with hreflang alternates
llms.txt, llms-full.txt what Nello is, for AI assistants (llmstxt.org), English
site.webmanifest        name, colours, 192/512 icons
favicon.ico             16/32/48 (from the app icon)
humans.txt              who made the site
CNAME                   nello.games (GitHub Pages custom domain)
<lang>/index.html       landing (promo) page of one language
<lang>/privacy/         privacy policy
<lang>/terms/           terms of use
<lang>/support/         support / FAQ
<lang>/legal/           legal notice (mentions légales)
assets/style.css        Candy look, light and dark (prefers-color-scheme)
assets/promo.css        landing pages only (loaded after style.css)
assets/fonts/           Manrope Bold and ExtraBold (WOFF2 + TTF) + SIL OFL licence
assets/*.png, logo-96.webp  app icon: favicon-16/32, apple-touch-icon (180),
                        icon-192/512 (manifest, JSON-LD), logo-96.webp (header)
assets/badges/<lang>.svg  Apple's official "Download on the App Store" badge (black, localized)
assets/img/<lang>/      app screens (WebP) and the Open Graph card (og.jpg)
assets/img/nello/       Nello composed from the app's mascot layers (WebP)
assets/img/domains/     the 8 domain emblems (WebP)
tools/                  generator: build.py, landing.py, images.py, text modules,
                        check_seo.py (checks), SOURCES-*.md (references)
.nojekyll               serve files as they are (no Jekyll)
```

Languages (`<lang>`): `en`, `fr`, `de`, `es`, `it`, `pt-br`. Every page has
a language switcher, `hreflang` alternates and a canonical URL.

URLs for App Store Connect (English shown; replace `en` with another code):

- Privacy policy: https://nello.games/en/privacy/
- Support: https://nello.games/en/support/
- Marketing: https://nello.games/en/
- Terms (EULA link, optional): https://nello.games/en/terms/

## Editing

The HTML is generated. Text: `tools/promo_<lang>.py` for the landing pages,
`tools/<lang>.py` for the legal pages (`ptbr` for pt-br). Layout:
`tools/landing.py` (landing) and `tools/build.py` (head, legal pages, root,
404). Then run `python3 tools/build.py` from the repository root, then
`python3 tools/check_seo.py`, and commit the generated files. Never edit the
generated HTML, robots.txt, sitemap.xml, llms*.txt or site.webmanifest by hand. Change the "Last updated" date in every language module
when a legal text changes. The landing texts follow the App Store texts
(`Nello - App Store/metadata-*.md`); keep them telling the same story, and no
health claim and no price (see `tools/SOURCES-promo.md`).

## Landing pages

Sections: hero (headline, App Store badge, Today screen, Nello), numbers,
8 abilities + 4 game screens, how it works (daily programme, adaptive levels,
benchmark), Nello grows with you (wardrobe screen, outfits, 8 forms), why
Nello is different, FAQ, final call to action, footer (legal links, languages,
Apple trademark line).

### App Store link ("coming soon" until launch)

`APP_STORE_ID` at the top of `tools/build.py` (the app's Apple ID, digits
only: App Store Connect › App Information › Apple ID) gives `APP_STORE_URL`
(`https://apps.apple.com/app/id<ID>`), which drives both calls to action
(hero and final section) on every landing page, the Smart App Banner, the
JSON-LD `installUrl`/`sameAs` and the App Store line of llms.txt:

- `None` (now, the app is not live): a plain "Coming soon to the App Store"
  pill, localized (`"soon"` in `tools/promo_<lang>.py`), with no link and no
  Apple artwork (Apple's badge may only point to a live or pre-order product
  page).
- `"<Apple ID>"`, e.g. `"6712345678"`: Apple's official localized black badge
  (`assets/badges/<lang>.svg`) linking to the product page, and
  `<meta name="apple-itunes-app" content="app-id=<ID>">` on every page
  except 404 (Safari's Smart App Banner).

Change it, run `python3 tools/build.py` and `python3 tools/check_seo.py`,
commit the generated files.

### Refreshing the images

`python3 tools/images.py` (needs ImageMagick `magick` and `cwebp`) rebuilds
`assets/img/`, then run `python3 tools/build.py` (it reads the image sizes).

- App screens: from `../ios-brain-games/build/store-media/raw/iphone/<lang>/`
  (PNG, 1320 × 2868; `--raw DIR` for another folder; pt-br reads `pt-BR`; a
  missing capture falls back to English and is reported). Stable web names
  and their source capture are in `SCREENS` in `tools/images.py`:

  | assets/img/<lang>/ | capture | shown in |
  |---|---|---|
  | today.webp | 01-today | hero (LCP image, preloaded) |
  | attention.webp | 03-attention | games strip |
  | math.webp | 04-math | games strip |
  | spatial.webp | 05-spatial | games strip |
  | logic.webp | 10-devices (Sudoku) | games strip |
  | result.webp | 06-adaptive | how it works |
  | progress.webp | 07-benchmark (dark) | how it works |
  | wardrobe.webp | 08-nello | Nello grows with you |
  | og.jpg | today + headline | Open Graph card (1200 × 630) |

  To use other captures, keep the web names and change the mapping. Use raw
  app screens, not the App Store marketing images (those already carry
  captions and a background).
- Nello and the emblems come from the app (`Nello/Resources/Content/mascot/`,
  `.../icons/domain-*.webp`); outfits are listed in `OUTFITS`.
- Icons: `python3 tools/images.py --icons-only` rebuilds favicon.ico and the
  PNG/WebP icons from the app icon (`AppIcon.png`, 1024 px).
- Budget: the whole site stays under about 6 MB (now about 4.5 MB; a landing
  page with all its images is about 630 KB, the rest lazy-loaded).

Preview locally: `python3 -m http.server` in the repository root, then open
http://localhost:8000/.

## SEO and AI search

Everything is generated by `tools/build.py`; references in
`tools/SOURCES-seo.md`. Domain: `BASE = "https://nello.games/"`.

- Every page: unique `<title>` (60 characters max) and meta description (155
  max) per language, `lang`, robots meta (`index, follow,
  max-image-preview:large`), self canonical, hreflang alternates for the six
  languages plus `x-default` (root chooser for landing pages, English for the
  legal pages), Open Graph (`og:image` = `assets/img/<lang>/og.jpg`, 1200 × 630,
  locale + alternates) and Twitter `summary_large_image`, light/dark
  `theme-color`, `color-scheme`, favicons and manifest, the heading font
  preloaded. Landing titles and descriptions: `"title"` and `"desc"` in
  `tools/promo_<lang>.py`; legal pages: `"title"` and `"desc"` of each page in
  `tools/<lang>.py` (title shown as "<page> · <og_title>").
- JSON-LD (`@graph`): `WebSite` + `Person` (publisher) everywhere; landing
  pages add `WebPage`, `MobileApplication` (GameApplication, iOS/iPadOS 18,
  free offer, languages, screenshots, features; no rating, since none exists)
  and `FAQPage` built from the visible FAQ; legal pages add `WebPage` +
  `BreadcrumbList`, and the support pages a `FAQPage` from their questions.
- `sitemap.xml`: all 31 URLs with `xhtml:link` alternates. `<lastmod>` comes
  from `UPDATED` in `tools/build.py`: change `"landing"` when a landing page
  changes and `"legal"` when a legal text changes (with the "Last updated"
  lines of `tools/<lang>.py`).
- `robots.txt`: everything allowed, AI crawlers (GPTBot, ClaudeBot,
  PerplexityBot, Google-Extended, Applebot-Extended, …) listed explicitly:
  the owner wants Nello cited by assistants. Edit `AI_BOTS` in `build.py`.
- `llms.txt` (summary, key facts, links) and `llms-full.txt` (the English
  landing, FAQ, support, privacy, terms and legal notice as text), written
  from the English modules: keep the facts in `llms()` true when the app
  changes. No health claims there either.
- Checks: `python3 tools/check_seo.py` (titles/descriptions, canonical,
  hreflang reciprocity, OG image present and 1200 × 630, one h1, alt/width/
  height on every image, local links, JSON-LD parses and FAQ text visible,
  sitemap URLs exist, robots and llms links). After launch, also run Google's
  Rich Results Test and Search Console (submit `sitemap.xml`).
