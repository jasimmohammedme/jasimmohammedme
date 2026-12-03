"""Give every image a content fingerprint in its filename (name.<hash>.webp) and update all references.
Any change to an image gives it a new URL, so the one-year cache can never serve an old copy.
Run after changing any image:  python3 tools/fingerprint.py ."""
import glob, hashlib, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'
TEXT = glob.glob(os.path.join(root,'**','*.html'), recursive=True) + [os.path.join(root,'tools','build-writings.py')] + sys.argv[2:]
renames = {}
for f in sorted(glob.glob(os.path.join(root,'assets','img','**','*.webp'), recursive=True)):
    d, name = os.path.split(f)
    base = re.sub(r'\.[0-9a-f]{8}\.webp$', '.webp', name)[:-5]          # drop an old fingerprint
    h = hashlib.sha256(open(f,'rb').read()).hexdigest()[:8]
    new = f'{base}.{h}.webp'
    if new != name:
        os.rename(f, os.path.join(d,new))
    renames[base] = (os.path.relpath(d, os.path.join(root,'assets','img')), new)
for t in TEXT:
    if not os.path.exists(t): continue
    s = open(t, encoding='utf-8').read(); s0 = s
    for base,(sub,new) in renames.items():
        prefix = '/assets/img/' + ('' if sub=='.' else sub+'/')
        s = re.sub(re.escape(prefix+base) + r'(?:\.[0-9a-f]{8})?\.webp', prefix+new, s)
    if s != s0: open(t,'w',encoding='utf-8').write(s)
print(len(renames), 'images fingerprinted')
