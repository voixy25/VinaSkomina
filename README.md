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

## Languages

Slovenian (default), English and Italian. The language switch updates the whole page, including image descriptions. Each language also has its own tasting page (`en/`, `it/`, `sl/`).

## Development

A static site in HTML, CSS and vanilla JavaScript, with no build step. It uses Leaflet 1.9.4 (from unpkg) with Google map tiles, DM Sans and Newsreader from Google Fonts, FormSubmit for the enquiry form and Cloudflare Turnstile against spam.

Run locally:

    python3 -m http.server 8000

Then open http://localhost:8000.

Structure:

- `index.html` - the page, with all three languages in `data-sl`, `data-en` and `data-it` attributes
- `styles.css`, `script.js` - styles; language switch, map, booking form and animations
- `sl/`, `en/`, `it/` - per-language tasting pages that forward to the main page
- `*.webp`, `klet.jpg`, `favicon.svg` - images
- `robots.txt`, `sitemap.xml`, `CNAME`

`styles.css` and `script.js` are cache-busted with manual `?v=` strings in `index.html`.

Deploy: GitHub Pages publishes the `main` branch to the domain in `CNAME`. A push to `main` goes live.

## Visiting

Oševljek 14, 5292 Renče, Slovenia
Phone: +386 31 728 563
Email: info@skomina.si

Visits are by prior arrangement. Please book before coming.

© 2026 Vina Skomina. All rights reserved.
