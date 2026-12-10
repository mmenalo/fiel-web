"""Završna obrada site/ za službenu objavu na https://fielnode.hr.
Pokreće ga objava/pripremi.sh nakon obrasci.py. Radi:
 1. Google fontove poslužuje s vlastite domene (GDPR), iz objava/fonts/
 2. varijanta-3.html -> / (početna), stara adresa ide 301 u _redirects
 3. SEO: naslov, opis, canonical, Open Graph i strukturirani podaci (JSON-LD)
 4. tekst Pravila privatnosti iz objava/pravila-privatnosti.html
 5. stranicu 404.html
 6. sitemap.xml i redak Sitemap u robots.txt
"""
import datetime, glob, json, os, re, shutil, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
OBJ = os.path.dirname(os.path.abspath(__file__))
DOMENA = "https://fielnode.hr"
greske = []

def provjeri(uvjet, poruka):
    if not uvjet:
        greske.append(poruka)

# Naslov i opis po stranici. None = ostaje opis iz pregleda.
SEO = {
    "index.html": ("Pametna kuća, video nadzor i alarmi – ugradnja, Zagreb | Fiel Node",
        "Projektiramo i ugrađujemo pametne kuće, video nadzor, IP portafone, alarme Ajax i Wi-Fi mrežu u Zagrebu i okolici. Sustav radi lokalno, bez pretplate. Besplatan dolazak i ponuda."),
    "pametna-kuca.html": ("Ugradnja pametne kuće – Zagreb i okolica | Fiel Node", None),
    "video-nadzor-i-portafoni.html": ("Video nadzor i IP portafoni – ugradnja, Zagreb | Fiel Node", None),
    "alarmni-sustav.html": ("Alarmni sustav Ajax – ugradnja, Zagreb | Fiel Node", None),
    "mrezna-oprema.html": ("Wi-Fi i mreža Ubiquiti UniFi – ugradnja, Zagreb | Fiel Node", None),
    "pametna-rasvjeta.html": ("Pametna rasvjeta – projekt i ugradnja, Zagreb | Fiel Node", None),
    "pametne-brave.html": ("Pametne brave – ugradnja, Zagreb | Fiel Node", None),
    "rolete-i-zaluzine.html": ("Pametne rolete i žaluzine – ugradnja, Zagreb | Fiel Node", None),
    "grijanje-i-klima.html": ("Pametno grijanje i klima – Zagreb | Fiel Node", None),
    "servis-i-odrzavanje.html": ("Servis i održavanje pametne kuće – Zagreb | Fiel Node", None),
    "za-investitore.html": ("Pametne instalacije za stambene zgrade – Zagreb | Fiel Node", None),
}
# Stranice usluga: naziv usluge za strukturirane podatke
USLUGE = {
    "pametna-kuca.html": "Ugradnja pametne kuće",
    "video-nadzor-i-portafoni.html": "Ugradnja video nadzora i IP portafona",
    "alarmni-sustav.html": "Ugradnja alarmnog sustava Ajax",
    "mrezna-oprema.html": "Ugradnja Wi-Fi i žičane mreže Ubiquiti UniFi",
    "pametna-rasvjeta.html": "Pametna rasvjeta",
    "pametne-brave.html": "Ugradnja pametnih brava",
    "rolete-i-zaluzine.html": "Motorizacija roleta i žaluzina",
    "grijanje-i-klima.html": "Pametno upravljanje grijanjem i klimom",
    "servis-i-odrzavanje.html": "Servis i održavanje pametne kuće",
    "za-investitore.html": "Pametne instalacije za stambene zgrade",
}
FIRMA = {
    "@type": "HomeAndConstructionBusiness",
    "@id": DOMENA + "/#firma",
    "name": "Fiel Node d.o.o.",
    "url": DOMENA + "/",
    "logo": DOMENA + "/fiel-logo.png",
    "image": DOMENA + "/fiel-logo.png",
    "telephone": "+385 98 802 490",
    "email": "info@fielnode.hr",
    "address": {"@type": "PostalAddress", "streetAddress": "Rušiščak 5b",
                "postalCode": "10090", "addressLocality": "Zagreb", "addressCountry": "HR"},
    "areaServed": [{"@type": "City", "name": "Zagreb"},
                   {"@type": "AdministrativeArea", "name": "Zagrebačka županija"}],
    "knowsAbout": ["pametna kuća", "video nadzor", "IP portafoni", "alarmni sustav Ajax",
                   "Ubiquiti UniFi mreža", "pametna rasvjeta", "pametne brave",
                   "rolete i žaluzine", "grijanje i klima"],
}

def adresa(ime):
    if ime == "index.html":
        return DOMENA + "/"
    return DOMENA + "/" + ime[:-5]

def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")

