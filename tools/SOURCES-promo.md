# Sources for the landing pages (checked 19 December 2026)

## Apple: badge, wording, device imagery

- App Store marketing guidelines: https://developer.apple.com/app-store/marketing/guidelines/
  - Only Apple's artwork. Localized badges exist ("App Store" is never
    translated); the black badge is preferred, the white one only when black
    is too heavy. One App Store badge per layout. Do not modify, tilt or animate it.
  - Minimum height 40 px on screen (here: 54 px); clear space of at least a
    quarter of the badge height around it.
  - Wording in copy: "available on the App Store", "Nello for iPhone"; never
    "Apple App Store" or "at the App Store".
  - Credit line where legal notices appear: "Apple, the Apple logo, iPhone,
    iPad and App Store are trademarks of Apple Inc., registered in the U.S. and
    other countries" (localized in the footer).
  - Device imagery: only Apple's official product bezels, unmodified; no 3D
    renderings or illustrations of Apple products. So the pages show the app
    screens in a neutral rounded frame, not a drawn iPhone.
- Badges downloaded from Apple Marketing Tools (black, localized): 
  https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/<locale>
  (en-us, fr-fr, de-de, es-es, it-it, pt-br), saved as `assets/badges/<lang>.svg`.
  The same tool gives the short link to the product page once the app is live:
  https://toolbox.marketingtools.apple.com/app-store/

## Landing-page practice

- Bitly, "7 essential design best practices for app install landing pages":
  https://bitly.com/blog/app-install-landing-page-best-practices/ ; one primary
  call to action above the fold, few distractions, mobile-first sizes.
- Unicorn Platform, "App landing pages for mobile products: a practical 2026
  conversion playbook": https://unicornplatform.com/blog/app-landing-pages-for-mobile-products-in-2026/ ;
  the same message on the ad, the page and the store listing.
- KlientBoost, "Mobile app landing page examples":
  https://klientboost.com/cro/mobile-app-landing-page ; short outcome-focused
  headline, real screens, repeated CTA.
- AppMySite, "Best tips to design mobile app landing pages":
  https://blog.appmysite.com/best-tips-to-design-mobile-app-landing-pages-that-inspire-conversions/
- Social proof for a new app (no reviews yet): MailerLite,
  https://www.mailerlite.com/blog/social-proof-examples-for-landing-pages ;
  Airbridge, https://www.airbridge.io/en/blog/social-proof-for-apps ;
  WiserNotify, https://wisernotify.com/blog/landing-page-social-proof/
  (never invent testimonials: the FTC rule on fake reviews makes them a legal
  risk). Used here instead: concrete numbers (58 games, 8 abilities, 30 levels,
  6 languages, 0 ads), real screens, and trust facts (no subscription, no
  tracking, no account, offline, honest measurement).
- FAQ: answer the real objections (price model, subscription, what the app
  promises, account/offline, devices) briefly, and point to support:
  500 Global teardown, https://500.co/theglobalvc/5-startup-landing-page-teardowns ;
  DesignRush, https://www.designrush.com/best-designs/apps/trends/app-landing-pages

## Speed and accessibility

- web.dev, do not lazy-load the LCP image; preload it with high priority:
  https://web.dev/articles/lcp-lazy-loading ; https://web.dev/articles/fetch-priority
- web.dev, explicit width/height on images to avoid layout shift:
  https://web.dev/articles/optimize-cls
- WCAG 2.2: https://www.w3.org/TR/WCAG22/ (contrast, focus visible, text
  alternatives, skip link, language of parts for the language links).
- Open Graph protocol: https://ogp.me/

## Claims

- No health or efficacy claim (see ios-brain-games `docs/SCIENCE.md`): the
  pages say "train", "measure", "follow your progress", never "improve your
  brain", "prevent", "IQ" or "proven". The FAQ says plainly that gains in the
  games are not claimed to carry over to everyday life (Simons et al., 2016,
  https://doi.org/10.1177/1529100616661983).
- No price on the pages (the price is shown by the App Store; it varies by
  country and during the launch month).
