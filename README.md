# nello-pages

Legal and support pages of the Nello iOS app, served by GitHub Pages at
https://fleox.github.io/nello-pages/ (repository `fleox/nello-pages`).
Static HTML and CSS only: no cookies, no analytics, no external requests.

## Structure

```
index.html              language chooser; a tiny script redirects to the
                        browser language (fallback: English)
404.html                page not found (links to every language)
<lang>/index.html       hub of one language
<lang>/privacy/         privacy policy
<lang>/terms/           terms of use
<lang>/support/         support / FAQ
<lang>/legal/           legal notice (mentions légales)
assets/style.css        Candy look, light and dark (prefers-color-scheme)
assets/fonts/           Manrope Bold and ExtraBold + SIL OFL licence
assets/*.png            app icon (header, favicon, apple-touch-icon)
tools/                  generator: build.py + one text module per language
.nojekyll               serve files as they are (no Jekyll)
```

Languages (`<lang>`): `en`, `fr`, `de`, `es`, `it`, `pt-br`. Every page has
a language switcher, `hreflang` alternates and a canonical URL.

URLs for App Store Connect (English shown; replace `en` with another code):

- Privacy policy: https://fleox.github.io/nello-pages/en/privacy/
- Support: https://fleox.github.io/nello-pages/en/support/
- Terms (EULA link, optional): https://fleox.github.io/nello-pages/en/terms/

## Editing

The HTML is generated. Edit the text in `tools/<lang>.py` (the page layout is
in `tools/build.py`), then run `python3 tools/build.py` from the repository
root and commit the generated files. Change the "Last updated" date in every
language module when a legal text changes.

Preview locally: `python3 -m http.server` in the repository root, then open
http://localhost:8000/.
