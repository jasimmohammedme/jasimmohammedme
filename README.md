# jasimmohammed.com

Personal site for Jasim Mohammed — Founder & CEO of Red Dot Consultancy and
Scale Virtual, and owner of Red Pacific Enterprises TM.

Static site. No framework. Dark, editorial, restrained.

## Structure

```
/
├── index.html                       Landing (masthead, positioning, latest journal)
├── about.html                       Full bio, ventures, operating principles
├── contact.html                     Email + newsletter subscribe
├── journal/
│   ├── index.html                   Blog index
│   ├── notes-on-owning-your-distribution.html
│   └── the-quiet-compounding-of-operating-cadence.html
├── assets/
│   ├── css/site.css                 All styling
│   ├── js/site.js                   Nav highlighting + form UX
│   └── img/                         Drop portrait.jpg and og.jpg here
├── robots.txt
├── sitemap.xml
├── .nojekyll                        For GitHub Pages
└── README.md
```

## What to swap in

1. **Your photo.** Drop `assets/img/portrait.jpg` (portrait, ~1200×1500).
   Then in `index.html` and `about.html`, replace the block marked
   `Portrait — reserved` with `<img src="/assets/img/portrait.jpg" alt="Jasim Mohammed" />`.

2. **Open Graph image.** Drop `assets/img/og.jpg` (1200×630) for link
   previews on LinkedIn / X / iMessage.

3. **Newsletter provider.** Pick one and swap the form `action`:
   - **Buttondown** — cleanest, ~$9/mo. Set `action="https://buttondown.email/api/emails/embed-subscribe/YOUR_USERNAME"`.
   - **ConvertKit** — use their embedded form's action URL.
   - **Mailchimp** — same, use their embedded form's action URL.
   - **Beehiiv** — same.
   Search this repo for `action="#"` — there are four forms (index, journal
   index, contact, and both journal posts). Update all of them.

4. **LinkedIn URL.** In `index.html`, the JSON-LD `sameAs` array has a
   placeholder LinkedIn URL. Replace with your real profile URL.

5. **Domain.** All canonical URLs assume `jasimmohammed.com`. If you use a
   different domain, search-and-replace across the repo.

## Adding a journal entry

Copy one of the existing files in `/journal/`, rename it with a slug like
`your-post-slug.html`, and update:

- `<title>`, `<meta name="description">`, `<link rel="canonical">`
- All `og:*` and `article:*` meta tags
- The JSON-LD `Article` block (headline, datePublished)
- The article title, meta, and body

Then add it to:
- `/journal/index.html` — new `<li class="entry">…</li>`
- `/index.html` — same, if you want it on the home page
- `/sitemap.xml` — new `<url>` entry

## Deployment

Any static host works. Options in order of simplicity:

**GitHub Pages** — In the repo settings, Pages → Source: `main` branch,
`/` (root). Add a `CNAME` file with your domain, point DNS at
`185.199.108.153/109/110/111` (A records) or `<user>.github.io` (CNAME).

**Vercel / Netlify / Cloudflare Pages** — Connect the repo, no build
command, output directory `/`. Add the custom domain in the dashboard.

## SEO checklist for ranking on "Jasim Mohammed"

The technical foundation is done: semantic HTML, JSON-LD `Person` schema,
canonical URLs, sitemap, robots, Open Graph. What matters next:

1. **Submit the sitemap** to Google Search Console (`sitemap.xml`).
2. **Register the domain** to yourself; make sure WHOIS resolves cleanly.
3. **Get one or two authoritative inbound links** — LinkedIn "About" pointing
   here, Red Dot Consultancy site pointing here, Scale Virtual site pointing
   here. Google resolves ambiguity between people with the same name largely
   through the graph of sites that link consistently to one identity.
4. **Publish**. Ranking for a personal name follows content velocity plus
   consistent identity signals. Two or three journal posts a month for six
   months does more than any technical trick.
5. **Do not** buy links, use hidden text, or run generic backlink schemes.
   Google's spam signals detect them and the penalty is worse than the
   invisibility.

## Local preview

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```
