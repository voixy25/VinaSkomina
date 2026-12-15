"""Render the Slovenian blog from _blog/*.html sources.

Each source starts with `key: value` lines (title, description, date, image),
then a line with `---`, then the article body as HTML. Files without a
YYYY-MM-DD- prefix are drafts and are skipped.
"""
import json
import re
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Iterator

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "_blog"
LAYOUT = SOURCE_DIR / "layout.html"
NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z0-9-]+)\.html$")
REQUIRED = ("title", "description", "date", "image")
MONTHS = ("januar", "februar", "marec", "april", "maj", "junij", "julij",
          "avgust", "september", "oktober", "november", "december")
INDEX_DESCRIPTION = ("Zapisi družinske kleti Skomina iz Oševljeka: degustacije, "
                     "sorte in vinogradi v Vipavski dolini.")


@dataclass(frozen=True)
class Post:
    slug: str
    title: str
    description: str
    date: str
    image: str
    body: str

    @property
    def path(self) -> str:
        return f"/blog/{self.slug}/"


def parse(path: Path) -> Post:
    match = NAME.match(path.name)
    if not match:
        raise ValueError(f"Bad blog file name: {path.name}")
    head_text, separator, body = path.read_text(encoding="utf-8").partition("\n---\n")
    if not separator:
        raise ValueError(f"Missing --- separator in {path.name}")
    meta = dict(line.split(": ", 1) for line in head_text.strip().splitlines())
    missing = [key for key in REQUIRED if not meta.get(key)]
    if missing:
        raise ValueError(f"{path.name} lacks {', '.join(missing)}")
    if meta["date"] != match.group(1):
        raise ValueError(f"{path.name}: date field must match the file name")
    return Post(match.group(2), meta["title"], meta["description"],
                meta["date"], meta["image"], body.strip())


def posts() -> list[Post]:
    files = sorted(SOURCE_DIR.glob("*.html"), reverse=True)
    return [parse(path) for path in files if NAME.match(path.name)]


def human_date(iso: str) -> str:
    year, month, day = (int(part) for part in iso.split("-"))
    return f"{day}. {MONTHS[month - 1]} {year}"


def word_count(html: str) -> int:
    return len(re.sub(r"<[^>]+>", " ", html).split())


def head(site: str, title: str, description: str, path: str, image: str,
         kind: str, schema: dict[str, object]) -> str:
    url = site + path
    full_title = escape(f"{title} · Vina Skomina")
    lines = [
        f"<title>{full_title}</title>",
        f'<meta name="description" content="{escape(description)}" />',
        '<meta name="robots" content="index, follow, max-image-preview:large" />',
        f'<link rel="canonical" href="{url}" />',
        f'<meta property="og:type" content="{kind}" />',
        '<meta property="og:site_name" content="Vina Skomina" />',
        '<meta property="og:locale" content="sl_SI" />',
        f'<meta property="og:title" content="{full_title}" />',
        f'<meta property="og:description" content="{escape(description)}" />',
        f'<meta property="og:url" content="{url}" />',
        f'<meta property="og:image" content="{site}{image}" />',
        '<meta name="twitter:card" content="summary_large_image" />',
        '<script type="application/ld+json">',
        json.dumps(schema, ensure_ascii=False, indent=2).replace("</", "<\\/"),
        "</script>",
    ]
    return "\n  ".join(lines)


def crumbs(site: str, *items: tuple[str, str]) -> dict[str, object]:
    trail = (("Vina Skomina", "/"),) + items
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": index, "name": name, "item": site + path}
            for index, (name, path) in enumerate(trail, start=1)
        ],
    }


def article_schema(site: str, post: Post) -> dict[str, object]:
    url = site + post.path
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BlogPosting",
                "@id": url + "#article",
                "mainEntityOfPage": url,
                "headline": post.title,
                "description": post.description,
                "datePublished": post.date,
                "dateModified": post.date,
                "inLanguage": "sl",
                "wordCount": word_count(post.body),
                "image": site + post.image,
                "author": {"@id": site + "/#winery"},
                "publisher": {"@id": site + "/#winery"},
                "about": {"@id": site + "/#winery"},
            },
            crumbs(site, ("Blog", "/blog/"), (post.title, post.path)),
        ],
    }


def index_schema(site: str, items: list[Post]) -> dict[str, object]:
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Blog",
                "@id": site + "/blog/#blog",
                "name": "Blog Vina Skomina",
                "inLanguage": "sl",
                "publisher": {"@id": site + "/#winery"},
                "blogPost": [
                    {"@type": "BlogPosting", "headline": post.title,
                     "url": site + post.path, "datePublished": post.date}
                    for post in items
                ],
            },
            crumbs(site, ("Blog", "/blog/")),
        ],
    }


def article_html(post: Post) -> str:
    return "\n".join([
        '<nav class="crumbs" aria-label="Drobtine"><a href="/">Vina Skomina</a>'
        ' <span aria-hidden="true">/</span> <a href="/blog/">Blog</a></nav>',
        '<article class="post">',
        f'<time datetime="{post.date}">{human_date(post.date)}</time>',
        f"<h1>{escape(post.title)}</h1>",
        post.body,
        '<aside class="post-cta">',
        "<p>Obiski so po predhodnem dogovoru. Odgovorimo v 24 urah.</p>",
        '<a class="btn btn-primary" href="/#rezervacija">Rezerviraj degustacijo</a>',
        '<a class="post-phone" href="tel:+38631728563">+386 31 728 563</a>',
        "</aside>",
        "</article>",
    ])


def index_html(items: list[Post]) -> str:
    entries = "\n".join(
        f'<li><a href="{post.path}"><time datetime="{post.date}">{human_date(post.date)}</time>'
        f"<strong>{escape(post.title)}</strong><span>{escape(post.description)}</span></a></li>"
        for post in items
    )
    return "\n".join([
        '<nav class="crumbs" aria-label="Drobtine"><a href="/">Vina Skomina</a></nav>',
        '<header class="blog-head"><h1>Blog</h1>',
        "<p>Zapisi iz kleti v Oševljeku: obiski, sorte in vinogradi.</p></header>",
        f'<ol class="post-list">\n{entries}\n</ol>',
    ])


def render(head_html: str, main_html: str, is_index: bool = False) -> str:
    layout = LAYOUT.read_text(encoding="utf-8")
    if not is_index:
        layout = layout.replace(' aria-current="page"', "")
    return layout.replace("{{head}}", head_html).replace("{{main}}", main_html)


def pages(site: str) -> Iterator[tuple[Path, str]]:
    items = posts()
    if not items:
        return
    for post in items:
        meta = head(site, post.title, post.description, post.path, post.image,
                    "article", article_schema(site, post))
        yield ROOT / "blog" / post.slug / "index.html", render(meta, article_html(post))
    meta = head(site, "Blog", INDEX_DESCRIPTION, "/blog/", "/og-vinograd.jpg",
                "website", index_schema(site, items))
    yield ROOT / "blog" / "index.html", render(meta, index_html(items), is_index=True)


def sitemap_entries(site: str) -> list[tuple[str, str]]:
    items = posts()
    if not items:
        return []
    return [(site + "/blog/", items[0].date)] + [(site + p.path, p.date) for p in items]
