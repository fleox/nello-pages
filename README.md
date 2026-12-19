# nello-pages

Website of the Nello iOS app (landing pages and legal and support pages),
served by GitHub Pages at https://fleox.github.io/nello-pages/ (repository
`fleox/nello-pages`).
Static HTML and CSS only: no cookies, no analytics, no external requests.

## Structure

```
index.html              language chooser; a tiny script redirects to the
                        browser language (fallback: English)
404.html                page not found (links to every language)
<lang>/index.html       landing (promo) page of one language
<lang>/privacy/         privacy policy
<lang>/terms/           terms of use
<lang>/support/         support / FAQ
<lang>/legal/           legal notice (mentions légales)
assets/style.css        Candy look, light and dark (prefers-color-scheme)
assets/promo.css        landing pages only (loaded after style.css)
assets/fonts/           Manrope Bold and ExtraBold (WOFF2 + TTF) + SIL OFL licence
assets/*.png            app icon (header, favicon, apple-touch-icon)
assets/badges/<lang>.svg  Apple's official "Download on the App Store" badge (black, localized)
assets/img/<lang>/      app screens (WebP) and the Open Graph card (og.jpg)
assets/img/nello/       Nello composed from the app's mascot layers (WebP)
assets/img/domains/     the 8 domain emblems (WebP)
tools/                  generator: build.py, landing.py, images.py, text modules
.nojekyll               serve files as they are (no Jekyll)
```

Languages (`<lang>`): `en`, `fr`, `de`, `es`, `it`, `pt-br`. Every page has
a language switcher, `hreflang` alternates and a canonical URL.

URLs for App Store Connect (English shown; replace `en` with another code):

- Privacy policy: https://fleox.github.io/nello-pages/en/privacy/
- Support: https://fleox.github.io/nello-pages/en/support/
- Terms (EULA link, optional): https://fleox.github.io/nello-pages/en/terms/

## Editing

The HTML is generated. Text: `tools/promo_<lang>.py` for the landing pages,
`tools/<lang>.py` for the legal pages (`ptbr` for pt-br). Layout:
`tools/landing.py` (landing) and `tools/build.py` (head, legal pages, root,
404). Then run `python3 tools/build.py` from the repository root and commit
the generated files. Change the "Last updated" date in every language module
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

`APP_STORE_URL` at the top of `tools/build.py` drives both calls to action
(hero and final section) on every landing page:

- `None` (now, the app is not live): a plain "Coming soon to the App Store"
  pill, localized (`"soon"` in `tools/promo_<lang>.py`), with no link and no
  Apple artwork (Apple's badge may only point to a live or pre-order product
  page).
- `"https://apps.apple.com/app/id<Apple ID>"` (App Store Connect › App
  Information › Apple ID): Apple's official localized black badge
  (`assets/badges/<lang>.svg`) linking to the product page.

Change it, run `python3 tools/build.py`, commit the generated files.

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
- Budget: the whole site stays under about 6 MB (now about 4 MB).

Preview locally: `python3 -m http.server` in the repository root, then open
http://localhost:8000/.
