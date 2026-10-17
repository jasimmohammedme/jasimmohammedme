# jasimmohammed.co

Personal homepage of **Jasim Mohammed** — founder of Red Dot Consultancy and
scalevirtual.

A single white page. No framework, no build step.

## Structure

```
/
├── index.html                       Photo, name, short intro, YouTube link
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

Everything is in `index.html` — the header (photo + name), the intro
paragraphs, and the inlined `<style>`. Keep the JSON-LD `Person` block in
`<head>` in sync when the name, links, or email change.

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
