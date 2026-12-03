"""Rebuild vercel.json so the Content-Security-Policy matches the inline scripts in the HTML.
Run this after changing any page: python3 tools/build-headers.py ."""
import base64, glob, hashlib, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'
hashes = set()
for f in glob.glob(os.path.join(root,'**','*.html'), recursive=True):
    for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', open(f,encoding='utf-8').read(), re.S):
        hashes.add("'sha256-" + base64.b64encode(hashlib.sha256(m.group(1).encode()).digest()).decode() + "'")
csp = "; ".join([
  "default-src 'none'",
  # 'self' covers Cloudflare's email-decode script; the insights host is Cloudflare Web Analytics
  "script-src 'self' 'inline-speculation-rules' https://static.cloudflareinsights.com " + " ".join(sorted(hashes)),
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data:",
  "font-src 'self'",
  "connect-src 'self' https://cloudflareinsights.com",
  "form-action 'none'",
  "base-uri 'none'",
  "frame-ancestors 'none'",
  "object-src 'none'",
  "manifest-src 'self'",
  "upgrade-insecure-requests",
])
cfg = json.load(open(os.path.join(root,'vercel.json')))
secure = [
  {"key":"Content-Security-Policy","value":csp},
  {"key":"Strict-Transport-Security","value":"max-age=63072000"},
  {"key":"X-Content-Type-Options","value":"nosniff"},
  {"key":"X-Frame-Options","value":"DENY"},
  {"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},
  {"key":"Permissions-Policy","value":"accelerometer=(), autoplay=(), camera=(), display-capture=(), encrypted-media=(), fullscreen=(self), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), midi=(), payment=(), usb=(), xr-spatial-tracking=(), interest-cohort=()"},
  {"key":"Cross-Origin-Opener-Policy","value":"same-origin"},
  {"key":"Cross-Origin-Resource-Policy","value":"same-origin"},
  {"key":"X-Permitted-Cross-Domain-Policies","value":"none"},
]
cfg["headers"] = [
  {"source":"/assets/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]},
  {"source":"/(.*)","headers":secure},
]
json.dump(cfg, open(os.path.join(root,'vercel.json'),'w'), indent=2)
open(os.path.join(root,'vercel.json'),'a').write("\n")
print(f"{len(hashes)} inline scripts hashed")
