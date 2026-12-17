# Agent Instructions — Vina Skomina

## Mandatory Blog Post Workflow (Never One-Shot)

NEVER one-shot a new blog post or a substantial rewrite of an existing post under `_blog/`. Every blog post MUST be written or revised collaboratively with the author:

1. **Interview First:** Before drafting or rewriting, interview the author to gather real family/cellar experiences, concrete details, verified facts, and the intended angle. Never invent anecdotes, awards, reviews, vintages, opening hours, or generic textbook filler.
2. **Section-by-Section Loop:** Work through the post **one section at a time**. Propose or draft a single section, then wait for the author's review, factual corrections, and voice adjustments before moving to the next section.
3. **Four-Point Check on Every Section:**
   - **Accuracy:** Verify every fact, wine/vineyard detail, and price against `PRODUCT.md` and the author. Remember that this site is a **non-commercial concept design example** (not an active registered point of sale).
   - **Author's Voice:** Warm, grounded, understated, concrete Slovenian with consistent **vikanje** (`Obiščite`, `Poskusite`, `kupite`).
   - **Humanizer:** Zero AI tells (no *not-X-but-Y* contrasts, no em/en dashes as sentence connectors, no bold-labeled bullet lists, no forced triads, no one-line closers, no AI buzzwords or sales language).
   - **`site-kit` Standards:** Comply with `sl-lint.mjs`, `copy-lint.mjs`, `docs/sl-lint-pravila.md`, and `docs/psihologija-strani.md` (Slovenian quotes `„…“`, decimal comma before `€`, space before `%`, spaced dates, no calques, no `AI`/`umetna inteligenca` in client-facing copy).
4. **Build & Verify:** After editing `_blog/*.html`, run `python3 _tools/build.py` and `python3 _tools/build.py --check`, and verify JSON-LD and `site-kit` copy/SL lints pass cleanly.
