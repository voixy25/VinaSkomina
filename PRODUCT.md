# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
- Primary: couples, friends and small groups (2–15 people) planning a wine-tasting visit in the Lower Vipava Valley, often on a phone, often coordinating in a group chat before a weekend trip.
- Audiences by language: Slovenian locals and day-trippers; Italian guests from Gorizia / Friuli across the border; English-speaking tourists.
- Secondary: returning locals who want to order the house white by the litre or cured meats for pick-up.

## Product Purpose
Get visitors to send a booking enquiry for a cellar visit (or a pick-up order), with all facts needed to decide: what the visit includes, how long, how many people, price per person, where the cellar is.
Success = a completed enquiry form or a phone call, and correct answers to the practical questions (parking, cancellation, cash, pets, weather) before they arrive.

## Positioning
A small family cellar in Oševljek 14 (5292 Renče), not a wine estate. Two family vineyards (one sunny bora-swept slope below the village, one quiet wooded clearing towards the Karst edge, flysch mixed with limestone), three varieties (Malvazija, Rebula, Vitovska grganja) hand-picked and blended into one house white sold by the litre. Cured meats prepared in Dolenjska and aged in the cellar. Neapolitan pizza baked on site in a rotating electric oven during the longer visit.

## Operating Context
- Visits only by prior arrangement. Replies to enquiries within 24 h; free cancellation up to 24 h before.
- Visits in Slovenian, English or Italian.
- Groups of 8+ are asked to call.
- Booking enquiry via FormSubmit (AJAX) + Cloudflare Turnstile; mailto/phone fallback on failure.
- Map: two vineyards + cellar, click-to-load Google tiles, links to Google Maps and Apple Maps.

## Capabilities and Constraints
- Static HTML/CSS/vanilla JS on GitHub Pages (`main` = live, domain in CNAME). No build step except stdlib-only `_tools/build.py`, which generates EN/IT pages, head metadata and sitemap from the Slovenian `index.html`.
- Translations live in `data-sl` / `data-en` / `data-it` attributes on leaf elements.
- Fonts and Leaflet self-hosted (GDPR); no external requests at load.
- Confirmed prices (incl. VAT):
  - Cellar tasting, wine + cured meats: 15 €/person, ~1.5–2 h, 2–15 people.
  - Vineyard walk + tasting + Neapolitan pizza: 25 €/person, ~2.5–3 h, 4–15 people.
  - House white: 6 €/L; from 10 L 5.50 €/L.
- Undecided: opening hours (visits by arrangement only), Google Business Profile URL, social profiles.

## Brand Commitments
- Name: Vina Skomina. Address: Oševljek 14, 5292 Renče. Phone: +386 31 728 563. Email: info@skomina.si.
- Voice: plain, warm, first-person plural ("naša klet"), formal address (vikanje) in Slovenian. No sales language, no superlatives.
- Site credit: Domen Skomina.

## Evidence on Hand
- Photos: `hero-vinograd.webp`, `terroir-vinograd.webp`, `klet.webp` / `klet.jpg`, `vino-hrana-klet.webp`, `vino-kozarec.webp`, `suhomesnine-deska.webp`, `napolitanska-pica.webp`, `degustacije-pot.webp`, `og-vinograd.jpg`.
- Vineyard/cellar coordinates and parcel polygons in `script.js` (`mapLocations`).
- No reviews, ratings, guest quotes, awards or founding year yet. Do not invent any. Leave room to add real Google reviews later.

## Product Principles
1. Facts first: price, duration, group size and place are always visible next to the choice.
2. One booking path, reachable from every section; phone is never hidden.
3. Every language is a real page with its own URL, title and shareable link.
4. Small and true beats grand: describe the cellar as it is.

## Accessibility & Inclusion
WCAG 2.2 AA: 44 px targets, visible focus, reduced-motion respected, no information by colour alone, text readable on phones outdoors.
