"""Render the Slovenian blog from _blog/*.html sources.

Each source starts with `key: value` lines (title, description, date, image,
and optional seo_title, image_alt, updated), then a line with `---`, then the
article body as HTML. Files without a YYYY-MM-DD- prefix are drafts and are skipped.
"""
import json
import re
import struct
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
INDEX_TITLE = "Zapisi iz kleti"
INDEX_IMAGE_ALT = "Vina Skomina · Pogled čez vinograde v Vipavski dolini"
INDEX_DESCRIPTION = ("Zapisi družinske kleti Skomina iz Oševljeka: degustacije, "
                     "sorte in vinogradi v Vipavski dolini.")


@dataclass(frozen=True)
class Post:
    slug: str
    title: str
    seo_title: str
    description: str
    date: str
    updated: str
    image: str
    image_alt: str
    body: str

    @property
    def path(self) -> str:
        return f"/blog/{self.slug}/"


def image_size(image_path: str) -> tuple[int, int]:
    """Read width and height from a local PNG, WebP, or JPEG asset."""
    path = ROOT / image_path.lstrip("/")
    data = path.read_bytes()
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8 ":
            width, height = struct.unpack("<HH", data[26:30])
            return width & 0x3FFF, height & 0x3FFF
        if chunk == b"VP8L":
            b0, b1, b2, b3 = data[21:25]
            return 1 + (((b1 & 0x3F) << 8) | b0), 1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
        if chunk == b"VP8X":
            return 1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little")
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 1:
            if data[i] != 0xFF:
                i += 1
                continue
            while i < len(data) - 1 and data[i + 1] == 0xFF:
                i += 1
            if i >= len(data) - 1:
                break
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", data[i + 5:i + 9])
                return width, height
            if marker in (0xD9, 0xDA):
                break
            if marker == 0x01 or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            length = struct.unpack(">H", data[i + 2:i + 4])[0]
            i += 2 + length
    raise ValueError(f"Unsupported image dimensions for {image_path}")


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
    seo_title = meta.get("seo_title") or meta["title"]
    image_alt = meta.get("image_alt") or meta["title"]
    updated = meta.get("updated") or meta["date"]
    return Post(match.group(2), meta["title"], seo_title, meta["description"],
                meta["date"], updated, meta["image"], image_alt, body.strip())


def posts() -> list[Post]:
    files = sorted(SOURCE_DIR.glob("*.html"), reverse=True)
    return [parse(path) for path in files if NAME.match(path.name)]


def human_date(iso: str) -> str:
    year, month, day = (int(part) for part in iso.split("-"))
    return f"{day}. {MONTHS[month - 1]} {year}"


def word_count(html: str) -> int:
    return len(re.sub(r"<[^>]+>", " ", html).split())


def head(site: str, title: str, description: str, path: str, image: str,
         image_alt: str, kind: str, schema: dict[str, object]) -> str:
    url = site + path
    full_title = escape(title if "Skomina" in title else f"{title} · Vina Skomina")
    width, height = image_size(image)
    escaped_desc = escape(description)
    escaped_alt = escape(image_alt)
    lines = [
        f"<title>{full_title}</title>",
        '<meta http-equiv="content-language" content="sl" />',
        f'<meta name="description" content="{escaped_desc}" />',
        '<meta name="robots" content="index, follow, max-image-preview:large" />',
        f'<link rel="canonical" href="{url}" />',
        f'<meta property="og:type" content="{kind}" />',
        '<meta property="og:site_name" content="Vina Skomina" />',
        '<meta property="og:locale" content="sl_SI" />',
        f'<meta property="og:title" content="{full_title}" />',
        f'<meta property="og:description" content="{escaped_desc}" />',
        f'<meta property="og:url" content="{url}" />',
        f'<meta property="og:image" content="{site}{image}" />',
        f'<meta property="og:image:alt" content="{escaped_alt}" />',
        f'<meta property="og:image:width" content="{width}" />',
        f'<meta property="og:image:height" content="{height}" />',
        '<meta name="twitter:card" content="summary_large_image" />',
        f'<meta name="twitter:title" content="{full_title}" />',
        f'<meta name="twitter:description" content="{escaped_desc}" />',
        f'<meta name="twitter:image" content="{site}{image}" />',
        f'<meta name="twitter:image:alt" content="{escaped_alt}" />',
        '<script type="application/ld+json">',
        json.dumps(schema, ensure_ascii=False, indent=2).replace("</", "<\\/").replace("\n", "\n  "),
        "</script>",
    ]
    return "\n  ".join(lines)


def winery_node(site: str) -> dict[str, object]:
    return {
        "@type": "Winery",
        "@id": site + "/#winery",
        "name": "Vina Skomina",
        "url": site + "/",
        "logo": {
            "@type": "ImageObject",
            "url": site + "/apple-touch-icon.png",
            "width": 180,
            "height": 180,
        },
    }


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
    width, height = image_size(post.image)
    return {
        "@context": "https://schema.org",
        "@graph": [
            winery_node(site),
            {
                "@type": "BlogPosting",
                "@id": url + "#article",
                "mainEntityOfPage": url,
                "headline": post.title,
                "description": post.description,
                "datePublished": post.date,
                "dateModified": post.updated,
                "inLanguage": "sl",
                "wordCount": word_count(post.body),
                "image": {
                    "@type": "ImageObject",
                    "url": site + post.image,
                    "width": width,
                    "height": height,
                },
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
            winery_node(site),
            {
                "@type": "Blog",
                "@id": site + "/blog/#blog",
                "name": "Blog Vina Skomina",
                "description": INDEX_DESCRIPTION,
                "inLanguage": "sl",
                "publisher": {"@id": site + "/#winery"},
                "blogPost": [
                    {
                        "@type": "BlogPosting",
                        "headline": post.title,
                        "url": site + post.path,
                        "datePublished": post.date,
                        "dateModified": post.updated,
                    }
                    for post in items
                ],
            },
            crumbs(site, ("Blog", "/blog/")),
        ],
    }


def article_html(post: Post) -> str:
    width, height = image_size(post.image)
    return "\n".join([
        '<nav class="crumbs" aria-label="Drobtine"><a href="/">Vina Skomina</a>'
        ' <span aria-hidden="true">/</span> <a href="/blog/">Blog</a></nav>',
        '<article class="post">',
        f'<time datetime="{post.date}">{human_date(post.date)}</time>',
        f"<h1>{escape(post.title)}</h1>",
        f'<figure class="post-hero"><img src="{escape(post.image)}" width="{width}" height="{height}"'
        f' alt="{escape(post.image_alt)}" fetchpriority="high" decoding="async" /></figure>',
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
        meta = head(site, post.seo_title, post.description, post.path, post.image,
                    post.image_alt, "article", article_schema(site, post))
        yield ROOT / "blog" / post.slug / "index.html", render(meta, article_html(post))
    meta = head(site, INDEX_TITLE, INDEX_DESCRIPTION, "/blog/", "/og-vinograd.jpg",
                INDEX_IMAGE_ALT, "website", index_schema(site, items))
    yield ROOT / "blog" / "index.html", render(meta, index_html(items), is_index=True)


def sitemap_entries(site: str) -> list[tuple[str, str]]:
    items = posts()
    if not items:
        return []
    latest = max(p.updated for p in items)
    return [(site + "/blog/", latest)] + [(site + p.path, p.updated) for p in items]
