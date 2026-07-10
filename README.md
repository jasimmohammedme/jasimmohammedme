# jasimmohammed.co

Personal site for **Jasim Mohammed** — Owner of Red Pacific Enterprises;
Founder at Red Dot Consultancy and ScaleVirtual.

A single, dark, minimal static page. No framework, no build step.

## Structure

```
/
├── index.html            The page (photo, name, roles, email, YouTube, subscribe)
├── assets/
│   ├── css/site.css      All styling
│   ├── js/site.js        Newsletter form UX + footer year
│   └── img/portrait.jpg  Profile photo
├── robots.txt            Allows all; points to sitemap
├── sitemap.xml           Single URL (the root)
├── vercel.json           Clean URLs, legacy redirects, cache + security headers
└── README.md
```

## Editing the page

Everything lives in `index.html`. The pieces, top to bottom:

| Element | Where |
|---|---|
| Photo | `assets/img/portrait.jpg` (square; swap the file, keep the name) |
| Name | `.solo__name` |
| Owner line → redpacificenterprises.com | `.solo__role` |
| Founder line | `.solo__role--muted` |
| Email (redpacificent@gmail.com) | `.solo__email` |
| YouTube → youtube.com/@jasimmohammedco | `.solo__yt` |
| Subscribe heading + line + form | `.solo__subscribe` |

Keep the JSON-LD `Person` block in `<head>` in sync when you change the
name, roles, email, or links — that is what Google reads to connect the
identity when ranking the name.

## Newsletter

The subscribe form is a placeholder (`action="#"`); `site.js` shows a
confirmation but does not store the address. To collect real signups, pick a
provider and set the form's `action` to its embed endpoint:

- **Buttondown** — `https://buttondown.email/api/emails/embed-subscribe/USERNAME`
- **ConvertKit / Beehiiv / Mailchimp** — use the embedded form's action URL

There is one form, in `index.html`.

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
