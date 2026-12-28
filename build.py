"""Builds public/index.html (the website) from src/index.html (the page)."""
import re, pathlib
s = pathlib.Path('src/index.html').read_text(encoding='utf8')
desc = 'Βρείτε ποιο πακέτο ρεύματος συμφέρει το σπίτι σας. 47 σταθερά πακέτα από 10 εταιρείες, με δωρεάν ανεξάρτητο υπολογισμό.'
title = 'Φθηνή Ώρα: ποιο πακέτο ρεύματος με συμφέρει;'
UR = {'greek': 'U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF', 'latin': 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'}
ff = ''.join(f"@font-face{{font-family:'{n}';font-style:normal;font-weight:1 1000;font-display:swap;src:url(fonts/{f}-{k}-wght-normal.woff2) format('woff2');unicode-range:{u}}}" for n, f in (('Sofia Sans', 'sofia-sans'), ('Sofia Sans Condensed', 'sofia-sans-condensed')) for k, u in UR.items())
s, n = re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>', f'<style>{ff}</style>', s); assert n == 1
s, n = re.subn(r'<meta name="claude:search"[^>]*>\n', '', s); assert n == 1
site = pathlib.Path('site-url.txt').read_text().strip() if pathlib.Path('site-url.txt').exists() else ''
head = f'''<title>{title}</title>
<meta name="description" content="{desc}">
<meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';script-src 'unsafe-inline';font-src 'self';img-src 'self';base-uri 'none';form-action 'none'">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#083d7a">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:locale" content="el_GR"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'''
if site: head += f'\n<link rel="canonical" href="{site}/"><meta property="og:url" content="{site}/"><meta property="og:image" content="{site}/share.png"><meta name="twitter:card" content="summary_large_image">'
assert s.count('<title>Φθηνή Ώρα</title>') == 1
s = s.replace('<title>Φθηνή Ώρα</title>', head)
s = s.replace('<body>', '<body>\n<noscript><p style="padding:20px">Η σελίδα χρειάζεται JavaScript για να κάνει τους υπολογισμούς. This page needs JavaScript.</p></noscript>', 1)
pathlib.Path('public/index.html').write_text(s, encoding='utf8')
pathlib.Path('public/robots.txt').write_text('User-agent: *\nAllow: /\n')
