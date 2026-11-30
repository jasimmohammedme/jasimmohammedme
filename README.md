# jasimmohammed.co

Personal homepage of **Jasim Mohammed** — founder of Red Dot Consultancy and
scalevirtual.

A single white page. No framework, no build step.

## Structure

```
/
├── index.html                       Photo, name, short intro, YouTube link, Writings link
├── writings/index.html             Writings page (placeholder: "See you soon.", noindex)
├── lists/
│   ├── index.html                   Lists index — links to Movies, Books, Places
│   ├── movies.html                  Empty placeholder (noindex)
│   ├── books.html                   Empty placeholder (noindex)
│   └── places.html                  Empty placeholder (noindex)
├── assets/
│   ├── fonts/inter.woff2            Inter (SIL Open Font License), weights 400–600, Latin subset
│   └── img/
│       ├── jasim-mohammed-avatar.jpg  Header photo (112px)
│       └── jasim-mohammed.jpg         og:image for link previews (512px)
├── robots.txt
├── sitemap.xml
└── vercel.json                      Clean URLs, legacy redirects, cache + security headers
```

## Editing

The home page is `index.html` — the header (photo + name + Writings link),
the intro paragraphs, and the inlined `<style>`. `writings/index.html` and the `lists/` pages are
placeholders sharing the same header/style; each is `noindex` until it has real
content (then drop the noindex and add it to `sitemap.xml`). The nav links are
Writings and Lists; Lists is a small digital garden (Movies, Books, Places). Keep
the JSON-LD `Person` block in `index.html` in sync when the name, links, or
email change.

## Deployment

Hosted on **Vercel**, auto-deploying from `main`. Output is the repo root.
Legacy paths (`/about`, `/contact`, `/journal/*`, `/musings/*`) 301-redirect
to `/`. Files under `/assets` are served with a one-year immutable cache, so
give a replaced font or image a new filename.

## Local preview

```bash
python3 -m http.server 8000
# open http://localhost:8000
```
