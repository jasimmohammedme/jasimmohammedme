# jasimmohammed.co

Personal homepage of **Jasim Mohammed** — founder of Red Dot Consultancy and
scalevirtual.

A single black page. No framework, no build step.

## Structure

```
/
├── index.html                       Home: intro + year-by-year scroll story (photos slide up, text fades in place)
├── writings/index.html              Writings list (date, then clickable title)
├── writings/<slug>/index.html       One writing
├── assets/
│   ├── fonts/inter.woff2            Inter (SIL Open Font License), weights 400–600, Latin subset
│   ├── img/                         WebP photos (portrait, story/, writings)
├── tools/build-writings.py          Regenerates the Writings pages and sitemap
├── tools/build-headers.py           Rebuilds vercel.json CSP hashes after any HTML change
├── tools/fingerprint.py             Renames images to name.<hash>.webp so caches never serve old copies
├── robots.txt
├── sitemap.xml
└── vercel.json                      Clean URLs, legacy redirects, cache + security headers
```

## Editing

The home page is `index.html` — the header (name + Writings link),
the intro paragraphs, and the inlined `<style>`. `writings/index.html` is a
placeholder sharing the same header/style; it is `noindex` until it has real
content (then drop the noindex and add it to `sitemap.xml`). Keep
the JSON-LD `Person` block in `index.html` in sync when the name, links, or
email change.

## Deployment

Hosted on **Vercel**, auto-deploying from `main`. Output is the repo root.
Legacy paths (`/about`, `/contact`, `/journal/*`, `/musings/*`, `/lists/*`) 301-redirect
to `/`. Files under `/assets` are served with a one-year immutable cache, so
give a replaced font or image a new filename.

## Local preview

```bash
python3 -m http.server 8000
# open http://localhost:8000
```
