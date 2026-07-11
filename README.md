# jasimmohammed.co

Personal site for **Jasim Mohammed** — Owner of Red Pacific Enterprises;
Founder at Red Dot Consultancy and ScaleVirtual.

A single, dark, minimal static page. No framework, no build step.

## Structure

```
/
├── index.html                 The entire site — one self-contained file
│                              (inlined CSS, subset Inter font, base64 photo)
├── assets/
│   └── img/jasim-mohammed.jpg  Profile photo, used only as the og:image preview
├── robots.txt                 Allows all; points to sitemap
├── sitemap.xml                Single URL (the root)
├── vercel.json                Clean URLs, legacy redirects, cache + security headers
└── README.md
```

## Editing the page

The whole site is one file, `index.html`, top to bottom:

1. `<head>` — title, meta, Open Graph, favicon, inlined `@font-face` (Inter),
   inlined CSS, and the JSON-LD `Person` block.
2. `<body>` — photo (base64 data URI), name, Owner line, Founder line, email,
   YouTube icon, footer.

Keep the JSON-LD `Person` block in sync with the visible text when you change
the name, roles, email, or links — that is what Google reads to connect the
identity when ranking the name.

### Swapping the photo

The visible photo is a base64 data URI embedded directly in `index.html` (kept
inline so the page loads in a single request). To replace it, regenerate the
data URI from a square image and also replace `assets/img/jasim-mohammed.jpg`,
which is used separately as the `og:image` link-preview.

### Fonts

Inter (SIL Open Font License), subset to the glyphs the page uses and inlined
as woff2 — no external font request, no proprietary fonts referenced.

## Deployment

Hosted on **Vercel**, auto-deploying from `main`. No build command; output is
the repo root. Every push to `main` ships in ~30 seconds; every branch push
gets a preview URL.

Custom domain `jasimmohammed.co` is attached in Vercel → Settings → Domains,
with DNS at the registrar (A record `@` → Vercel's IP; optional `www` CNAME).

Legacy paths from the earlier multi-page version (`/about`, `/contact`,
`/journal/*`) 301-redirect to `/` via `vercel.json`, so old links never 404.

## SEO

Foundation in place: semantic HTML, JSON-LD `Person` schema, canonical URL,
`sitemap.xml`, `robots.txt`, Open Graph tags. To rank for the name:

1. Submit `https://jasimmohammed.co/sitemap.xml` in Google Search Console.
2. Point authoritative profiles (LinkedIn, YouTube, the company sites) back
   here so the identity graph resolves to one person.
3. No link schemes or hidden text — the penalty outweighs any gain.

## Local preview

```bash
python3 -m http.server 8000
# open http://localhost:8000
```
