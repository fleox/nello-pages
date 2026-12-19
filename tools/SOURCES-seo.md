# Sources for the SEO and AI-search setup (checked 19 December 2026)

## Google Search Central

- Localized versions (hreflang): https://developers.google.com/search/docs/specialty/international/localized-versions
  - Every version lists every version, itself included, plus `x-default`;
    links must be reciprocal and absolute. HTML `<link>` tags and sitemap
    `xhtml:link` may be used together (they must agree). Here: both, generated
    from the same list in `tools/build.py`; `x-default` is the language chooser
    at the root (`/`) for landing pages, the English page for legal pages.
- Canonical URLs: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
  - Self-referencing absolute canonical on every page; each language is its own
    canonical (never canonicalise translations to English).
- Sitemaps: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
  - `<lastmod>` only when it reflects a real change (Google ignores
    `priority` and `changefreq`, so they are omitted). Sitemap referenced from
    robots.txt.
- robots.txt: https://developers.google.com/search/docs/crawling-indexing/robots/intro
  and RFC 9309 (several `User-agent` lines may share one group).
- Robots meta tag: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
  - `index, follow, max-image-preview:large, max-snippet:-1` on content pages
    (large image previews in Discover/Search); `noindex, follow` on 404.html.
- Title links and snippets: https://developers.google.com/search/docs/appearance/title-link and
  https://developers.google.com/search/docs/appearance/snippet
  - Unique, descriptive titles per page; meta description summarising the
    page. Lengths kept at 60 / 155 characters (common truncation limits).
- Structured data, general guidelines: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
  - Markup must describe content visible on the page; JSON-LD recommended.
- Software app (SoftwareApplication / MobileApplication): https://developers.google.com/search/docs/appearance/structured-data/software-app
  - Required for the rich result: `name`, `offers.price` (0 when free) and one
    of `aggregateRating` or `review`. Nello has no ratings yet, so the page
    is not eligible for the rich result; the markup is still valid schema.org
    and describes the app to search engines and AI systems. No rating is
    invented. `applicationCategory`: `GameApplication`.
- FAQPage: https://developers.google.com/search/docs/appearance/structured-data/faqpage
  - The FAQ rich result is no longer shown in Google Search (deprecated May
    2026). The markup is kept because it is valid schema.org, other engines and
    AI assistants read it, and it mirrors the visible FAQ word for word
    (checked by `tools/check_seo.py`).
- Organization / Person and WebSite: https://developers.google.com/search/docs/appearance/structured-data/organization
  and https://developers.google.com/search/docs/appearance/site-names
  - `WebSite` with `name` "Nello" on the home page helps the site name; the
    publisher is a `Person` (Frederic Leaux, no company).
- Breadcrumbs: https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
- Image SEO: https://developers.google.com/search/docs/appearance/google-images
  (descriptive `alt`, decorative images `alt=""`).
- Core Web Vitals: https://web.dev/articles/vitals and https://developers.google.com/search/docs/appearance/core-web-vitals
  - LCP: hero screen preloaded with `fetchpriority="high"`, never lazy; other
    images `loading="lazy"`. CLS: `width`/`height` on every image, fonts with
    `font-display: swap` and the heading font preloaded. INP: no script on
    content pages.
- Rich Results Test / Schema Markup Validator: https://search.google.com/test/rich-results
  and https://validator.schema.org/ (to run once the site is live).

## Apple

- Smart App Banners: https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners
  - `<meta name="apple-itunes-app" content="app-id=<Apple ID>">` in `<head>`;
    Safari on iOS/iPadOS only. Emitted only when `APP_STORE_ID` is set in
    `tools/build.py` (not before launch: the banner would point to nothing).
- Web app icons: https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html
  (`apple-touch-icon`, 180 × 180).

## Social cards

- The Open Graph protocol: https://ogp.me/ (`og:title`, `og:type`, `og:image`,
  `og:url`, `og:locale` and `og:locale:alternate`, `og:site_name`, image
  width/height/alt). Cards: 1200 × 630 JPEG per language (`assets/img/<lang>/og.jpg`).
- X (Twitter) cards: https://developer.x.com/en/docs/x-for-websites/cards/overview/summary-card-with-large-image
  (`twitter:card` = `summary_large_image`, falls back to OG, image alt).

## Icons and manifest

- web.dev, "Add a web app manifest": https://web.dev/articles/add-manifest
  (192 and 512 px icons, `theme_color`, `background_color`).
- Evil Martians, "How to favicon in 2024" (still current): https://evilmartians.com/chronicles/how-to-favicon-in-2021-six-files-that-fit-most-needs
  (`favicon.ico` at the root, PNG icons, `apple-touch-icon`, manifest).
- MDN, `theme-color` with `media`: https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta/name/theme-color

## LLM / AI search ("GEO")

- llms.txt proposal (Jeremy Howard, Answer.AI): https://llmstxt.org/
  - Markdown at `/llms.txt`: H1 name (required), blockquote summary, free
    detail, then H2 sections of link lists; an "Optional" section for what can
    be skipped. `llms-full.txt` (the full text in one file) is a widespread
    companion convention, not part of the proposal. Both are written in English.
- AI crawler user agents (allowed in robots.txt, the owner wants Nello to be
  referenced by assistants):
  - OpenAI (GPTBot, OAI-SearchBot, ChatGPT-User): https://platform.openai.com/docs/bots
  - Anthropic (ClaudeBot, Claude-SearchBot, Claude-User): https://support.claude.com/en/articles/8896518
  - Perplexity (PerplexityBot, Perplexity-User): https://docs.perplexity.ai/guides/bots
  - Google-Extended: https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers
  - Applebot-Extended: https://support.apple.com/en-us/119829
  - Common Crawl (CCBot): https://commoncrawl.org/ccbot
- Practice: AI answers quote pages that state facts plainly and consistently
  (same numbers everywhere: 58 games, 8 abilities, 30 levels, 4 weeks, 6
  languages), with structured data and an FAQ; the claims stay inside what
  the app does (no health claim, see `SOURCES-promo.md`).