# 1. fontovi
shutil.copytree(os.path.join(OBJ, "fonts"), os.path.join(SITE, "fonts"), dirs_exist_ok=True)
FONT_LINKOVI = re.compile(
    r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*'
    r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*'
    r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">')

# 2. varijanta-3
v3 = os.path.join(SITE, "varijanta-3.html")
if os.path.exists(v3):
    os.remove(v3)

stranice = sorted(os.path.basename(p) for p in glob.glob(SITE + "/*.html"))
for ime in stranice:
    p = os.path.join(SITE, ime)
    s = open(p).read()
    s, n = FONT_LINKOVI.subn('<link rel="stylesheet" href="/fonts/fonts.css">', s)
    provjeri(n == 1, f"{ime}: Google fontovi nisu zamijenjeni")
    s = s.replace("Rušiščak 5b, 10000 Zagreb", "Rušiščak 5b, 10090 Zagreb")  # poštanski broj iz registra (Mile 2026-12-10)
    s = s.replace('href="varijanta-3.html#', 'href="/#').replace('href="varijanta-3.html"', 'href="/"')
    provjeri("fonts.googleapis" not in s and "varijanta-3" not in s, f"{ime}: ostao googleapis ili varijanta-3")

    # 3. SEO
    naslov, opis = SEO.get(ime, (None, None))
    if naslov:
        s, n = re.subn(r"<title>[^<]*</title>", "<title>" + esc(naslov) + "</title>", s, count=1)
        provjeri(n == 1, f"{ime}: nema <title>")
    if opis:
        s = re.sub(r'\s*<meta name="description"[^>]*>', "", s)
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="description" content="' + esc(opis) + '">', 1)
    m_t = re.search(r"<title>([^<]*)</title>", s)
    m_d = re.search(r'<meta name="description" content="([^"]*)"', s)
    provjeri(m_t and m_d, f"{ime}: nedostaje naslov ili opis")
    url = adresa(ime)
    glava = [
        f'<link rel="canonical" href="{url}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:locale" content="hr_HR">',
        '<meta property="og:site_name" content="Fiel Node">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:title" content="{m_t.group(1) if m_t else ""}">',
        f'<meta property="og:description" content="{m_d.group(1) if m_d else ""}">',
        f'<meta property="og:image" content="{DOMENA}/fiel-logo.png">',
        '<link rel="icon" href="/fiel-logo.svg" type="image/svg+xml">' if '<link rel="icon"' not in s else "",
    ]
    graf = [FIRMA]
    if ime == "index.html":
        graf.append({"@type": "WebSite", "@id": DOMENA + "/#web", "url": DOMENA + "/",
                     "name": "Fiel Node", "inLanguage": "hr", "publisher": {"@id": FIRMA["@id"]}})
    if ime in USLUGE:
        graf.append({"@type": "Service", "name": USLUGE[ime], "url": url,
                     "description": m_d.group(1) if m_d else "",
                     "provider": {"@id": FIRMA["@id"]}, "areaServed": FIRMA["areaServed"]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False)
    glava.append('<script type="application/ld+json">' + ld + "</script>")
    s = s.replace("</head>", "\n".join(x for x in glava if x) + "\n</head>", 1)
    open(p, "w").write(s)

# 4. Pravila privatnosti
p = os.path.join(SITE, "pravila-privatnosti.html")
s = open(p).read()
tekst = open(os.path.join(OBJ, "pravila-privatnosti.html")).read()
s, n = re.subn(r'(<section class="legal"[^>]*>\s*<div class="wrap legal">).*?(</div>\s*</section>)',
               lambda m: m.group(1) + "\n" + tekst + "  " + m.group(2), s, count=1, flags=re.S)
provjeri(n == 1, "pravila-privatnosti.html: nije nađen odjeljak .legal")
open(p, "w").write(s)

# 5. 404
s404 = s
s404 = s404.replace("<head>", '<head>\n<base href="/">\n<meta name="robots" content="noindex">', 1)
s404 = re.sub(r'<link rel="canonical"[^>]*>\n?', "", s404)
s404 = re.sub(r'<meta property="og:[^>]*>\n?', "", s404)
s404 = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s404, flags=re.S)
s404 = re.sub(r"<title>[^<]*</title>", "<title>Stranica nije pronađena | Fiel Node</title>", s404, count=1)
s404 = re.sub(r'<span class="label">[^<]*</span><h1>[^<]*</h1><p class="lead">[^<]*</p>',
              '<span class="label">Greška 404</span><h1>Stranica nije pronađena</h1>'
              '<p class="lead">Adresa je možda pogrešno upisana ili je stranica premještena.</p>', s404, count=1)
s404, n = re.subn(r'(<div class="wrap legal">).*?(</div>\s*</section>)',
    lambda m: m.group(1) + """
    <p>Pogledajte <a href="/">početnu stranicu</a> ili izravno:</p>
    <ul>
      <li><a href="/pametna-kuca">Pametna kuća</a></li>
      <li><a href="/video-nadzor-i-portafoni">Video nadzor i portafoni</a></li>
      <li><a href="/alarmni-sustav">Alarmni sustav Ajax</a></li>
      <li><a href="/mrezna-oprema">Wi-Fi i mreža</a></li>
      <li><a href="/kontakt">Kontakt</a></li>
    </ul>
    <p>Ili nas nazovite na <a href="tel:+38598802490">+385 98 802 490</a>.</p>
  """ + m.group(2), s404, count=1, flags=re.S)
provjeri(n == 1 and "Greška 404" in s404, "404: predložak nije prepoznat")
open(os.path.join(SITE, "404.html"), "w").write(s404)

# 6. sitemap i robots
danas = datetime.date.today().isoformat()
redovi = []
for ime in stranice:
    if ime in ("varijanta-3.html", "404.html"):
        continue
    prio = "1.0" if ime == "index.html" else ("0.8" if ime in USLUGE else "0.5")
    redovi.append(f"  <url><loc>{adresa(ime)}</loc><lastmod>{danas}</lastmod><priority>{prio}</priority></url>")
open(os.path.join(SITE, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(redovi) + "\n</urlset>\n")
with open(os.path.join(SITE, "robots.txt"), "a") as f:
    f.write("\nSitemap: " + DOMENA + "/sitemap.xml\n")
shutil.copy(os.path.join(OBJ, "_redirects"), os.path.join(SITE, "_redirects"))

if greske:
    print("GREŠKE:\n " + "\n ".join(greske)); sys.exit(1)
print(f"dovrsi: {len(stranice)} stranica, sitemap {len(redovi)} adresa, 404, fontovi lokalno")
