# Vina Skomina

Family winery and cellar in Oševljek, in the Lower Vipava Valley (Primorska, Slovenia).

**Website:** https://vina.skomina.si

## About

Vina Skomina grows Malvazija, Rebula and Vitovska Grganja on two vineyards: one on the open, sunny slope below Oševljek, where the bora wind blows, and one tucked into the cooler, wooded ground higher up towards the Karst edge. The soil mixes flysch and limestone. Everything is harvested by hand.

The cellar makes a house white blend, sold by the litre, and cures its own meats: prosciutto, salami, pancetta and sweet sausages. Neapolitan pizza is baked fresh in a rotating electric oven for visitors.

## What the site offers

- **Wine and food:** the house white, the cured meats and the pizzas, each with a short description.
- **Tastings:** a cellar tasting of the white blend with a cold-cuts platter, or a longer visit that adds a walk through the vineyards and pizza baked on site.
- **Booking:** an enquiry form for tastings and orders, with date, group size and language. Groups of eight or more are asked to call. Replies within 24 hours; free cancellation up to 24 hours before the visit.
- **Terroir:** a map of the cellar and both vineyards, with links to Google Maps and Apple Maps.
- **FAQ:** parking, cancellation, cash, pets and weather.
- **Blog:** Slovenian notes from the cellar at `/blog/` (tastings, the three varieties, the two vineyards).

## Languages

The Slovenian homepage lives at `/`. The English and Italian pages have their own HTML, titles, social previews and canonical URLs. The old Slovenian link opens the tasting section on the homepage.

Edit the copy and translation attributes in `index.html`. Keep translated text in leaf elements. For a heading with emphasis, translate each part in its own element. Edit the search and sharing text and structured data (Winery, offers, FAQ) in `_tools/build.py`. The FAQ structured data is read from the visible `data-faq-q` / `data-faq-a` items, so edit the questions on the page only. After changing the homepage or metadata, regenerate and verify the tracked files with Python 3.9 or later.

    python3 _tools/build.py
    python3 _tools/build.py --check

The generator uses only the standard library. Commit the generated HTML and sitemap together with the source changes. GitHub Pages serves the files directly.

## Development

The site uses static HTML, CSS and vanilla JavaScript. Fonts (Playfair Display, Source Serif 4) and Leaflet 1.9.4 are self-hosted in `fonts/` and `vendor/leaflet/`, so a page load sends nothing to third parties. Google map tiles load only after the visitor clicks "Naloži zemljevid". Enquiries go through FormSubmit; Cloudflare Turnstile loads when the visitor first focuses a form field.

Run locally:

    python3 -m http.server 8000

Then open http://localhost:8000.

Structure:

- `index.html` - the page, with all three languages in `data-sl`, `data-en` and `data-it` attributes
- `styles.css`, `controls.css`, `script.js` - page styles; form, map and modal styles; language switch, map, booking form
- `_blog/*.html` - blog posts (header lines `title`, `description`, `date`, `image`, then `---` and the HTML body); `_blog/layout.html` and `blog.css` - blog page shell
- `blog/` - generated blog pages
- `en/`, `it/` - generated translations
- `sl/` - noindex redirect for old Slovenian links
- `assets/plates/` - duotone vineyard bands and paper texture (made from the site's own photos)
- `*.webp`, `klet.jpg`, `favicon.svg`, `apple-touch-icon.png` - images
- `llms.txt` - plain-text facts for AI search tools; keep it in step with prices and contact details
- `robots.txt`, `sitemap.xml`, `CNAME`

`styles.css`, `controls.css` and `script.js` are cache-busted with manual `?v=` strings in `index.html`.

Deploy: GitHub Pages publishes the `main` branch to the domain in `CNAME`. A push to `main` goes live.

## Visiting

Oševljek 14, 5292 Renče, Slovenia
Phone: +386 31 728 563
Email: info@skomina.si

Visits are by prior arrangement. Please book before coming.

© 2026 Vina Skomina. All rights reserved.
