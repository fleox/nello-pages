#!/usr/bin/env python3
"""Builds the images of the promo pages (WebP) into assets/img/.

1. App screens, per language: assets/img/<lang>/<name>.webp (stable names,
   see SCREENS) from PNG captures of the app (1320 × 2868, iPhone 6.9").
2. Nello and the domain emblems, shared: assets/img/nello/*.webp and
   assets/img/domains/*.webp, composed from the app's own art (mascot layers
   follow the app's rig.json order).

Run from the repository root:
  python3 tools/images.py                 # everything
  python3 tools/images.py --screens-only  # only the app screens (+ OG cards)
  python3 tools/images.py --icons-only    # only the favicons and app icons
Options:
  --raw DIR   folder holding <capture-lang>/<NN-name>.png
              (default: ../ios-brain-games/build/store-media/raw/iphone)
  --app DIR   the app repository (default: ../ios-brain-games)
Needs ImageMagick (`magick`) and `cwebp`.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")

# site language dir -> capture folder name
LANGS = {"en": "en", "fr": "fr", "de": "de", "es": "es", "it": "it", "pt-br": "pt-BR"}

# stable web name -> capture file (without .png), output width in pixels
SCREENS = {
    "today": ("01-today", 720),
    "attention": ("03-attention", 600),
    "math": ("04-math", 600),
    "spatial": ("05-spatial", 600),
    "logic": ("10-devices", 600),      # Sudoku in play
    "result": ("06-adaptive", 600),
    "progress": ("07-benchmark", 600),
    "wardrobe": ("08-nello", 600),
}

# Nello compositions: name -> (form, colour, face, [item layer files with z])
FORMS = ["awake", "branched", "glowing", "myelin", "arbor", "radiant", "legend", "mythic"]
OUTFITS = {
    "hero": ("radiant", "lavender", "happy", []),
    "outfit-scholar": ("glowing", "sky", "happy",
                       [("nello-head-graduate", "head"), ("nello-eyes-glasses", "eyes"), ("nello-companion-book", "companion")]),
    "outfit-explorer": ("arbor", "mint", "wow",
                        [("nello-back-backpack-back", "back"), ("nello-back-backpack-front", "front"),
                         ("nello-eyes-sunglasses", "eyes"), ("nello-companion-balloon", "companion")]),
    "outfit-wizard": ("myelin", "midnight", "think",
                      [("nello-head-wizard", "head"), ("nello-companion-moon", "companion"), ("nello-neck-scarf", "neck")]),
    "outfit-royal": ("legend", "gold", "happy",
                     [("nello-head-crown-back", "behind"), ("nello-head-crown-front", "head"),
                      ("nello-back-cape-back", "back"), ("nello-back-cape-front", "front"), ("nello-companion-sceptre", "companion")]),
}
DOMAINS = ["memory", "attention", "flexibility", "speed", "logic", "spatial", "language", "math"]


def run(*cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def webp(src, dst, width, quality=80, alpha=False):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    args = ["cwebp", "-quiet", "-q", str(quality), "-m", "6", "-resize", str(width), "0"]
    if alpha:
        args += ["-alpha_q", "90", "-exact"]
    run(*args, src, "-o", dst)


def screens(raw):
    missing = []
    for lang, cap in LANGS.items():
        for name, (shot, width) in SCREENS.items():
            src = os.path.join(raw, cap, shot + ".png")
            if not os.path.exists(src):
                src = os.path.join(raw, "en", shot + ".png")  # fallback: English
                missing.append(f"{cap}/{shot}")
            webp(src, os.path.join(IMG, lang, name + ".webp"), width, quality=78)
    if missing:
        print("missing captures (English used):", ", ".join(missing))


def nello(app):
    mascot = os.path.join(app, "Nello", "Resources", "Content", "mascot")
    rig = json.load(open(os.path.join(mascot, "rig.json")))
    order = rig["order"]
    forms = {f["id"]: f for f in rig["forms"]}

    def compose(form, colour, face, items, dst, width, crop=None):
        f = forms[form]
        layers = [("nello-shadow", "shadow"), (f"nello-body-{form}-{colour}", "body"), (f"nello-face-{face}", "face")]
        if f.get("halo"):
            layers.append(("nello-halo", "halo"))
        layers += [(p["file"], p["z"]) for p in f.get("parts", [])]
        layers += items
        layers.sort(key=lambda l: order.index(l[1]))
        with tempfile.TemporaryDirectory() as tmp:
            png = os.path.join(tmp, "n.png")
            cmd = ["magick", "-size", "600x600", "xc:none"]
            for file, _ in layers:
                cmd += [os.path.join(mascot, file + ".webp"), "-composite"]
            if crop:  # fixed box: every form at the same scale
                cmd += ["-crop", crop, "+repage", png]
            else:
                cmd += ["-trim", "+repage", "-bordercolor", "none", "-border", "8", png]
            run(*cmd)
            webp(png, dst, width, quality=82, alpha=True)

    out = os.path.join(IMG, "nello")
    for form in FORMS:
        compose(form, "lavender", "happy", [], os.path.join(out, f"form-{form}.webp"), 220, crop="500x450+50+84")
    for name, (form, colour, face, items) in OUTFITS.items():
        if name == "hero":
            compose(form, colour, face, items, os.path.join(out, name + ".webp"), 520)
        else:
            compose(form, colour, face, items, os.path.join(out, name + ".webp"), 300, crop="540x450+40+84")

    icons = os.path.join(app, "Nello", "Resources", "Content", "icons")
    for d in DOMAINS:
        webp(os.path.join(icons, f"domain-{d}.webp"), os.path.join(IMG, "domains", d + ".webp"), 128, quality=82, alpha=True)


def icons(app):
    """Favicons and home-screen icons from the app icon (1024 px, opaque square):
    favicon.ico (16/32/48) at the site root, assets/favicon-16.png, favicon-32.png,
    apple-touch-icon.png (180), icon-192.png and icon-512.png (web manifest),
    logo-96.webp (header logo, shown at 40-48 px)."""
    src = os.path.join(app, "Nello", "Resources", "Assets.xcassets", "AppIcon.appiconset", "AppIcon.png")
    a = os.path.join(ROOT, "assets")
    for size, name in [(16, "favicon-16.png"), (32, "favicon-32.png"), (180, "apple-touch-icon.png"),
                       (192, "icon-192.png"), (512, "icon-512.png")]:
        run("magick", src, "-resize", f"{size}x{size}", "-strip", "-define", "png:compression-level=9",
            os.path.join(a, name))
    run("magick", src, "-define", "icon:auto-resize=48,32,16", os.path.join(ROOT, "favicon.ico"))
    webp(src, os.path.join(a, "logo-96.webp"), 96, quality=85)


def og_images(app):
    """Open Graph cards, 1200 × 630 JPEG, per language: headline + app screen + Nello."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import importlib
    font = os.path.join(ROOT, "assets", "fonts", "Manrope-ExtraBold.ttf")
    fontb = os.path.join(ROOT, "assets", "fonts", "Manrope-Bold.ttf")
    icon = os.path.join(app, "Nello", "Resources", "Assets.xcassets", "AppIcon.appiconset", "AppIcon.png")
    hero = os.path.join(IMG, "nello", "hero.webp")
    for lang in LANGS:
        P = importlib.import_module("promo_" + lang.replace("-", "")).P
        with tempfile.TemporaryDirectory() as tmp:
            scr = os.path.join(tmp, "s.png")
            # rounded screen, 380 px wide
            run("magick", os.path.join(IMG, lang, "today.webp"), "-resize", "380x",
                "(", "+clone", "-alpha", "extract", "-fill", "black", "-colorize", "100",
                "-fill", "white", "-draw", "roundrectangle 0,0 379,825 44,44", ")",
                "-alpha", "off", "-compose", "CopyOpacity", "-composite", scr)
            out = os.path.join(IMG, lang, "og.jpg")
            run("magick", "-size", "1200x630", "gradient:#7B5CFF-#4E33C9",
                "(", icon, "-resize", "84x84", "-alpha", "set", "(", "-size", "84x84", "xc:none", "-fill", "white",
                "-draw", "roundrectangle 0,0 83,83 19,19", ")", "-compose", "DstIn", "-composite", ")",
                "-compose", "over", "-geometry", "+72+64", "-composite",
                "-font", font, "-fill", "white", "-pointsize", "44", "-annotate", "+174+122", "Nello",
                "(", "-size", "640x260", "-background", "none", "-font", font, "-fill", "white",
                "-pointsize", "68", "-interline-spacing", "-8", f"caption:{P['h1']}", ")",
                "-geometry", "+72+262", "-composite",
                "(", "-size", "620x50", "-background", "none", "-font", fontb, "-fill", "#E4DCFF",
                "-pointsize", "30", f"caption:{P['eyebrow']}", ")", "-geometry", "+72+200", "-composite",
                "(", scr, "-background", "#1a0f4a", "-shadow", "60x18+0+16", ")", "-geometry", "+748+60", "-composite",
                scr, "-geometry", "+760+70", "-composite",
                "(", hero, "-resize", "230x", ")", "-geometry", "+640+380", "-composite",
                "-quality", "84", "-strip", out)


def main():
    p = argparse.ArgumentParser()
    app_default = os.path.normpath(os.path.join(ROOT, "..", "ios-brain-games"))
    p.add_argument("--app", default=app_default)
    p.add_argument("--raw", default=os.path.join(app_default, "build", "store-media", "raw", "iphone"))
    p.add_argument("--screens-only", action="store_true")
    p.add_argument("--icons-only", action="store_true")
    a = p.parse_args()
    for tool in ("magick", "cwebp"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found")
    if a.icons_only:
        icons(a.app)
        print("ok")
        return
    screens(a.raw)
    if not a.screens_only:
        nello(a.app)
        icons(a.app)
    og_images(a.app)
    print("ok")


if __name__ == "__main__":
    main()
