# jasimmohammed.co

Personal site and writing of **Jasim Mohammed** — founder of Red Dot
Consultancy and ScaleVirtual. *Musings on business and life.*

Plain static HTML on a white page. No framework, no build step.

## Structure

```
/
├── index.html                       Home: intro, YouTube link
├── musings/
│   ├── index.html                   List of posts (date, title, excerpt)
│   └── <slug>.html                  One file per post
├── assets/
│   ├── fonts/inter.woff2            Inter (SIL Open Font License), weights 400–600, Latin subset
│   └── img/
│       ├── jasim-mohammed-avatar.jpg  Header photo (112px)
│       └── jasim-mohammed.jpg         og:image for link previews (512px)
├── feed.xml                         RSS feed of musings (linked from the nav icon)
├── robots.txt
├── sitemap.xml
└── vercel.json                      Clean URLs, legacy redirects, cache + security headers
```

Every page shares the same `<header>` (photo, name, "Musings on business and
life", Home / Musings / RSS), footer, and inlined `<style>` block — keep them
identical across pages when editing. Layout follows nithinkamath.me: 740px
header, 710px musings list, 680px text column, 18px/28px Inter.

## Adding a musing

1. Copy an existing file in `musings/` to `musings/<new-slug>.html`.
2. Update `<title>`, meta description, canonical, `og:*` tags, and the
   `BlogPosting` JSON-LD (headline, description, dates, URLs).
3. Replace the `<time>`, `<h1>`, and article body.
4. Add an entry at the top of the list in `musings/index.html` (day + month,
   title link, read time, one-sentence excerpt) and to its `Blog` JSON-LD.
5. Add the URL to `sitemap.xml` and an `<item>` to `feed.xml`.

## Deployment

Hosted on **Vercel**, auto-deploying from `main`. Output is the repo root.
`cleanUrls` serves `/musings/<slug>` from `musings/<slug>.html`. Legacy paths
(`/about`, `/contact`, `/journal/*`) 301-redirect to `/`.

Files under `/assets` are served with a one-year immutable cache, so if you
replace a font or image, give it a new filename and update the references.

## SEO

Each page has a canonical URL, Open Graph tags, and JSON-LD (`Person` on the
home page, `Blog` on the musings list, `BlogPosting` on each post).
`sitemap.xml` is submitted in Google Search Console.

## Local preview

```bash
python3 -m http.server 8000
# open http://localhost:8000  (post links need the .html suffix locally)
```
