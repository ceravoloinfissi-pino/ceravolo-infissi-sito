#!/usr/bin/env python3
"""Generatore del sito Ceravolo Infissi.
Modifica i dati qui sotto e rilancia:  python3 build.py
Il sito finito viene scritto nella cartella ./site
"""
import json, os, shutil, html, datetime

# ------------------------------------------------------------------ CONFIG
BASE_URL = "https://ceravoloinfissi.it"   # DA CONFERMARE: dominio definitivo
SITE = {
    "name": "Ceravolo Infissi",
    "tel": "335 823 6273", "tel_href": "+393358236273",
    "wa": "327 880 4426", "wa_href": "393278804426",
    "email": "ceravoloinfissi@gmail.com", "piva": "00953850799", "rea": "TO-149396", "legal": "Ceravolo Infissi di Ceravolo Giuseppe Agostino", "titolare": "Ceravolo Giuseppe Agostino",
    "street": "Via dei Ronchi 51/B", "cap": "10091", "city": "Alpignano", "prov": "TO",
    "fb": "https://www.facebook.com/ceravoloinfissi",
    "gbp": "https://maps.app.goo.gl/naNBkkmWqEahBwmT9",          # scheda Google Business Profile
    "gbp_voto": "5,0", "gbp_n": 13,   # aggiornare quando crescono le recensioni
    "gbp_cid": "https://maps.google.com/?cid=8017892061778942660", "lat": 45.10745, "lng": 7.51352,
    "ig": "https://www.instagram.com/ceravoloinfissi",
    "orari": None,
    # --- Tracciamento (si attiva solo col consenso del visitatore) ---
    "upload_endpoint": "https://script.google.com/macros/s/AKfycbym971YGnRv8fHF9lNuWhhrLps5pYCp_LHrsEX69Zat_YQpmvt8YddDVDL9u2jIROj4Fg/exec", "ga4": "G-6M2MHKP6ZX",          # ID Google Analytics 4 (attivo solo nella versione online, non nell'anteprima)
    "stat": True,         # True = banner + policy prevedono le statistiche GA4
    "meta_pixel": "",     # ID Pixel di Meta (Facebook/Instagram), es. "123456789012345"
    "mkt": False,         # True quando si attiva il Pixel: aggiunge la categoria Marketing al banner
    "gsc": "",            # codice di verifica Google Search Console (meta tag), se non si usa il DNS   # es. "Lun–Ven 8:00–12:00 / 14:00–18:00"  (DA INSERIRE)
}
COMUNI = ["Torino", "Alpignano", "Rivoli", "Collegno", "Grugliasco", "Pianezza",
          "Venaria Reale", "Borgaro Torinese", "Caselle Torinese", "Ciriè",
          "Moncalieri", "Orbassano", "Druento", "San Gillio", "Avigliana"]
AREE_PIEMONTE = ["Langhe", "Monferrato", "Cuneese", "Biellese", "Sestriere", "Valle d'Aosta"]   # zone fuori provincia
TODAY = datetime.date.today().isoformat()
OUT = os.environ.get("CV_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
LIVE = bool(os.environ.get("CV_LIVE"))
ARCH = True            # area professionisti online
ARCH_UPLOAD = bool(SITE.get("upload_endpoint"))   # modulo caricamento DWG/foto collegato a Google Drive (Apps Script)   # True = versione online: niente meta per l'anteprima

WA_LINK = f"https://wa.me/{SITE['wa_href']}"
TEL_LINK = f"tel:{SITE['tel_href']}"
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3.2 29l7.3-1.9c1.8 1 3.8 1.5 5.9 1.5h0c7 0 12.7-5.7 12.7-12.6S23 3 16 3zm0 23.1c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.3 1.1 1.2-4.2-.3-.4c-1-1.6-1.5-3.5-1.5-5.4C5.4 9.8 10.2 5.1 16 5.1s10.6 4.7 10.6 10.5S21.8 26.1 16 26.1zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1c-.3-.2-1.3-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.7 1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.7-.5z"/></svg>'

_HERE = os.path.dirname(os.path.abspath(__file__))
# Logo originale: va messo in assets/logo.png (lo stesso file usato su WordPress)
if os.path.exists(os.path.join(_HERE, "assets", "logo.png")):
    LOGO = '<img src="assets/logo.png" alt="Ceravolo Infissi" width="185" height="64">'
else:  # segnaposto finché non arriva il file del logo
    LOGO = '<span class="logo-txt"><span class="mark"></span><span><b>CERAVOLO</b><small>INFISSI</small></span></span>'

import hashlib
from urllib.parse import quote
_HERE = os.path.dirname(os.path.abspath(__file__))
ASSET_V = {k: hashlib.md5(open(os.path.join(_HERE, "assets", f), "rb").read()).hexdigest()[:8] for k, f in (("css", "style.css"), ("js", "main.js"))}   # evita che il browser usi file vecchi in cache
def esc(s): return html.escape(s, quote=True)
TELI = '<span class="tel-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg></span>'
CALI = '<span class="tel-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg></span>'
def WAI(cls='wa-ico'): return f'<span class="{cls}" aria-hidden="true">{WA_SVG}</span>'
IMGMETA = json.load(open(os.path.join(_HERE, "assets", "img", "meta.json")))
LAB1 = ("laboratorio-serramenti-alpignano-telai", "Serramenti finiti nell'officina Ceravolo Infissi di Alpignano")
LAB2 = ("laboratorio-alpignano-profili-alluminio", "Lavorazione dei profili in alluminio nell'officina di Alpignano")
PINO = ("giuseppe-pino-ceravolo-fondatore-ceravolo-infissi", "Giuseppe Ceravolo, fondatore di Ceravolo Infissi ad Alpignano")
DINO = ("dino-ceravolo-ceravolo-infissi", "Dino Ceravolo, seconda generazione di Ceravolo Infissi")
LAB_EST = ("laboratorio-ceravolo-infissi-alpignano-esterno", "Esterno dell'officina Ceravolo Infissi ad Alpignano (TO)")
LAB_LEGNO = ("profili-alluminio-effetto-legno-laboratorio-alpignano", "Profili in alluminio effetto legno in lavorazione nell'officina di Alpignano")
LAB_MAG = ("profili-alluminio-magazzino-ceravolo-alpignano", "Profili in alluminio pronti per la lavorazione nel magazzino Ceravolo di Alpignano")
FURGONE = ("furgone-serramenti-posa-diretta-alpignano", "Serramenti caricati sul furgone Ceravolo per la posa diretta")
PINO_POSA = ("pino-ceravolo-posa-serramento-senza-intermediari", "Giuseppe Ceravolo durante la posa di un serramento, senza intermediari")
PINO_LAB = ("pino-ceravolo-lavoro-laboratorio-alpignano", "Giuseppe Ceravolo al lavoro nell'officina di Alpignano")
TRONC = ("troncatrice-taglio-profili-laboratorio-alpignano", "Troncatrice per il taglio dei profili nell'officina di Alpignano")
TELAI_BLU = ("telai-alluminio-produzione-laboratorio-alpignano", "Telai in alluminio in produzione nell'officina di Alpignano")
LAB_OP = ("laboratorio-alpignano-lavorazione-serramenti", "Lavorazione dei serramenti nell'officina Ceravolo di Alpignano")
def pic(im, cls="", eager=False, sizes="(max-width:900px) 100vw, 50vw"):
    name, alt = im
    if name.endswith(".svg"):  # illustrazione vettoriale (provvisoria, al posto di una foto reale)
        return f'<img class="pic {cls}" src="assets/img/{name}" width="800" height="600" alt="{esc(alt)}" loading="lazy" decoding="async">'
    m = IMGMETA[name]; w, h = m[0], m[1]; ws = m[2] if len(m) > 2 else 600
    lo = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="pic {cls}" src="assets/img/{name}-1200.webp" srcset="assets/img/{name}-600.webp {ws}w, '
            f'assets/img/{name}-1200.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}" {lo} decoding="async">')
TEASER = {
    "infissi-alluminio-torino.html": "Robusti, sottili e senza manutenzione, anche nella versione minimale.",
    "infissi-legno-alluminio-torino.html": "Il calore del legno dentro casa, la resistenza dell'alluminio fuori.",
    "infissi-pvc-torino.html": "Ottimo isolamento termico e acustico, con un eccellente rapporto qualità-prezzo.",
    "infissi-legno-torino.html": "Il fascino del materiale naturale, ideale per case d'epoca e centri storici.",
    "porte-blindate-torino.html": "Sicurezza per il tuo ingresso, con il livello di protezione e la finitura che scegli tu.",
    "porte-interne-torino.html": "Battenti, scorrevoli, a scomparsa o filomuro, coordinate con serramenti e arredo.",
    "pergole-bioclimatiche-torino.html": "Lamelle orientabili per vivere terrazzo e giardino in ogni stagione.",
    "tende-da-sole-torino.html": "Ombra e fresco su balconi e terrazzi, realizzate su misura.",
    "persiane-scuri-oscuranti-torino.html": "Persiane e scuri in alluminio, anche effetto legno, senza verniciature.",
    "zanzariere-torino.html": "Zanzariere su misura per finestre e portefinestre, discrete e resistenti.",
}

def card_pic(p):
    return pic(p["img"], "r43", sizes="(max-width:640px) 100vw, 33vw") if p.get("img") else ""

def ph(label, cls=""):
    """Segnaposto per una foto reale (da sostituire)."""
    return f'<div class="ph {cls}" role="img" aria-label="{esc(label)}"><span>{esc(label)}</span></div>'

# ------------------------------------------------------------------ NAV
NAV = [('index.html', 'Home'), ('prodotti.html', 'Prodotti'), ('lavori-realizzati.html', 'Lavori'), ('assistenza.html', 'Assistenza'), ('chi-siamo.html', 'Chi siamo'), ('zone-servite.html', 'Zone servite'), ('serramenti-architetti-geometri-torino.html', 'Professionisti'), ('blog.html', 'Blog'), ('contatti.html', 'Contatti')]

PRODUCTS = []   # riempito sotto
ZONES = []
POSTS = []

def localbusiness():
    d = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "@id": BASE_URL + "/#azienda", "name": SITE["name"], "url": BASE_URL + "/",
        "telephone": "+39 " + SITE["tel"], "email": SITE["email"], "vatID": "IT" + SITE["piva"], "legalName": SITE["legal"], "taxID": SITE["piva"], "foundingDate": "1994", "founder": {"@type": "Person", "name": "Giuseppe Ceravolo"},
        "description": "Serramentista e produttore di infissi e serramenti su misura con officina ad Alpignano (TO) dal 1994. Produzione propria, posa e assistenza tecnica diretta a Torino, provincia e in tutto il Piemonte.",
        "address": {"@type": "PostalAddress", "streetAddress": SITE["street"], "postalCode": SITE["cap"],
                    "addressLocality": SITE["city"], "addressRegion": "TO", "addressCountry": "IT"},
        "areaServed": [{"@type": "City", "name": c} for c in COMUNI] + [{"@type": "AdministrativeArea", "name": a} for a in ["Città metropolitana di Torino"] + AREE_PIEMONTE],
        "sameAs": [SITE["gbp_cid"], SITE["fb"], SITE["ig"]],
        "geo": {"@type": "GeoCoordinates", "latitude": SITE["lat"], "longitude": SITE["lng"]},
        "logo": BASE_URL + "/assets/logo.png",
        "image": [BASE_URL + "/assets/img/laboratorio-serramenti-alpignano-telai-1200.webp",
                  BASE_URL + "/assets/img/finestra-ad-arco-alluminio-torino-1200.webp"],
        "hasMap": SITE["gbp_cid"],
        "knowsAbout": ["serramentista", "serramenti", "infissi", "finestre e portefinestre", "infissi in alluminio", "infissi in legno-alluminio", "infissi in PVC", "serramenti su misura",
                       "porte blindate", "porte interne", "produzione diretta di infissi", "serramenti su misura dal produttore", "pergole bioclimatiche", "tende da sole", "zanzariere", "persiane e scuri", "sostituzione finestre"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["short"] + " a Torino e provincia",
                        "url": BASE_URL + "/" + p["slug"]}} for p in PRODUCTS],
    }
    if SITE["orari"]:
        d["openingHours"] = SITE["orari"]
    return d

def consent_html():
    if not (SITE["stat"] or SITE["mkt"]): return ""
    cats = ("s" if SITE["stat"] else "") + ("m" if SITE["mkt"] else "")
    cfg = json.dumps({"ga4": SITE["ga4"] if LIVE else "", "px": SITE["meta_pixel"] if SITE["mkt"] else "", "cats": cats})
    quali = " e ".join(x for x in (("statistici (Google Analytics), per capire come migliorare il sito" if SITE["stat"] else ""),
                                   ("di marketing (Meta), per mostrarti le nostre offerte su Facebook e Instagram" if SITE["mkt"] else "")) if x)
    mk = ('<label class="cb-cat"><input type="checkbox" name="mkt"><span><strong>Marketing</strong> Pixel di Meta: misura le visite arrivate dalle nostre campagne su Facebook e Instagram e ci permette di mostrarti i nostri annunci.</span></label>' if SITE["mkt"] else "")
    st = ('<label class="cb-cat"><input type="checkbox" name="stat"><span><strong>Statistiche</strong> Google Analytics 4: conta le visite e le pagine più lette, in forma aggregata.</span></label>' if SITE["stat"] else "")
    return f"""<div class="cb" id="cb" role="dialog" aria-modal="false" aria-labelledby="cb-t" hidden>
<button type="button" class="cb-x" data-cb="rifiuta" aria-label="Chiudi e rifiuta i cookie non necessari">×</button>
<p class="cb-t" id="cb-t">Il tuo consenso sui cookie</p>
<p class="cb-txt">Usiamo cookie tecnici, necessari al sito, e, solo se sei d'accordo, cookie {quali}. Puoi cambiare idea in qualsiasi momento dal link “Preferenze cookie” in fondo alla pagina. <a href="cookie-policy.html">Cookie policy</a></p>
<form class="cb-pref" hidden>
<label class="cb-cat"><input type="checkbox" checked disabled><span><strong>Tecnici</strong> Sempre attivi: servono a far funzionare il sito e a ricordare la tua scelta.</span></label>
{st}{mk}
</form>
<div class="cb-btns"><button type="button" class="btn btn-ghost" data-cb="rifiuta">Rifiuta</button><button type="button" class="btn btn-ghost" data-cb="personalizza">Personalizza</button><button type="button" class="btn btn-ghost" data-cb="salva" hidden>Salva le scelte</button><button type="button" class="btn btn-primary" data-cb="accetta">Accetta tutti</button></div>
</div>
<script>window.CV_CONSENT={cfg}</script>
"""

def layout(path, title, desc, body, crumbs=None, schema=None, active=None, noindex=False):
    canon = BASE_URL + "/" + ("" if path == "index.html" else path)
    lds = [localbusiness(), {"@context": "https://schema.org", "@type": "WebSite", "name": "Ceravolo Infissi", "alternateName": "Ceravolo Infissi Alpignano", "url": BASE_URL + "/"}] if path == "index.html" else []
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE_URL + "/"}]
        for i, (p, n) in enumerate(crumbs, start=2):
            items.append({"@type": "ListItem", "position": i, "name": n, "item": BASE_URL + "/" + p})
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if schema: lds.extend(schema if isinstance(schema, list) else [schema])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    def nav_li(p, n):
        cur = " aria-current=page" if (active or path) == p else ""
        if p != "prodotti.html":
            return f'<li><a href="{p}"{cur}>{n}</a></li>'
        sub = "".join(f'<li><a href="{x["slug"]}"{" aria-current=page" if path == x["slug"] else ""}>{esc(x["short"])}</a></li>' for x in PRODUCTS)
        chev = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
        return (f'<li class="has-sub"><a href="{p}"{cur}>{n}</a><button type="button" class="sub-btn" aria-expanded="false" aria-controls="sub-prodotti" aria-label="Mostra i prodotti">{chev}</button>'
                f'<ul class="sub" id="sub-prodotti"><li><a href="prodotti.html">Tutti i prodotti</a></li>{sub}</ul></li>')
    nav = "".join(nav_li(p, n) for p, n in NAV)
    orari = f'<li>{esc(SITE["orari"])}</li>' if SITE["orari"] else '<li>Sopralluoghi su appuntamento</li>'
    prod_links = "".join(f'<li><a href="{p["slug"]}">{esc(p["short"])}</a></li>' for p in PRODUCTS)
    zone_links = "".join(f'<li><a href="{z["slug"]}">{esc(z["name"])}</a></li>' for z in ZONES)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    gsc_meta = f'<meta name="google-site-verification" content="{esc(SITE["gsc"])}">' if SITE.get("gsc") else ""
    consent = consent_html()
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
{'<meta name="claude:search" content="Anteprima del sito multipagina di Ceravolo Infissi, produttore di serramenti su misura ad Alpignano (Torino). Design scuro con accenti oro, home con recensioni Google e modulo di richiesta sopralluogo, pagine prodotto, pagine per comune, blog con guida al bonus infissi, contatti e pagine legali.">' if (path == "index.html" and not LIVE) else ''}
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="{SITE['name']}"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}">
<meta name="theme-color" content="#000000">{gsc_meta}
<meta name="geo.region" content="IT-TO"><meta name="geo.placename" content="Alpignano, Torino">
<meta property="og:image" content="{BASE_URL}/assets/og/{OGIMG.get(path, 'finestra-ad-arco-alluminio-torino')}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="assets/icons/icon-192.png"><link rel="icon" type="image/png" sizes="32x32" href="assets/icons/favicon-32.png"><link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png">
<link rel="stylesheet" href="assets/style.css?v={ASSET_V['css']}">
{ld_html}
</head>
<body>
<a class="skip" href="#contenuto">Vai al contenuto</a>
<header class="site"><div class="wrap">
<a class="logo" href="index.html" aria-label="Ceravolo Infissi, torna alla home">{LOGO}</a>
<nav class="main" id="menu-principale" aria-label="Menu principale"><ul>{nav}</ul></nav>
<div class="h-act"><a class="btn btn-primary btn-sm hide-m" href="contatti.html#sopralluogo">Richiedi sopralluogo gratuito</a>
<a class="h-ico h-tel" href="{TEL_LINK}" aria-label="Chiama {SITE['tel']}">{TELI}</a>
<a class="h-ico h-wa" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp al {SITE['wa']}">{WAI()}</a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu-principale" aria-label="Apri il menu"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span></button></div>
</div></header>
<main id="contenuto">
{body}
</main>
<footer class="site"><div class="wrap">
<div class="fgrid">
<div><h3>Ceravolo Infissi</h3>
<p>Produciamo e installiamo infissi e serramenti su misura nella nostra officina di Alpignano dal 1994. Nessun intermediario: chi costruisce il tuo serramento è anche chi lo installa e chi ti assiste negli anni.</p>
<ul><li>{SITE['street']}, {SITE['cap']} {SITE['city']} ({SITE['prov']})</li>
<li><a href="{TEL_LINK}">{TELI} {SITE['tel']}</a></li>
<li><a href="{WA_LINK}" target="_blank" rel="noopener" aria-label="WhatsApp {SITE['wa']}">{WAI()} {SITE['wa']}</a></li>
<li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>{orari}</ul></div>
<div class="fcol"><h3><button type="button" class="ftog" aria-expanded="false">Prodotti</button></h3><ul>{prod_links}</ul></div>
<div class="fcol"><h3><button type="button" class="ftog" aria-expanded="false">Zone servite</button></h3><ul>{zone_links}<li><a href="zone-servite.html">Tutte le zone</a></li></ul></div>
<div class="fcol"><h3><button type="button" class="ftog" aria-expanded="false">Azienda</button></h3><ul><li><a href="chi-siamo.html">Chi siamo</a></li><li><a href="produzione-infissi-torino.html">Produzione diretta</a></li>{'<li><a href="serramenti-architetti-geometri-torino.html">Imprese e professionisti</a></li>' if ARCH else ''}<li><a href="assistenza.html">Assistenza tecnica</a></li><li><a href="riparazione-infissi-torino.html">Riparazione infissi</a></li><li><a href="sostituzione-serratura-porta-blindata-torino.html">Cambio serratura blindata</a></li><li><a href="lavori-realizzati.html">Lavori realizzati</a></li><li><a href="blog.html">Blog</a></li><li><a href="contatti.html">Contatti</a></li>
<li><a href="{SITE['gbp']}" target="_blank" rel="noopener">★ Le nostre recensioni su Google</a></li>
<li><a href="{SITE['fb']}" target="_blank" rel="noopener">Facebook</a> · <a href="{SITE['ig']}" target="_blank" rel="noopener">Instagram</a></li></ul></div>
</div>
<div class="legal"><span>© {datetime.date.today().year} {SITE['legal']} · {SITE['street']}, {SITE['cap']} {SITE['city']} ({SITE['prov']}) · P.IVA {SITE['piva']} · REA {SITE['rea']} · Tutti i diritti riservati</span>
<nav class="legal-links" aria-label="Informazioni legali"><a href="privacy.html">Privacy policy</a><a href="cookie-policy.html">Cookie policy</a><a href="note-legali.html">Note legali</a><a href="privacy.html#diritti">I tuoi diritti (GDPR)</a>{'<button type="button" class="link-btn" data-cookie-prefs>Preferenze cookie</button>' if (SITE['stat'] or SITE['mkt']) else ''}</nav></div>
</div></footer>
<div class="mbar"><a class="btn btn-primary" href="contatti.html#sopralluogo">{CALI}<span>Richiedi sopralluogo gratuito <strong>oggi stesso!</strong></span></a></div>
<div class="wa-pop" id="wa-pop" hidden><button type="button" class="wa-x" aria-label="Chiudi">×</button>
<a href="{WA_LINK}?text=Buongiorno%2C%20vorrei%20informazioni%20per%20un%20preventivo." target="_blank" rel="noopener"><span class="wa-head">{WAI('wa-ico')}<strong>Ceravolo Infissi</strong></span><span class="wa-msg">Ciao! 👋 Vuoi un preventivo o un sopralluogo gratuito? Scrivici qui, ti rispondiamo noi.</span><span class="wa-cta">Apri la chat</span></a></div>
<a class="wa-float" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp">{WA_SVG}<span class="wa-badge">1</span></a>
{consent}<script src="assets/main.js?v={ASSET_V['js']}" defer></script>
</body>
</html>"""

# ------------------------------------------------------------------ BLOCCHI COMUNI
WA_FOTO = "https://wa.me/39" + SITE["wa"].replace(" ", "") + "?text=" + __import__("urllib.parse").parse.quote("Ciao, vi mando alcune foto delle finestre per una prima stima. Comune: ")

def lead_form(title="Richiedi il sopralluogo gratuito oggi stesso", comune=None):
    opts = "".join(f'<option{" selected" if c == comune else ""}>{c}</option>' for c in COMUNI + AREE_PIEMONTE) + "<option>Altro comune della provincia</option><option>Altra zona del Piemonte</option>"
    interventi = ["Sostituzione finestre", "Porta blindata", "Porte interne", "Pergola bioclimatica", "Tende da sole / zanzariere", "Persiane / scuri / avvolgibili", "Riparazione / assistenza infissi", "Altro"]
    io = "".join(f"<option>{i}</option>" for i in interventi)
    return f"""<form class="lead" novalidate>
<h2 style="font-size:1.3rem">{title}</h2>
<p style="font-size:.95rem;color:var(--muted)">Veniamo noi a casa tua, prendiamo le misure e ti diamo un preventivo chiaro. Senza impegno.</p>
<div class="foto-wa"><p><strong>Più veloce:</strong> mandaci 2 foto delle finestre e le misure indicative su WhatsApp. Ti rispondiamo con una prima stima.</p>
<a class="btn btn-wa" href="{WA_FOTO}" target="_blank" rel="noopener">{WAI()} Invia le foto</a></div>
<p class="or"><span>oppure compila il modulo</span></p>
<div class="two"><div class="row"><label for="f-nome">Nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
<div class="row"><label for="f-tel">Telefono</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel" required></div></div>
<div class="two"><div class="row"><label for="f-com">Comune</label><select id="f-com" name="comune" required>{opts}</select></div>
<div class="row"><label for="f-int">Intervento</label><select id="f-int" name="intervento">{io}</select></div></div>
<div class="row"><label for="f-msg">Note (facoltativo)</label><textarea id="f-msg" name="messaggio" rows="3" placeholder="Es. 6 finestre in un appartamento anni '70, piano terzo"></textarea></div>
<div class="row privacy"><input type="checkbox" id="f-pr" required><label for="f-pr" style="font-weight:400">Ho letto l'<a href="privacy.html">informativa privacy</a>.</label></div>
<button class="btn btn-wa" type="submit">{WAI()} Invia la richiesta</button>
<p class="alt">Preferisci l'email? <a href="#" data-mail>Invia via email</a> · oppure chiama il <a href="{TEL_LINK}">{SITE['tel']}</a></p>
</form>"""

def cta_band(h="Richiedi il tuo sopralluogo gratuito oggi stesso!", p="Ceravolo Infissi offre soluzioni personalizzate per ogni tipo di serramento, con un servizio attento e professionale dal 1994. Sopralluogo e preventivo dettagliato senza impegno."):
    return f"""<section class="cta-final"><div class="wrap">
<h2>{h}</h2><p>{p}</p>
<a class="btn btn-primary" href="contatti.html#sopralluogo">{CALI} Richiedi sopralluogo</a>
</div></section>"""

def cta_box(h="Richiedi il tuo sopralluogo gratuito oggi stesso!", p="Veniamo a casa tua, prendiamo le misure e ti consigliamo la soluzione migliore. Senza impegno."):
    return f"""<section class="cta-sec"><div class="wrap"><div class="cta-box">
<h2>{h}</h2><p>{p}</p>
<div class="ctas"><a class="btn btn-primary" href="contatti.html#sopralluogo">{CALI} Richiedi sopralluogo</a><a class="btn btn-wa btn-round" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp">{WAI('wa-ico lg')}</a></div>
</div></div></section>"""

STEPS = """<div class="steps">
<div class="step"><h3>Sopralluogo gratuito</h3><p>Veniamo a casa tua, valutiamo le aperture, l'esposizione e i problemi da risolvere, e prendiamo le misure.</p></div>
<div class="step"><h3>Preventivo chiaro</h3><p>Ricevi un preventivo dettagliato voce per voce, con materiali, vetri, accessori e smaltimento dei vecchi infissi.</p></div>
<div class="step"><h3>Produzione ad Alpignano</h3><p>Il tuo serramento viene realizzato su misura nella nostra officina, senza passare da fornitori esterni.</p></div>
<div class="step"><h3>Posa e assistenza</h3><p>Lo installa chi lo ha costruito. E se in futuro serve una regolazione o un intervento, ci chiami e veniamo noi.</p></div>
</div>"""

def zones_list():
    return '<ul class="zones">' + "".join(f'<li><a href="{z["slug"]}">{esc(z["name"])}</a></li>' for z in ZONES) + '<li><a href="zone-servite.html">Torino e provincia</a></li></ul>'

# Recensioni Google reali, riportate parola per parola (… = parte non riportata)
REVIEWS = {
    "simone": dict(n="Simone S.", t="Serramenti in alluminio e tenda da sole top! Servizio eccellente di Giuseppe e Dino, affidabili e del settore", tag="Alluminio e tenda da sole"),
    "antonio": dict(n="Antonio R.", t="Consigliati da un collega, si sono confermati gentili, del mestiere e puntuali. Infissi in alluminio minimale stupendi. Onesti", tag="Infissi in alluminio"),
    "alex": dict(n="Alex F.", t="Lavoro pulito e ben eseguito. Serramenti in legno-alluminio di ottima qualità. Consiglio!", tag="Serramenti in legno-alluminio"),
}
STARS = '<span class="stars" aria-label="5 stelle su 5">★★★★★</span>'

def gbadge(extra=""):
    """Badge cliccabile: voto e numero di recensioni, porta alla scheda Google."""
    return (f'<a class="gbadge{extra}" href="{SITE["gbp"]}" target="_blank" rel="noopener" aria-label="Voto {SITE["gbp_voto"]} su 5 con {SITE["gbp_n"]} recensioni su Google: leggile sulla nostra scheda">'
            f'<strong>{SITE["gbp_voto"]}</strong>{STARS}<span><b>Google</b> · {SITE["gbp_n"]} recensioni</span></a>')

def reviews_block(keys, titolo="Cosa dicono i nostri clienti"):
    cards = "".join(f"""<figure class="rev">{STARS}<blockquote>“{esc(REVIEWS[k]['t'])}”</blockquote>
<figcaption><span class="rev-av" aria-hidden="true">{REVIEWS[k]['n'][0]}</span><span><strong>{esc(REVIEWS[k]['n'])}</strong><small>Recensione Google · {esc(REVIEWS[k]['tag'])}</small></span></figcaption></figure>""" for k in keys)
    g = "g3" if len(keys) >= 3 else "g2"
    return f"""<div class="rev-head"><div><h2>{titolo}</h2>
{gbadge()}</div>
<a class="btn btn-outline" href="{SITE['gbp']}" target="_blank" rel="noopener">Leggi tutte le recensioni</a></div>
<div class="grid {g} rev-grid">{cards}</div>"""

def faq_html(faqs):
    return "".join(f"<details><summary>{esc(q)}</summary><div><p>{a}</p></div></details>" for q, a in faqs)

def faq_schema(faqs):
    import re
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]}

def page_hero(h1, p, crumbs):
    c = '<a href="index.html">Home</a>' + "".join(f' › <a href="{u}">{esc(n)}</a>' for u, n in crumbs[:-1]) + f" › {esc(crumbs[-1][1])}"
    return f'<section class="page-hero"><div class="wrap"><div class="crumbs">{c}</div><h1>{h1}</h1><p>{p}</p></div></section>'

# ------------------------------------------------------------------ PRODOTTI
PRODUCTS.extend([
 dict(slug="infissi-alluminio-torino.html", short="Infissi in alluminio", rev=["simone", "antonio"], img2=TELAI_BLU, img=("scorrevole-alluminio-antracite-terrazzo","Scorrevole parallelo in alluminio bicolore antracite installato su terrazzo a Caselette"), photo="Foto reale: finestra in alluminio installata",
  title="Infissi e serramenti in alluminio a Torino su misura | Ceravolo",
  desc="Infissi in alluminio a taglio termico, anche minimali, prodotti su misura ad Alpignano e installati a Torino e provincia. Sopralluogo e preventivo gratuiti, assistenza diretta.",
  h1="Infissi in alluminio a Torino, prodotti su misura nella nostra officina",
  lead="Robusti, sottili e senza manutenzione: realizziamo infissi in alluminio a taglio termico ad Alpignano e li installiamo in tutta la provincia di Torino, senza intermediari.",
  intro="<p>L'alluminio è il materiale che consigliamo più spesso a chi vuole serramenti che durano decenni senza pensieri. Non si deforma, non teme umidità e sbalzi di temperatura e permette profili sottili, quindi <strong>più luce a parità di finestra</strong>.</p><p>Con il <strong>taglio termico</strong>, cioè una barriera isolante dentro il profilo, l'alluminio di oggi isola molto bene: insieme al vetrocamera giusto riduce dispersioni, spifferi e condensa. In fase di preventivo ti indichiamo i valori di isolamento del serramento proposto, così puoi confrontare le offerte in modo serio.</p><h2 style=\"font-size:1.35rem;margin-top:1.2em\">Infissi minimali in alluminio</h2><p>Per chi cerca un design essenziale realizziamo anche <strong>infissi minimali in alluminio</strong>: profili ridotti al minimo, telai sottilissimi e grandi superfici vetrate che lasciano entrare tutta la luce possibile. Sono la soluzione preferita da architetti e progettisti per case moderne, vetrate a tutta altezza e affacci sul giardino o sul terrazzo. Sei un architetto o un geometra? Trovi le <a href=\"serramenti-architetti-geometri-torino.html\">schede tecniche per progettisti</a> nell'area a te dedicata.</p>",
  pros=["Manutenzione praticamente nulla: non va verniciato e non si deforma","Profili sottili e grandi vetrate, ideali per case moderne e portefinestre","Disponibili anche infissi minimali, con profili ridotti al minimo","Ampia scelta di colori e finiture, anche effetto legno","Ottima resistenza a vento, pioggia e smog della città","Prodotti su misura ad Alpignano e installati dal nostro personale"],
  forwho="Appartamenti in città che vogliono eliminare spifferi e rumore, ville e case indipendenti con grandi aperture, chi vuole un serramento che non richiede manutenzione.",
  faqs=[("Quanto costano gli infissi in alluminio a Torino?","Il prezzo dipende da misure, tipo di apertura, vetro e accessori: per questo non diamo listini generici. Dopo il sopralluogo gratuito ricevi un preventivo dettagliato voce per voce. Essendo produttori diretti, non paghi il ricarico di un rivenditore."),
        ("L'alluminio isola come il PVC?","Un serramento in alluminio a taglio termico, con il vetrocamera adatto e una posa corretta, raggiunge un isolamento molto buono. Nel preventivo ti indichiamo la trasmittanza (Uw) del serramento proposto."),
        ("Realizzate infissi minimali in alluminio?","Sì. Oltre ai serramenti in alluminio tradizionali produciamo infissi minimali, con profili molto sottili e la massima superficie vetrata. Sono ideali per case moderne e grandi aperture: al sopralluogo ti mostriamo le soluzioni più adatte al tuo progetto."),
        ("Fate anche alluminio effetto legno?","Sì, sono disponibili finiture che riproducono il legno, utili quando vuoi un aspetto caldo con una manutenzione praticamente nulla. Il legno vero, con le vernici di oggi, richiede molta meno manutenzione rispetto al passato, ma dopo qualche anno va comunque ritrattato."),
        ("Posso accedere a detrazioni fiscali?","Sì: nel 2026 la sostituzione degli infissi si detrae al 50% sull'abitazione principale e al 36% sulle altre case. Ti diamo tutta la documentazione tecnica. Trovi i dettagli nella nostra <a href=\"bonus-infissi-2027-torino.html\">guida al bonus infissi 2027</a>.")]),
 dict(slug="infissi-legno-alluminio-torino.html", rev=["alex"], short="Infissi in legno-alluminio", img2=("campione-profilo-legno-alluminio-laboratorio-alpignano","Sezione di un profilo in legno-alluminio: legno all'interno, alluminio all'esterno"), img=("portafinestra-legno-alluminio-moncalieri","Portafinestra in legno-alluminio installata a Moncalieri"), photo="Foto reale: infisso legno-alluminio, vista interna",
  title="Infissi e serramenti in legno-alluminio a Torino | Ceravolo",
  desc="Infissi in legno-alluminio su misura per ville e case a Torino e provincia: il calore del legno dentro, la resistenza dell'alluminio fuori. Sopralluogo gratuito.",
  h1="Infissi in legno-alluminio a Torino: il legno dentro casa, l'alluminio fuori",
  lead="La scelta di chi ama il legno e vuole ridurre al minimo la manutenzione: all'interno l'estetica calda del legno, all'esterno un rivestimento in alluminio che protegge dalle intemperie.",
  intro="<p>Il legno-alluminio unisce il meglio dei due materiali. Il legno, all'interno, isola bene e dà alla casa un aspetto caldo e di pregio. L'alluminio, all'esterno, fa da scudo contro sole, pioggia e gelo, così il legno resta protetto e <strong>non servono i ritocchi periodici</strong> che il legno richiede all'esterno.</p><p>È la soluzione che consigliamo spesso per <strong>ville, case indipendenti e cascine ristrutturate</strong> della provincia di Torino, dove il serramento deve essere bello e durare a lungo.</p>",
  pros=["Estetica del legno vero all'interno, in diverse essenze e tinte","Esterno in alluminio: nessuna verniciatura da rifare","Ottimo isolamento termico e acustico","Adatto sia a case moderne che a edifici tradizionali","Realizzato su misura, anche per aperture grandi o fuori standard"],
  forwho="Chi ristruttura una villa o una casa indipendente, chi ha già serramenti in legno e vuole mantenerne l'aspetto, chi cerca un prodotto di fascia alta che duri nel tempo.",
  faqs=[("Il legno-alluminio richiede manutenzione?","All'esterno no: l'alluminio protegge il legno dagli agenti atmosferici. All'interno basta la normale pulizia."),
        ("Meglio legno-alluminio o legno puro?","Il legno puro, con le vernici moderne, richiede molta meno manutenzione di un tempo, ma all'esterno dopo qualche anno va ritrattato. Il legno-alluminio mantiene l'estetica interna del legno eliminando quasi del tutto la manutenzione: per questo, nella maggior parte dei casi, è la scelta più conveniente nel tempo."),
        ("Quanto costa rispetto all'alluminio?","In genere il legno-alluminio è una soluzione di fascia più alta. Dopo il sopralluogo ti prepariamo un preventivo che confronta le due opzioni sulle tue finestre, così decidi con i numeri davanti.")]),
 dict(slug="infissi-pvc-torino.html", short="Infissi in PVC", img=("finestra-pvc-bianca-su-misura","Finestra in PVC bianca a due ante con anta aperta"), img2=None, photo="Foto reale: finestra in PVC bianca installata",
  title="Infissi e serramenti in PVC a Torino su misura | Ceravolo",
  desc="Infissi in PVC su misura a Torino e provincia: ottimo isolamento, nessuna verniciatura e prezzo accessibile. Posa del nostro personale, sopralluogo gratuito.",
  h1="Infissi in PVC a Torino: isolamento e convenienza, su misura",
  lead="Il PVC unisce ottimo isolamento termico e acustico, facilità di pulizia e un prezzo accessibile. Lo realizziamo su misura e lo installiamo con il nostro personale a Torino e provincia.",
  intro="<p>Gli infissi in PVC sono tra i più scelti perché uniscono <strong>ottimo isolamento termico e acustico e un prezzo accessibile</strong>. Sono ideali per appartamenti, case e mansarde in cui si vogliono eliminare gli spifferi, ridurre il rumore e abbassare i consumi.</p><p>I profili in PVC di oggi sono stabili e durevoli, non vanno verniciati e si puliscono con un panno. Durante il sopralluogo ti aiutiamo a scegliere profilo, vetro e finitura più adatti alle tue finestre e all'esposizione della casa.</p>",
  pros=["Ottimo isolamento termico e acustico","Ottimo rapporto qualità-prezzo","Facile da pulire, non richiede verniciature","Indicato per appartamenti, case e mansarde","Realizzato su misura e installato dal nostro personale"],
  forwho="Appartamenti in condominio, case e mansarde in cui si vuole migliorare l'isolamento con un ottimo rapporto qualità-prezzo.",
  faqs=[("Meglio PVC o alluminio?","Sono due ottime scelte. Il PVC offre un isolamento eccellente a un prezzo più accessibile; l'alluminio permette profili più sottili ed è indicato soprattutto per vetrate molto grandi. Al sopralluogo ti mostriamo le differenze sulle tue finestre e scegli tu."),
        ("Il PVC dura nel tempo?","Sì: i profili in PVC di qualità sono stabili, resistono a umidità e agenti atmosferici e non richiedono verniciature. Per mantenerli basta la normale pulizia."),
        ("Quanto si risparmia in bolletta cambiando le finestre?","Gli infissi incidono in modo importante sulla dispersione di calore di una casa. Il risparmio reale dipende da com'erano le vecchie finestre, dall'esposizione e dall'impianto: al sopralluogo ti diamo una valutazione concreta.")]),
 dict(slug="infissi-legno-torino.html", short="Infissi in legno", img=("finestra-legno-rovere-su-misura","Finestra in legno di rovere a due ante con vista sul giardino"), img2=None, photo="Foto reale: finestra in legno su edificio tradizionale",
  title="Infissi e serramenti in legno a Torino su misura | Ceravolo",
  desc="Infissi in legno su misura a Torino e provincia, anche per case d'epoca e centri storici. Produzione artigianale ad Alpignano, posa e assistenza diretta.",
  h1="Infissi in legno a Torino, per chi vuole il fascino del materiale naturale",
  lead="Il legno resta il materiale più caldo ed elegante. Lo consigliamo soprattutto per case d'epoca, centri storici ed edifici dove l'aspetto tradizionale è importante.",
  intro="<p>Un serramento in legno ben costruito isola in modo naturale ed è il più adatto quando bisogna rispettare l'aspetto originale di un edificio, come nei <strong>centri storici o nelle case tradizionali</strong> della provincia di Torino.</p><p>Rispetto al passato, le vernici e gli impregnanti di nuova generazione proteggono il legno molto più a lungo, quindi la manutenzione è molto meno frequente. Dopo qualche anno, le parti più esposte a sole e pioggia vanno comunque controllate e ritrattate. Se preferisci non pensarci affatto, valuta il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>, che all'interno ha lo stesso aspetto.</p>",
  pros=["Aspetto caldo e naturale, in diverse essenze e tinte","Isolamento naturale","Ideale per edifici storici e contesti con vincoli estetici","Lavorazione artigianale su misura"],
  forwho="Case d'epoca, edifici in centro storico, cascine e case di campagna, chi vuole un serramento tradizionale.",
  faqs=[("Ogni quanto va fatta la manutenzione del legno?","Molto meno spesso di un tempo, grazie alle vernici di nuova generazione. Dipende da esposizione e finitura: dopo qualche anno le parti più esposte a sole e pioggia vanno controllate e ritrattate. Ti diamo indicazioni precise in base alla tua casa."),
        ("In centro storico posso mettere finestre in alluminio?","Dipende dai regolamenti del Comune e da eventuali vincoli sull'edificio. In molti casi è richiesto di mantenere forme, colori o materiali tradizionali: lo verifichiamo insieme prima del preventivo.")]),
 dict(slug="porte-blindate-torino.html", short="Porte blindate", img2=None, img=("porta-blindata-noce-ingresso","Porta blindata con pannello effetto noce e maniglione verticale"), photo="Foto reale: porta blindata installata, vista esterna",
  title="Porte blindate a Torino | Sicurezza e design su misura",
  desc="Porte blindate su misura a Torino e provincia: sicurezza per la tua casa con finiture personalizzate. Sopralluogo gratuito, posa e assistenza da Ceravolo Infissi.",
  h1="Porte blindate a Torino: più sicurezza, senza rinunciare all'estetica",
  lead="La porta d'ingresso è il primo punto da proteggere. Installiamo porte blindate scegliendo insieme a te livello di sicurezza, isolamento e finiture.",
  intro="<p>Una porta blindata non è tutta uguale: cambiano struttura, serratura, classe di resistenza all'effrazione, isolamento termico e acustico. Durante il sopralluogo valutiamo il tuo ingresso (appartamento, villa, accesso da giardino) e ti proponiamo la soluzione adatta.</p><p>I pannelli di rivestimento si possono abbinare allo stile della casa e, all'esterno, al portone condominiale o alla facciata.</p><p>Hai già una porta blindata? Ci occupiamo anche della <a href=\"sostituzione-serratura-porta-blindata-torino.html\">sostituzione della serratura e del cilindro europeo</a>, anche su porte non nostre.</p>",
  pros=["Diverse classi di sicurezza in base alle esigenze","Serrature di qualità e possibilità di cilindri ad alta sicurezza","Pannelli personalizzabili, interni ed esterni","Buon isolamento termico e acustico dell'ingresso","Installazione e assistenza diretta"],
  forwho="Appartamenti in condominio, ville e case indipendenti, chi vuole sostituire una vecchia porta blindata o aumentare la sicurezza dell'ingresso.",
  faqs=[("Cosa significano le classi di sicurezza delle porte blindate?","Indicano quanto la porta resiste ai tentativi di effrazione secondo prove normate: più alta è la classe, maggiore la resistenza. Per un appartamento in condominio e per una villa isolata le esigenze sono diverse: te le spieghiamo al sopralluogo."),
        ("Si può cambiare solo il pannello o la serratura?","In molti casi sì. Valutiamo la porta esistente e ti diciamo se conviene intervenire o sostituirla.")]),
 dict(slug="porte-interne-torino.html", short="Porte interne", img2=("pareti-vetrate-alluminio-uffici-orbassano","Pareti vetrate e porta in alluminio per uffici a Orbassano"), img=("porta-interna-alluminio-vetro-uffici-orbassano","Porta interna in alluminio e vetro satinato per uffici a Orbassano"), photo="Foto reale: porta interna installata in abitazione",
  title="Porte interne a Torino | Su misura, materiali e finiture",
  desc="Porte interne a Torino e provincia in diversi materiali e finiture: battenti, scorrevoli e filomuro. Sopralluogo, fornitura e posa da Ceravolo Infissi.",
  h1="Porte interne a Torino per ogni stile di casa",
  lead="Battenti, scorrevoli, a scomparsa o filomuro: ti aiutiamo a scegliere porte interne coerenti con i tuoi serramenti e con l'arredo, e le installiamo noi.",
  intro="<p>Quando si ristruttura, le porte interne completano il lavoro fatto sulle finestre. Ti proponiamo modelli in diversi materiali e finiture, con aperture adatte agli spazi di ogni stanza.</p><p>Un unico interlocutore per finestre e porte significa misure coordinate, tempi più semplici da gestire e un solo riferimento per l'assistenza.</p>",
  pros=["Ampia scelta di materiali, colori e maniglie","Aperture a battente, scorrevoli, a scomparsa e filomuro","Abbinamento con serramenti e arredo","Posa pulita e precisa"],
  forwho="Chi ristruttura casa o un appartamento, chi vuole rinnovare le porte senza lavori invasivi.",
  faqs=[("Si possono sostituire le porte senza rompere i muri?","In molti casi sì, a seconda del telaio esistente. Lo valutiamo al sopralluogo."),
        ("Fate anche porte scorrevoli a scomparsa?","Sì. Sono utili per guadagnare spazio, ma richiedono un controtelaio nel muro: ti spieghiamo cosa comporta nel tuo caso.")]),
 dict(slug="pergole-bioclimatiche-torino.html", short="Pergole bioclimatiche", img2=None,
  img=("pergola-bioclimatica-alluminio-lamelle-orientabili","Pergola bioclimatica in alluminio con lamelle orientabili su patio"),
  title="Pergole bioclimatiche a Torino | Su misura – Ceravolo Infissi",
  desc="Pergole bioclimatiche in alluminio con lamelle orientabili a Torino e provincia: progetto su misura, posa e assistenza dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Pergole bioclimatiche su misura a Torino e provincia",
  lead="Una struttura in alluminio con lamelle orientabili per vivere terrazzo e giardino quasi tutto l'anno: ombra, aria e riparo dalla pioggia quando servono.",
  intro="<p>La <strong>pergola bioclimatica</strong> ha una copertura a lamelle orientabili: le apri per far entrare luce e aria, le inclini per fare ombra, le chiudi per ripararti dalla pioggia. È una struttura stabile in alluminio, pensata per durare e per non richiedere manutenzione.</p><p>La progettiamo sulle misure del tuo spazio, che sia il patio di una villa, il giardino di una casa indipendente o un terrazzo, e la coordiniamo con i tuoi <a href=\"infissi-alluminio-torino.html\">serramenti</a>. A seconda dell'esposizione può essere completata con chiusure laterali, come <a href=\"tende-da-sole-torino.html\">tende</a> o vetrate.</p>",
  pros=["Lamelle orientabili per regolare luce e ventilazione","Riparo dalla pioggia con le lamelle chiuse","Struttura in alluminio senza manutenzione","Progetto su misura per patio, giardino o terrazzo","Progetto, posa e assistenza dallo stesso fornitore"],
  forwho="Ville e case con giardino o patio, terrazzi ampi, chi vuole usare lo spazio esterno per più mesi all'anno.",
  faqs=[("Serve un permesso per installare una pergola bioclimatica?","Dipende dal tipo di struttura e dai regolamenti del tuo Comune. Prima di procedere verifichiamo con te cosa è richiesto."),
        ("Pergola bioclimatica o tenda da sole?","La tenda è più economica e protegge dal sole; la pergola bioclimatica è una struttura stabile che regola luce e aria e ripara anche dalla pioggia. Al sopralluogo valutiamo lo spazio e l'uso che vuoi farne."),
        ("Si può usare anche quando piove?","Sì: con le lamelle chiuse la copertura ripara dalla pioggia. Per proteggersi anche dal vento laterale si possono aggiungere chiusure sui lati.")]),
 dict(slug="tende-da-sole-torino.html", short="Tende da sole", rev=["simone"], img2=None,
  img=("tenda-da-sole-collegno","Tenda da sole installata da Ceravolo Infissi a Collegno"),
  title="Tende da sole a Torino | Su misura con posa – Ceravolo Infissi",
  desc="Tende da sole su misura per balconi, terrazzi e giardini a Torino e provincia: scelta del modello, posa e assistenza dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Tende da sole su misura a Torino e provincia",
  lead="Ombra dove serve e case più fresche d'estate: scegliamo con te il modello giusto per il tuo balcone, terrazzo o giardino e lo installiamo noi.",
  intro="<p>Una <strong>tenda da sole</strong> ben scelta protegge dal caldo estivo, riduce il surriscaldamento degli ambienti interni e rende davvero vivibili balconi e terrazzi. In foto una tenda che abbiamo installato a Collegno.</p><p>Al sopralluogo valutiamo esposizione, spazio disponibile e punti di fissaggio, poi ti proponiamo il modello più adatto: tende a bracci per terrazzi, tende a caduta per balconi, soluzioni motorizzate se vuoi comandarle con un tasto. Per spazi più grandi, dove serve anche riparo dalla pioggia, valuta una <a href=\"pergole-bioclimatiche-torino.html\">pergola bioclimatica</a>.</p>",
  pros=["Modelli per balconi, terrazzi e giardini","Tessuti e colori coordinati alla facciata","Possibilità di motorizzazione","Misure e fissaggi studiati al sopralluogo","Posa e assistenza con il nostro personale"],
  forwho="Appartamenti con balconi esposti al sole, terrazzi, case con giardino, chi vuole ridurre il caldo in casa d'estate.",
  faqs=[("Si possono motorizzare?","Sì, possiamo proporre tende con motore e comando a distanza. Al sopralluogo valutiamo l'alimentazione elettrica disponibile."),
        ("In condominio posso montare qualsiasi tenda?","Spesso il regolamento di condominio stabilisce modello e colore delle tende. Verifichiamo insieme cosa è consentito prima del preventivo."),
        ("Chi interviene se la tenda ha un problema?","Noi, gli stessi che l'hanno installata: offriamo assistenza tecnica continua per regolazioni e riparazioni.")]),
 dict(slug="persiane-scuri-oscuranti-torino.html", short="Persiane, scuri e oscuranti", img2=None,
  img=("scuri-alluminio-effetto-legno-langhe","Scuri in alluminio effetto legno su una casa in pietra"),
  title="Persiane e scuri a Torino | Oscuranti su misura – Ceravolo",
  desc="Persiane, scuri e avvolgibili su misura a Torino e provincia: alluminio effetto legno senza manutenzione, coordinati ai serramenti. Produttore ad Alpignano, sopralluogo gratuito.",
  h1="Persiane, scuri e oscuranti su misura a Torino e provincia",
  lead="Oscurare, proteggere e completare la facciata: persiane, scuri e avvolgibili coordinati ai tuoi serramenti, senza verniciature periodiche.",
  intro="<p>Gli <strong>oscuranti</strong> fanno molto più che fare buio: proteggono le finestre dalle intemperie, aumentano la sicurezza e definiscono l'aspetto della casa. In foto gli <strong>scuri in alluminio effetto legno</strong> che abbiamo installato su una casa in pietra: l'aspetto è quello del legno tradizionale, ma senza carteggiare e verniciare.</p><p>Realizziamo persiane e scuri su misura e li coordiniamo con i <a href=\"infissi-alluminio-torino.html\">serramenti in alluminio</a> o in <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>. Possiamo sostituire solo gli oscuranti oppure rifarli insieme alle finestre.</p>",
  pros=["Persiane e scuri in alluminio effetto legno","Nessuna verniciatura periodica","Colori e finiture coordinati ai serramenti","Sostituzione anche senza cambiare le finestre","Produzione su misura nella nostra officina"],
  forwho="Case in pietra e cascine, ville, appartamenti con vecchie persiane in legno da sostituire, chi rifà facciata o serramenti.",
  faqs=[("Posso cambiare solo le persiane senza cambiare le finestre?","Sì. Al sopralluogo verifichiamo cardini, battute e misure e ti proponiamo oscuranti nuovi adatti alle finestre esistenti."),
        ("L'alluminio effetto legno sembra davvero legno?","Da vicino si riconosce, ma l'effetto è molto realistico e soprattutto non richiede la manutenzione del legno vero: niente carteggiature né verniciature."),
        ("Fate anche avvolgibili?","Sì, valutiamo anche avvolgibili e il recupero dei cassonetti, insieme o separatamente dai serramenti.")]),
 dict(slug="zanzariere-torino.html", short="Zanzariere", img=("zanzariera-rullo-finestra-pvc-giardino","Zanzariera a rullo su misura montata su una finestra con vista sul giardino"), img2=None,
  title="Zanzariere su misura a Torino | Posa e assistenza – Ceravolo",
  desc="Zanzariere su misura per finestre e portefinestre a Torino e provincia: a rullo, laterali o plissettate, scelte in base all'apertura. Posa e assistenza dal produttore di Alpignano.",
  h1="Zanzariere su misura per finestre e portefinestre a Torino",
  lead="Finestre aperte d'estate senza insetti in casa: zanzariere su misura, scelte in base al tipo di apertura e installate con cura.",
  intro="<p>Una <strong>zanzariera</strong> funziona bene solo se è fatta sulle misure esatte della finestra e scelta in base a come la usi ogni giorno. Al sopralluogo misuriamo ogni apertura e ti proponiamo il sistema più adatto: a rullo per le finestre, a scorrimento laterale o plissettate per le portefinestre, dove si passa spesso.</p><p>Se stai cambiando i serramenti, conviene progettare le zanzariere insieme alle nuove <a href=\"infissi-alluminio-torino.html\">finestre</a>: telai e colori restano coordinati e la posa è più pulita.</p>",
  pros=["Su misura per ogni finestra e portafinestra","Sistemi a rullo, laterali o plissettati","Colori coordinati ai serramenti","Posa con il nostro personale","Assistenza anche dopo l'installazione"],
  forwho="Chi vuole tenere le finestre aperte d'estate, case vicine a verde o corsi d'acqua, chi sostituisce i serramenti.",
  faqs=[("Quale zanzariera scegliere per la portafinestra?","Per le portefinestre consigliamo di solito modelli a scorrimento laterale o plissettati, comodi da attraversare. Al sopralluogo valutiamo spazio e abitudini."),
        ("Si possono installare su finestre esistenti?","Sì, nella maggior parte dei casi. Misuriamo l'apertura e verifichiamo lo spazio disponibile per il montaggio."),
        ("Chi interviene se una zanzariera si rompe?","Noi: offriamo assistenza tecnica continua anche su zanzariere e oscuranti.")]),
])

def product_page(p):
    crumbs = [("prodotti.html", "Prodotti"), (p["slug"], p["short"])]
    others = "".join(f'<li><a href="{o["slug"]}">{esc(o["short"])}</a></li>' for o in PRODUCTS if o is not p)
    imgs = ([p['img']] + ([p['img0']] if p.get('img0') else []) + ([p.get('img2', LAB2)] if p.get('img2', LAB2) else [])) if p.get('img') else [LAB_OP]
    resta_sotto = imgs[-1] if (p["slug"] == "infissi-legno-alluminio-torino.html" and len(imgs) > 1) else None   # il campione resta sotto anche da cellulare
    sopra = [x for x in imgs if x is not resta_sotto]
    col = '<div style="height:16px"></div>'.join((pic(x, 'r43') if x is resta_sotto else f'<div class="d-only">{pic(x, "r43")}</div>') for x in imgs)
    mob = '<div class="wrap m-only m-pics">' + "".join(pic(x, 'r43', eager=(i == 0), sizes="100vw") for i, x in enumerate(sopra)) + '</div>'
    body = page_hero(p["h1"], p["lead"], crumbs) + f"""
<section class="s">{mob}<div class="wrap split" style="align-items:start">
<div>{p['intro']}
<h2 style="font-size:1.35rem;margin-top:1.2em">Perché sceglierli</h2>
<ul class="check">{''.join(f'<li>{x}</li>' for x in p['pros'])}</ul>
<p><strong>Per chi sono indicati:</strong> {p['forwho']}</p>
<p class="btn-row"><a class="btn btn-primary" href="#sopralluogo">{CALI} Richiedi sopralluogo gratuito</a><a class="btn btn-wa" href="{WA_LINK}?text={quote('Ciao, vorrei informazioni su ' + p['short'][0].lower() + p['short'][1:] + '.')}" target="_blank" rel="noopener">{WAI()} Scrivici su WhatsApp</a></p>
</div>
<div>{col}</div>
</div></section>
{('<section class="s light rev-sec"><div class="wrap">' + reviews_block(p['rev'], "Chi li ha scelti dice") + '</div></section>') if p.get('rev') else ''}
<section class="s alt"><div class="wrap">
<div class="center intro"><span class="kicker">Come lavoriamo</span><h2>Dal sopralluogo alla posa, sempre con noi</h2></div>
{STEPS}
</div></section>
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Domande frequenti</h2>{faq_html(p['faqs'])}</div>
<div><div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form('Richiedi oggi stesso il sopralluogo gratuito per ' + p['short'][0].lower() + p['short'][1:])}</div>
</div>
</div></section>
<section class="s alt more-sec"><div class="wrap"><div class="more-grid">
<div><h2>Dove installiamo</h2><p>Lavoriamo a Torino, in tutta la provincia e in tutto il Piemonte, partendo dalla nostra officina di Alpignano.</p>{zones_list()}</div>
<div><h2>Altri prodotti</h2><ul class="prod-links">{others}</ul>
<h3 style="margin-top:28px">Servizi e guide</h3><ul class="prod-links"><li><a href="riparazione-infissi-torino.html">Riparazione infissi</a></li><li><a href="sostituzione-serratura-porta-blindata-torino.html">Cambio serratura blindata</a></li><li><a href="bonus-infissi-2027-torino.html">Bonus infissi 2027</a></li><li><a href="produttore-infissi-o-rivenditore.html">Produttore o rivenditore?</a></li><li><a href="serramenti-casa-indipendente-piemonte.html">Serramenti per case indipendenti</a></li><li><a href="serramenti-architetti-geometri-torino.html">Area professionisti</a></li></ul></div>
</div></div></section>"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": p["short"],
           "provider": {"@id": BASE_URL + "/#azienda"}, "url": BASE_URL + "/" + p["slug"],
           "areaServed": [{"@type": "City", "name": c} for c in COMUNI] + [{"@type": "AdministrativeArea", "name": a} for a in ["Città metropolitana di Torino"] + AREE_PIEMONTE]}
    return layout(p["slug"], p["title"], p["desc"], body, crumbs=crumbs, schema=[faq_schema(p["faqs"]), svc], active="prodotti.html")

# ------------------------------------------------------------------ ZONE
ZONES.extend([
 dict(slug="infissi-torino.html", name="Torino", img=("finestra-ad-arco-alluminio-torino","Finestra ad arco su misura installata a Torino"),
  title="Infissi Torino | Serramenti su misura dal produttore – Ceravolo",
  desc="Infissi e serramenti su misura a Torino: dalle case d'epoca del centro ai condomini di periferia, alla collina. Produttore diretto ad Alpignano, sopralluogo gratuito in tutti i quartieri.",
  h1="Infissi a Torino: serramenti su misura per ogni quartiere",
  lead="Dal centro storico alla collina, dai condomini di Pozzo Strada e Parella alle case di Borgo Po: produciamo ad Alpignano e installiamo in tutta Torino, senza intermediari.",
  text="<p>Torino ha un patrimonio edilizio molto vario, e ogni zona chiede un serramento diverso. Nei <strong>palazzi d'epoca</strong> di Centro, Crocetta e San Salvario contano estetica e rispetto delle facciate: spesso servono finestre ad arco, profili sottili o finiture effetto legno, e verifichiamo con te eventuali regole del regolamento edilizio o del condominio. Nei <strong>condomini costruiti tra gli anni '60 e '80</strong>, da Pozzo Strada a Parella, da Lucento alle Vallette, da Santa Rita a Mirafiori, il problema più comune sono spifferi, condensa e rumore del traffico. In <strong>collina</strong>, tra ville e case indipendenti, contano grandi aperture e durata nel tempo.</p><p>La nostra officina di Alpignano è a pochi minuti dalla zona ovest della città: per questo raggiungiamo Torino rapidamente sia per il sopralluogo sia per l'<a href=\"assistenza.html\">assistenza tecnica</a>. Scopri le soluzioni in <a href=\"infissi-alluminio-torino.html\">alluminio</a>, <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> e <a href=\"infissi-pvc-torino.html\">PVC</a>, e le <a href=\"porte-blindate-torino.html\">porte blindate</a>.</p><p>Non siamo rivenditori: per Torino i serramenti li costruiamo noi, nella nostra officina di Alpignano. Ecco come funziona la nostra <a href=\"produzione-infissi-torino.html\">produzione diretta di infissi</a>.</p>",
  focus=["Finestre su misura per palazzi d'epoca, anche ad arco","Sostituzione serramenti in condominio","Isolamento acustico per vie trafficate","Sopralluogo gratuito in tutti i quartieri di Torino"]),
 dict(slug="infissi-moncalieri.html", name="Moncalieri", img=("portafinestra-legno-alluminio-moncalieri-dopo","Portafinestra in legno-alluminio installata a Moncalieri, dopo i lavori"),
  title="Infissi Moncalieri | Serramenti in legno-alluminio e alluminio",
  desc="Infissi su misura a Moncalieri: serramenti in legno-alluminio, alluminio e PVC per appartamenti e case in collina. Produttore diretto, sopralluogo gratuito e assistenza.",
  h1="Infissi a Moncalieri: legno-alluminio e alluminio su misura",
  lead="A Moncalieri abbiamo installato portefinestre in legno-alluminio: bianche all'interno, calde e protette all'esterno. Lo stesso servizio lo portiamo in tutta la città.",
  text="<p>Moncalieri unisce quartieri residenziali con molti condomini e la <strong>collina</strong>, con ville e case indipendenti affacciate verso Torino. Per gli appartamenti lavoriamo soprattutto sulla sostituzione di finestre e portefinestre su balconi e terrazzi, puntando su isolamento termico e acustico. Per le case in collina proponiamo spesso il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>, che all'interno si abbina all'arredo e all'esterno non richiede manutenzione.</p><p>Nella foto: una portafinestra in legno-alluminio che abbiamo prodotto nella nostra officina e installato a Moncalieri. Nella pagina dei <a href=\"lavori-realizzati.html\">lavori realizzati</a> trovi anche il prima e dopo di questo intervento.</p>",
  focus=["Portefinestre in legno-alluminio","Serramenti per balconi e terrazzi","Case in collina e appartamenti","Abbinamento con tapparelle e oscuranti"]),
 dict(slug="infissi-orbassano.html", name="Orbassano", img=("vetrata-porta-alluminio-ingresso-uffici-orbassano","Vetrata e porta d'ingresso in alluminio per uffici a Orbassano"), more=[("sostituzione-vetri-facciata-continua-orbassano","Sostituzione dei vetri di una facciata continua a Orbassano con piattaforma aerea"),("pareti-vetrate-alluminio-uffici-orbassano","Pareti vetrate in alluminio per uffici a Orbassano"),("parete-vetrata-ufficio-orbassano","Parete vetrata interna in alluminio in un ufficio a Orbassano")],
  title="Infissi Orbassano | Serramenti e vetrate in alluminio su misura",
  desc="Infissi e vetrate in alluminio a Orbassano per case, negozi e uffici. Serramenti su misura dal produttore di Alpignano, sopralluogo gratuito e assistenza diretta.",
  h1="Infissi a Orbassano: serramenti per case, negozi e uffici",
  lead="A Orbassano lavoriamo sia per le famiglie sia per le attività: dalle finestre di casa alle vetrate d'ingresso in alluminio per uffici e locali commerciali.",
  text="<p>Oltre alle abitazioni, a Orbassano realizziamo <strong>vetrate e porte d'ingresso in alluminio</strong> per uffici, negozi e spazi commerciali: profili robusti, grandi superfici vetrate, maniglioni e predisposizione per citofoni e controllo accessi. Nelle foto, la vetrata d'ingresso di un complesso di uffici che abbiamo prodotto e installato, la sostituzione dei vetri di una facciata continua con piattaforma aerea e le pareti vetrate interne in alluminio che dividono gli spazi di lavoro.</p><p>Per le case, dalle villette ai condomini, proponiamo serramenti in <a href=\"infissi-alluminio-torino.html\">alluminio a taglio termico</a>, <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> e <a href=\"infissi-pvc-torino.html\">PVC</a>, sempre con sopralluogo gratuito e preventivo dettagliato.</p>",
  focus=["Vetrate e porte d'ingresso per uffici e negozi","Pareti vetrate interne e sostituzione vetri di facciate continue","Serramenti per villette e condomini","Alluminio a taglio termico","Assistenza diretta anche per le attività"]),
 dict(slug="infissi-druento-san-gillio.html", name="Druento e San Gillio", cities=["Druento","San Gillio"],
  title="Infissi Druento e San Gillio | Serramenti per case indipendenti",
  desc="Infissi su misura a Druento e San Gillio, ai confini con il Parco La Mandria: serramenti per case indipendenti e villette dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Infissi a Druento e San Gillio, a due passi dalla nostra officina",
  lead="Druento e San Gillio confinano con Alpignano: per noi sono comuni di casa, dove arriviamo in pochi minuti per sopralluoghi, posa e assistenza.",
  text="<p>Tra Druento, San Gillio e il <strong>Parco La Mandria</strong> prevalgono villette, case indipendenti e cascine ristrutturate: abitazioni con molte aperture, spesso esposte a umidità e sbalzi di temperatura. Qui consigliamo serramenti che isolino bene e non richiedano manutenzione, come il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> o l'<a href=\"infissi-alluminio-torino.html\">alluminio effetto legno</a>.</p><p>Per chi ha un giardino o un portico proponiamo anche <a href=\"pergole-bioclimatiche-torino.html\">pergole bioclimatiche</a>, <a href=\"tende-da-sole-torino.html\">tende da sole</a> e <a href=\"zanzariere-torino.html\">zanzariere</a>. E grazie alla vicinanza, l'assistenza è davvero rapida.</p>",
  focus=["Serramenti per villette e cascine","Isolamento contro umidità e freddo","Pergole, tende e zanzariere","Assistenza in pochi minuti"]),
 dict(slug="infissi-avigliana-val-susa.html", name="Avigliana e Val di Susa", img=("finestra-vasistas-alluminio-taglio-termico-avigliana","Finestre a vasistas in alluminio a taglio termico installate ad Avigliana"), cities=["Avigliana","Rosta","Buttigliera Alta","Sant'Ambrogio di Torino"],
  title="Infissi Avigliana e Val di Susa | Serramenti isolanti su misura",
  desc="Infissi su misura ad Avigliana, Rosta, Buttigliera Alta e bassa Val di Susa: serramenti isolanti contro vento e freddo dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Infissi ad Avigliana e in bassa Val di Susa: isolamento contro vento e freddo",
  lead="Da Rosta e Buttigliera Alta fino ad Avigliana e ai laghi: serramenti su misura pensati per un clima più ventoso e freddo di quello della città.",
  text="<p>Entrando in <strong>Val di Susa</strong> il clima cambia: inverni più rigidi e vento frequente mettono alla prova i serramenti. Per questo curiamo in modo particolare la <strong>tenuta all'aria</strong>, l'isolamento termico e una posa senza fessure, che evita spifferi e dispersioni.</p><p>Ad Avigliana e nei comuni vicini lavoriamo su case indipendenti, villette e baite ristrutturate, oltre che sugli appartamenti. Il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> e il <a href=\"infissi-legno-torino.html\">legno</a> si inseriscono bene nelle architetture tradizionali; l'<a href=\"infissi-alluminio-torino.html\">alluminio a taglio termico</a> è ideale per le case moderne.</p>",
  focus=["Serramenti con elevata tenuta all'aria","Soluzioni per case tradizionali e baite","Isolamento termico per inverni rigidi","Sopralluogo gratuito in bassa Valle"]),
])
ZONES.extend([
 dict(slug="infissi-alpignano.html", name="Alpignano", img=("finestra-anta-ribalta-alluminio-alpignano","Finestra in alluminio effetto legno ad anta ribalta installata ad Alpignano"),
  title="Infissi Alpignano | Produttore di serramenti dal 1994 – Ceravolo",
  desc="Ceravolo Infissi produce serramenti su misura ad Alpignano dal 1994: alluminio, legno-alluminio, PVC, porte blindate. Sopralluogo gratuito e assistenza a due passi da casa.",
  h1="Infissi ad Alpignano: la nostra officina è qui dal 1994",
  lead="Ad Alpignano non siamo un rivenditore di passaggio: qui abbiamo l'officina dove produciamo i serramenti che installiamo in tutta la provincia.",
  text="<p>Per chi abita ad Alpignano scegliere un produttore locale ha vantaggi molto concreti: sopralluoghi rapidi, tempi certi e, soprattutto, <strong>assistenza a pochi minuti da casa</strong>. Se in futuro una finestra va regolata o c'è un problema, non devi aspettare un tecnico che arriva da lontano.</p><p>Ad Alpignano lavoriamo su ogni tipo di abitazione: appartamenti, villette, case indipendenti verso la collina e la zona della Dora. Per le case indipendenti consigliamo spesso <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> o <a href=\"infissi-alluminio-torino.html\">alluminio a taglio termico</a>; per gli appartamenti valutiamo anche il <a href=\"infissi-pvc-torino.html\">PVC</a>.</p>",
  focus=["Officina di produzione in Via dei Ronchi 51/B","Sopralluogo gratuito anche in tempi brevi","Assistenza tecnica a pochi minuti da casa","Serramenti, porte blindate, pergole e oscuranti"]),
 dict(slug="infissi-rivoli.html", name="Rivoli", img=("finestra-alluminio-effetto-legno-rivoli","Finestra in alluminio effetto legno installata a Rivoli"),
  title="Infissi Rivoli | Serramenti su misura dal produttore – Ceravolo",
  desc="Infissi e serramenti su misura a Rivoli: alluminio, legno-alluminio, PVC e porte blindate dal produttore di Alpignano. Sopralluogo gratuito e assistenza diretta.",
  h1="Infissi a Rivoli: serramenti su misura direttamente dal produttore",
  lead="Rivoli è a pochi chilometri dalla nostra officina di Alpignano: sopralluogo gratuito, produzione su misura e assistenza tecnica senza attese.",
  text="<p>A Rivoli si trovano realtà molto diverse: il <strong>centro storico</strong> ai piedi del Castello, i quartieri di condomini costruiti tra gli anni '60 e '80 e le <strong>ville in collina</strong>. Ogni contesto chiede un serramento diverso.</p><p>Nei condomini il problema più comune sono spifferi, condensa e rumore della strada: qui un buon <a href=\"infissi-alluminio-torino.html\">alluminio a taglio termico</a> o un <a href=\"infissi-pvc-torino.html\">PVC</a> di qualità fanno la differenza. Nelle ville in collina, con grandi aperture ed esposizione al vento, il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> unisce estetica e durata. In centro storico verifichiamo con te eventuali regole su forme e colori prima del preventivo.</p>",
  focus=["Sostituzione finestre in appartamenti e condomini","Serramenti per ville e case in collina","Verifica dei vincoli in centro storico","Porte blindate e pergole bioclimatiche"]),
 dict(slug="infissi-collegno.html", name="Collegno", img=("tenda-da-sole-collegno","Tenda da sole installata a Collegno da Ceravolo Infissi"),
  title="Infissi Collegno | Sostituzione finestre e serramenti su misura",
  desc="Sostituzione infissi a Collegno: serramenti su misura in alluminio, PVC e legno-alluminio dal produttore di Alpignano. Sopralluogo gratuito e assistenza diretta.",
  h1="Infissi a Collegno: sostituzione finestre in appartamenti e case",
  lead="Molte case di Collegno hanno ancora i serramenti originali dei condomini anni '60 e '70. Cambiarli significa meno freddo, meno rumore e bollette più leggere.",
  text="<p>A Collegno lavoriamo soprattutto sulla <strong>sostituzione di finestre in appartamenti</strong>: vecchi telai in legno o alluminio senza taglio termico, vetri singoli, cassonetti che lasciano passare aria e rumore. Sono situazioni in cui un serramento nuovo cambia davvero il comfort di casa.</p><p>In condominio, prima di scegliere colore e tipologia, controlliamo con te il regolamento condominiale per rispettare l'aspetto della facciata. La posa viene fatta dal nostro personale, con attenzione a pulizia e tempi, perché sappiamo che si lavora in una casa abitata.</p><p>Non solo finestre: a Collegno installiamo anche <a href=\"tende-da-sole-torino.html\">tende da sole</a> per giardini, terrazzi e porticati. Nella foto, una tenda che abbiamo montato su un'abitazione al piano terra con giardino.</p><p>Leggi anche: <a href=\"infissi-pvc-torino.html\">quando conviene il PVC</a> e <a href=\"infissi-alluminio-torino.html\">infissi in alluminio</a>.</p>",
  focus=["Sostituzione finestre in condominio","Eliminazione di spifferi, condensa e rumore","Tende da sole per giardini e terrazzi","Posa pulita in casa abitata"]),
 dict(slug="infissi-grugliasco.html", name="Grugliasco", img=("portafinestra-alluminio-taglio-termico-grugliasco","Portafinestra in alluminio a taglio termico installata a Grugliasco"),
  title="Infissi Grugliasco | Serramenti su misura e porte blindate",
  desc="Infissi su misura a Grugliasco: finestre in alluminio, PVC e legno-alluminio, porte blindate e porte interne dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Infissi a Grugliasco: finestre, porte blindate e porte interne",
  lead="Ristrutturi casa a Grugliasco? Ti seguiamo su finestre, porta d'ingresso e porte interne con un unico interlocutore, dal sopralluogo all'assistenza.",
  text="<p>Grugliasco è una città molto abitata, a ridosso di Torino, con tanti appartamenti in condominio e diverse case indipendenti. Quando si ristruttura, spesso si cambiano insieme <strong>finestre, porta blindata e porte interne</strong>: avere un unico fornitore semplifica misure, tempi e assistenza.</p><p>Per chi vive vicino a strade trafficate, curiamo in modo particolare l'<strong>isolamento acustico</strong>: vetri adatti, guarnizioni e soprattutto una posa corretta, che è quello che spesso fa la differenza tra un serramento che isola e uno che non lo fa.</p><p>Scopri le nostre <a href=\"porte-blindate-torino.html\">porte blindate</a> e le <a href=\"porte-interne-torino.html\">porte interne</a>.</p>",
  focus=["Finestre, porta blindata e porte interne in un unico lavoro","Isolamento acustico per strade trafficate","Posa eseguita dal nostro personale","Un solo riferimento per l'assistenza"]),
 dict(slug="infissi-pianezza.html", name="Pianezza", img=("pino-ceravolo-installazione-infissi-pianezza","Giuseppe Ceravolo durante l'installazione di infissi in alluminio a Pianezza"),
  title="Infissi Pianezza | Serramenti per ville e case indipendenti",
  desc="Infissi su misura a Pianezza per ville, villette e case indipendenti: legno-alluminio, alluminio, pergole bioclimatiche. Produttore ad Alpignano, sopralluogo gratuito.",
  h1="Infissi a Pianezza: serramenti per ville, villette e case indipendenti",
  lead="Pianezza confina quasi con la nostra officina. Qui realizziamo spesso serramenti per case indipendenti, dove contano grandi aperture, estetica e durata.",
  text="<p>A Pianezza ci sono molte <strong>ville, villette a schiera e case indipendenti</strong>: abitazioni con più superficie finestrata, portefinestre verso il giardino e, spesso, spazi esterni da vivere. Sono i progetti in cui un produttore che lavora su misura fa la differenza.</p><p>Per questi contesti consigliamo spesso il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>, bello all'interno e senza manutenzione all'esterno, oppure l'<a href=\"infissi-alluminio-torino.html\">alluminio</a> per grandi vetrate dai profili sottili. Per terrazzi e giardini proponiamo <a href=\"pergole-bioclimatiche-torino.html\">pergole bioclimatiche</a> e <a href=\"tende-da-sole-torino.html\">tende da sole</a>.</p>",
  focus=["Serramenti per case indipendenti e villette","Grandi portefinestre e vetrate su misura","Pergole bioclimatiche per giardini e terrazzi","Officina a pochi minuti"]),
 dict(slug="infissi-venaria-reale.html", name="Venaria Reale",
  title="Infissi Venaria Reale | Serramenti su misura dal produttore",
  desc="Infissi a Venaria Reale: serramenti su misura in alluminio, legno, legno-alluminio e PVC, anche per il centro storico. Sopralluogo gratuito e assistenza diretta.",
  h1="Infissi a Venaria Reale, anche per il centro storico",
  lead="Dalle case del centro storico vicino alla Reggia ai condomini più recenti: valutiamo ogni abitazione e ti proponiamo il serramento più adatto, nel rispetto delle regole.",
  text="<p>Venaria Reale ha un <strong>centro storico di pregio</strong>, dove possono esserci indicazioni precise su forme, colori e materiali dei serramenti. Prima di proporti una soluzione verifichiamo con te cosa è consentito, così non ci sono sorprese. In questi casi il <a href=\"infissi-legno-torino.html\">legno</a> o il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> sono spesso la scelta più adatta.</p><p>Nei quartieri residenziali più recenti lavoriamo soprattutto sulla sostituzione di finestre in appartamento, per eliminare spifferi e migliorare l'isolamento termico e acustico.</p>",
  focus=["Serramenti adatti al centro storico","Verifica preventiva di regole e vincoli","Sostituzione finestre in appartamento","Porte blindate e oscuranti"]),
 dict(slug="infissi-borgaro-caselle.html", name="Borgaro e Caselle",
  title="Infissi Borgaro Torinese e Caselle | Isolamento acustico e termico",
  desc="Infissi a Borgaro Torinese e Caselle Torinese con attenzione all'isolamento acustico: serramenti su misura dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Infissi a Borgaro Torinese e Caselle Torinese: silenzio e comfort in casa",
  lead="Vicino all'aeroporto e alle strade di grande traffico, il rumore è spesso il primo problema da risolvere. Progettiamo serramenti pensati anche per l'isolamento acustico.",
  text="<p>A <strong>Borgaro Torinese e Caselle Torinese</strong> molte famiglie ci chiedono di ridurre il rumore che entra in casa, tra aeroporto, tangenziale e strade di scorrimento. Un serramento acusticamente efficace dipende da più fattori: il tipo di vetro, le guarnizioni, il cassonetto e una <strong>posa a regola d'arte</strong>, senza fessure.</p><p>Durante il sopralluogo valutiamo da dove arriva il rumore e quali aperture sono più esposte, e ti proponiamo la combinazione giusta. Nel preventivo indichiamo anche il potere fonoisolante del serramento proposto, così sai cosa stai acquistando.</p><p>Approfondisci: <a href=\"infissi-alluminio-torino.html\">alluminio</a>, <a href=\"infissi-pvc-torino.html\">PVC</a>, <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>.</p>",
  focus=["Serramenti pensati per l'isolamento acustico","Analisi delle aperture più esposte al rumore","Cassonetti e posa senza fessure","Anche isolamento termico e risparmio energetico"]),
 dict(slug="infissi-cirie.html", name="Ciriè",
  title="Infissi Ciriè | Serramenti isolanti su misura dal produttore",
  desc="Infissi su misura a Ciriè e nelle Valli di Lanzo: serramenti isolanti in alluminio, legno-alluminio e PVC dal produttore di Alpignano. Sopralluogo gratuito.",
  h1="Infissi a Ciriè: serramenti isolanti per inverni freddi",
  lead="All'imbocco delle Valli di Lanzo gli inverni si fanno sentire. Un serramento che isola bene significa casa più calda e meno spesa per il riscaldamento.",
  text="<p>A <strong>Ciriè</strong> e nei paesi verso le Valli di Lanzo l'isolamento termico è la priorità: freddo, umidità e condensa mettono alla prova i serramenti più vecchi. Sostituirli riduce le dispersioni e rende la casa più confortevole.</p><p>Ti proponiamo serramenti con vetrocamera e profili adatti al clima, e curiamo la posa per evitare ponti termici e infiltrazioni. Per case indipendenti e rustici consigliamo spesso il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>; per gli appartamenti valutiamo anche <a href=\"infissi-alluminio-torino.html\">alluminio</a> e <a href=\"infissi-pvc-torino.html\">PVC</a>.</p>",
  focus=["Serramenti pensati per il freddo e l'umidità","Riduzione di condensa e dispersioni","Soluzioni per case indipendenti e rustici","Sopralluogo gratuito in zona"]),
])

_new = ZONES[:5]; del ZONES[:5]
ZONES.insert(0, _new[0]); ZONES.extend(_new[1:])
OGIMG = {z["slug"]: z["img"][0] for z in ZONES if z.get("img")}
OGIMG.update({p["slug"]: p["img"][0] for p in PRODUCTS if p.get("img") and not p["img"][0].endswith(".svg")})

ZONES.extend([
 dict(slug="infissi-langhe.html", name="Langhe", img=("scuri-alluminio-effetto-legno-langhe","Scuri in alluminio effetto legno su una casa in pietra nelle Langhe"), cities=["Langhe"], prep="nelle Langhe",
  title="Infissi nelle Langhe | Serramenti e scuri su misura – Ceravolo",
  desc="Infissi e scuri su misura nelle Langhe: alluminio effetto legno e legno-alluminio per case in pietra, cascine e ville. Produzione propria ad Alpignano dal 1994.",
  h1="Infissi nelle Langhe: serramenti su misura per case in pietra e cascine",
  lead="Portiamo i serramenti della nostra officina di Alpignano anche nelle Langhe, dove contano l'aspetto tradizionale della casa e la resistenza al tempo.",
  text="<p>Nelle <strong>Langhe</strong> si lavora spesso su case in pietra, cascine ristrutturate e ville tra le colline: edifici in cui il serramento deve rispettare l'architettura e allo stesso tempo isolare bene. In foto, ad esempio, gli <strong>scuri in alluminio effetto legno</strong> che abbiamo installato su una casa in pietra: l'aspetto è quello del legno tradizionale, ma senza verniciature periodiche.</p><p>Per queste case proponiamo soprattutto il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a>, caldo all'interno e protetto all'esterno, e l'<a href=\"infissi-alluminio-torino.html\">alluminio effetto legno</a> per finestre e oscuranti. Produciamo tutto su misura nella nostra officina e installiamo con il nostro personale.</p>",
  focus=["Scuri e persiane in alluminio effetto legno","Serramenti in legno-alluminio per case in pietra","Soluzioni per cascine e ville ristrutturate","Produzione su misura e posa con il nostro personale"],
  faq1=("Lavorate anche nelle Langhe?","Sì. Contattaci con qualche foto e le misure indicative: valutiamo insieme il lavoro e organizziamo il sopralluogo su appuntamento.")),
 dict(slug="infissi-monferrato.html", name="Monferrato", img=("scorrevole-alzante-legno-alluminio-piscina-monferrato","Vetrata scorrevole in legno-alluminio su una casa con piscina nel Monferrato"), cities=["Monferrato"], prep="nel Monferrato",
  title="Infissi nel Monferrato | Vetrate e serramenti su misura – Ceravolo",
  desc="Infissi su misura nel Monferrato: grandi vetrate scorrevoli, legno-alluminio e alluminio per ville e case indipendenti. Produzione propria ad Alpignano dal 1994.",
  h1="Infissi nel Monferrato: grandi vetrate e serramenti per case indipendenti",
  lead="Nel Monferrato realizziamo serramenti per ville e case indipendenti, dove le grandi aperture sul paesaggio fanno la differenza.",
  text="<p>Nel <strong>Monferrato</strong> molte case si aprono sulle colline e sul giardino: qui le <strong>grandi vetrate scorrevoli</strong> portano luce e vista, ma devono isolare bene d'inverno e proteggere dal caldo d'estate. In foto una vetrata scorrevole in legno-alluminio che abbiamo installato su una casa con piscina.</p><p>Per ville e case indipendenti consigliamo il <a href=\"infissi-legno-alluminio-torino.html\">legno-alluminio</a> o l'<a href=\"infissi-alluminio-torino.html\">alluminio a taglio termico</a>, con vetri adatti all'esposizione. Leggi anche la nostra guida ai <a href=\"serramenti-casa-indipendente-piemonte.html\">serramenti per la casa indipendente</a>.</p>",
  focus=["Vetrate scorrevoli e alzanti di grandi dimensioni","Serramenti in legno-alluminio per ville","Alluminio a taglio termico per case moderne","Produzione su misura e posa con il nostro personale"],
  faq1=("Lavorate anche nel Monferrato?","Sì. Contattaci con qualche foto e le misure indicative: valutiamo insieme il lavoro e organizziamo il sopralluogo su appuntamento.")),
])

def zone_page(z):
    crumbs = [("zone-servite.html", "Zone servite"), (z["slug"], z["name"])]
    comune = z.get("cities", [z["name"]])[0]
    comune = comune if comune in COMUNI + AREE_PIEMONTE else None
    nome = z["name"]
    a_nome = z.get("prep", "a " + nome)   # "a Rivoli", "nelle Langhe", "nel Monferrato"
    loc = a_nome if z.get("prep") else nome
    titolo = f"Infissi e serramenti {loc} | Serramentista dal 1994 – Ceravolo"
    h1 = z["h1"].replace("Infissi ", "Infissi e serramenti ", 1) if z["h1"].startswith("Infissi ") else z["h1"]
    h1 = h1.replace(": serramenti ", ": ", 1).replace(" e serramenti per case", " per case")   # evita "serramenti" ripetuto
    desc = f"Serramentista {a_nome}: " + z["desc"][0].lower() + z["desc"][1:]
    serr = (f'<h2 style="font-size:1.35rem;margin-top:1.2em">Il tuo serramentista {esc(a_nome)}</h2>'
            f'<p>Cerchi un <strong>serramentista {esc(a_nome)}</strong>? Siamo serramentisti dal 1994 e, a differenza di molti, anche produttori: '
            f'realizziamo <strong>serramenti su misura</strong> nella nostra <a href="produzione-infissi-torino.html">officina di Alpignano</a> e li installiamo con il nostro personale. '
            f'Finestre e portefinestre, <a href="porte-blindate-torino.html">porte blindate</a>, <a href="persiane-scuri-oscuranti-torino.html">persiane e scuri</a>: '
            f'un solo interlocutore dal sopralluogo all\'assistenza, senza rivenditori in mezzo.</p>'
            f'<p>Ci occupiamo anche di <a href="riparazione-infissi-torino.html">riparazione infissi</a> e della <a href="sostituzione-serratura-porta-blindata-torino.html">sostituzione della serratura</a> delle porte blindate {esc(a_nome)}, e ti aiutiamo con il <a href="bonus-infissi-2027-torino.html">bonus infissi</a>.'
            + (' Se hai una casa indipendente o una cascina, leggi la nostra <a href="serramenti-casa-indipendente-piemonte.html">guida ai serramenti per ville e case indipendenti</a>.' if z.get("prep") else '') + '</p>')
    zfaq = [z["faq1"] if z.get("faq1") else (f"Il sopralluogo a {nome} è gratuito?", f"Sì. Veniamo a {nome} dalla nostra officina di Alpignano, prendiamo le misure, valutiamo il problema da risolvere e ti lasciamo un preventivo scritto, voce per voce. Non hai alcun obbligo."),
            (f"Cosa offrite {a_nome}?", "In breve: " + "; ".join(x[0].lower() + x[1:] for x in z["focus"]) + "."),
            (f"Cercate un serramentista {a_nome}: perché scegliere voi?", f"Perché siamo serramentisti e produttori insieme: i serramenti che installiamo {a_nome} li costruiamo noi, su misura, nella nostra officina di Alpignano. Prendiamo le misure, produciamo e montiamo con il nostro personale, e restiamo il tuo riferimento anche dopo la posa."),
            (f"Se dopo la posa c'è un problema, chi viene {a_nome}?", "Veniamo noi, gli stessi che hanno prodotto e installato i serramenti. Offriamo assistenza tecnica continua per qualsiasi problematica: regolazioni, guarnizioni, ferramenta, chiusure.")]
    body = page_hero(h1, z["lead"], crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div>{z['text']}{serr}
<h2 style="font-size:1.35rem;margin-top:1.2em">Cosa facciamo {esc(a_nome)}</h2>
<ul class="check">{''.join(f'<li>{x}</li>' for x in z['focus'])}</ul>
{pic(z['img'],'r43') if z.get('img') else ''}{('<div class="grid g3 gallery" style="margin-top:16px">' + ''.join(pic(m,'r34',sizes='(max-width:640px) 100vw, 17vw') for m in z['more']) + '</div>') if z.get('more') else ''}
</div>
<div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form(('Sopralluogo ' if z.get('prep') else 'Sopralluogo gratuito ') + a_nome, comune)}</div>
</div></section>
<section class="s light"><div class="wrap">
<div class="center intro"><span class="kicker">Come lavoriamo</span><h2>Produttore diretto: un solo interlocutore dall'inizio alla fine</h2></div>
{STEPS}
<div style="margin-top:34px" class="center"><h3>Lavoriamo anche a</h3>{zones_list()}</div>
</div></section>
<section class="s"><div class="wrap narrow"><h2>Domande frequenti {esc(a_nome)}</h2>{faq_html(zfaq)}</div></section>
{cta_band()}"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": h1,
           "serviceType": "Produzione, installazione e assistenza di infissi e serramenti",
           "provider": {"@id": BASE_URL + "/#azienda"}, "url": BASE_URL + "/" + z["slug"],
           "areaServed": [{"@type": "City", "name": c} for c in z.get("cities", [z["name"]])]}
    return layout(z["slug"], titolo, desc, body, crumbs=crumbs, schema=[svc, faq_schema(zfaq)], active="zone-servite.html")

# ------------------------------------------------------------------ BLOG
POSTS.extend([
 dict(slug="produttore-infissi-o-rivenditore.html", date="2026-06-30",
  title="Produttore di infissi o rivenditore: la differenza che paghi tu",
  seo="Produttore di infissi o rivenditore? Come riconoscerli | Ceravolo",
  desc="Molti si definiscono produttori di infissi ma rivendono serramenti fatti da altri. Come riconoscere un produttore vero, cosa controllare nel preventivo e perché conta.",
  photo="x", img=PINO_LAB,
  body="""<p class="lead">Nel settore dei serramenti la parola “produttore” è usata da molti, anche da chi in realtà acquista infissi da terzi e li rivende. Capire la differenza ti aiuta a scegliere meglio e a evitare problemi dopo l'installazione.</p>
<div class="toc"><strong>In questo articolo</strong><ol><li><a href="#perche">Perché tutti si dicono produttori</a></li><li><a href="#rivenditore">Cosa succede quando compri da un rivenditore</a></li><li><a href="#vantaggi">I vantaggi del produttore diretto</a></li><li><a href="#preventivo">Come leggere un preventivo</a></li><li><a href="#energia">Infissi e risparmio energetico: i numeri</a></li></ol></div>
<p>Vuoi vedere come lavora un produttore vero? Leggi come funziona la nostra <a href="produzione-infissi-torino.html">produzione diretta di infissi per Torino</a>.</p>
<h2 id="perche">Perché tutti si definiscono “produttori”</h2>
<p>Il termine non è regolamentato. Così capita che aziende senza un reparto produttivo, che magari affidano anche la posa a squadre esterne, si presentino come produttori diretti. Per il cliente, da fuori, è difficile accorgersene.</p>
<h3>Tre domande da fare prima di firmare</h3>
<ul class="check"><li><strong>Avete un'officina vostra?</strong> E si può visitare?</li><li><strong>Chi installa i serramenti?</strong> Personale interno o squadre in subappalto?</li><li><strong>Chi interviene se dopo due anni c'è un problema?</strong> E in quanto tempo?</li></ul>
<h2 id="rivenditore">Cosa succede quando compri da un rivenditore</h2>
<p>Il tuo ordine passa a un produttore esterno, spesso scelto in base al prezzo. Tra chi ti vende, chi costruisce e chi installa ci sono più passaggi: i tempi si allungano e, se qualcosa non va, le responsabilità si dividono. È lì che nascono i problemi più frustranti: garanzie difficili da far valere, tecnici che non arrivano, rimpalli tra aziende.</p>
<h2 id="vantaggi">Il vantaggio del produttore diretto non è solo il prezzo</h2>
<p>Certo, senza il ricarico del rivenditore il prezzo è più trasparente. Ma il vantaggio più importante è un altro: <strong>una sola filiera</strong>. Chi progetta, chi produce e chi installa lavorano insieme.</p>
<p>E conta moltissimo che <strong>chi installa sappia come è stato costruito il serramento</strong>. Una posa sbagliata, con ponti termici o infiltrazioni, può rovinare le prestazioni anche dell'infisso migliore.</p>
<div class="callout"><p>Da Ceravolo Infissi i serramenti vengono prodotti nella nostra officina di Alpignano e installati dal nostro personale. Se in futuro serve un intervento, chiami noi e veniamo noi. <a href="assistenza.html">Scopri come funziona l'assistenza</a>.</p></div>
<h2 id="preventivo">Come leggere davvero un preventivo per infissi</h2>
<p>Oltre al prezzo finale, un buon preventivo dovrebbe indicare chiaramente:</p>
<ul class="check"><li><strong>Trasmittanza termica Uw</strong> del serramento (quanto calore disperde: più è bassa, meglio è)</li><li><strong>Potere fonoisolante Rw</strong> (quanto isola dal rumore)</li><li>Permeabilità all'aria e tenuta all'acqua</li><li>Tipo di vetrocamera e gas di riempimento</li><li>Posa, eventuali opere accessorie e smaltimento dei vecchi infissi</li></ul>
<p>Le variabili da considerare sono tante: esposizione, clima, tipo di edificio, rumore esterno, eventuali regole del Comune o del condominio. Per questo un preventivo serio parte sempre da un sopralluogo.</p>
<h2 id="energia">Infissi e risparmio energetico: i numeri che contano</h2>
<p>Gli infissi possono pesare per una quota importante, indicativamente tra il 25% e il 40%, della dispersione termica dell'involucro di una casa. Per orientarti sulla trasmittanza Uw (W/m²K):</p>
<div class="table-scroll"><table class="cmp"><thead><tr><th>Valore Uw</th><th>Valutazione indicativa</th></tr></thead><tbody>
<tr><td>oltre 2,0</td><td>scarso</td></tr><tr><td>1,4 – 2,0</td><td>nella media</td></tr><tr><td>1,0 – 1,4</td><td>buono per gran parte d'Italia</td></tr><tr><td>sotto 1,0</td><td>elevato, adatto alle zone più fredde</td></tr></tbody></table></div>
<p style="margin-top:14px">La sostituzione degli infissi può rientrare nelle detrazioni per ristrutturazione o risparmio energetico secondo le regole in vigore: verifica sempre con il tuo consulente fiscale.</p>
<h2>Vuoi un parere sui tuoi serramenti?</h2>
<p>Prenota un <a href="contatti.html#sopralluogo">sopralluogo gratuito</a>: veniamo a vedere la tua casa a Torino o in provincia e ti diciamo con franchezza cosa conviene fare.</p>"""),
 dict(slug="serramenti-casa-indipendente-piemonte.html", date="2026-06-30",
  title="Ristrutturare una casa indipendente in Piemonte: quali serramenti scegliere",
  seo="Serramenti per ville e case indipendenti in Piemonte: come sceglierli",
  desc="Ristrutturi una villa o una casa indipendente a Torino o in Piemonte? Perché alluminio e legno-alluminio sono spesso la scelta giusta e gli errori da evitare.",
  photo="x", img=("scorrevole-alzante-legno-alluminio-piscina-monferrato","Vetrata scorrevole in legno-alluminio di una casa indipendente con piscina nel Monferrato"),
  body="""<p class="lead">In una villa o in una casa indipendente i serramenti incidono su estetica, comfort, consumi e durata più che in qualsiasi appartamento. Eppure sono spesso una delle ultime voci a cui si pensa.</p>
<h2>Perché nelle case indipendenti i serramenti contano di più</h2>
<p>Una casa indipendente ha più superficie finestrata, più lati esposti e serramenti che affrontano direttamente vento, sbalzi termici e umidità. La qualità del serramento pesa quindi molto di più sulle dispersioni e sul risparmio. Scegliere male significa pagare per anni in bolletta e in manutenzione.</p>
<h2>Alluminio e legno-alluminio: perché sono spesso la scelta giusta</h2>
<p>Per le case indipendenti consigliamo spesso <a href="infissi-alluminio-torino.html">alluminio a taglio termico</a> e <a href="infissi-legno-alluminio-torino.html">legno-alluminio</a>. Entrambi non richiedono verniciature periodiche, non si deformano e si adattano a stili molto diversi, dalla villa moderna alla cascina ristrutturata.</p>
<div class="callout"><p>Il serramento giusto per una casa indipendente è quello di cui, una volta installato, non ti devi più occupare.</p></div>
<h2>Torino, collina, campagna: climi diversi, stesse esigenze</h2>
<p>Nell'area torinese le escursioni termiche tra estate e inverno sono forti; verso le valli e in campagna si aggiungono freddo, nebbia e umidità. Le richieste di fondo però sono le stesse: buon isolamento, resistenza all'umidità e nessuna manutenzione stagionale.</p>
<h2>Gli errori da evitare</h2>
<ul class="check"><li><strong>Scegliere solo in base al prezzo più basso.</strong> Un serramento economico che isola male costa di più negli anni.</li><li><strong>Rivolgersi a chi rivende senza produrre.</strong> Più passaggi significano tempi più lunghi e assistenza più difficile. <a href="produttore-infissi-o-rivenditore.html">Leggi la differenza</a>.</li><li><strong>Sottovalutare le grandi aperture.</strong> Portefinestre e vetrate ampie richiedono profili e ferramenta adeguati.</li><li><strong>Ignorare lo stile della casa.</strong> Il serramento deve stare bene con l'architettura, dentro e fuori.</li></ul>
<h2>Ceravolo Infissi: produttore diretto per chi vuole qualità vera</h2>
<p>Dal 1994 produciamo serramenti su misura nella nostra officina di Alpignano e li installiamo a Torino e in provincia. Progettiamo ogni serramento in base a dimensioni, architettura ed esposizione della tua casa, e restiamo il tuo riferimento anche dopo la posa.</p>
<p><a class="btn btn-primary" href="contatti.html#sopralluogo">{CALI} Richiedi sopralluogo</a></p>"""),
])

POSTS.insert(0, dict(slug="bonus-infissi-2027-torino.html", date="2026-12-21",
  title="Bonus infissi 2027: quanto si detrae per cambiare le finestre",
  seo="Bonus infissi 2027: detrazione 50% e 36%, come funziona | Ceravolo",
  desc="Bonus infissi spiegato semplice: 50% sull'abitazione principale e 36% sulle altre case, requisito Uw a Torino, comunicazione ENEA e documenti. Aggiornato a dicembre 2026.",
  photo="x", img=("finestra-anta-ribalta-alluminio-alpignano","Finestra in alluminio ad anta ribalta installata ad Alpignano"),
  body="""<p class="lead">Cambiare le finestre resta uno dei lavori di casa con le detrazioni più convenienti. Qui trovi cosa vale per chi paga nel 2026, cosa prevede la Legge di Bilancio 2027 e cosa serve, in pratica, per non perdere lo sconto.</p>
<p class="note"><strong>Aggiornato al 21 dicembre 2026.</strong> Le aliquote 2027 sono contenute nel disegno di Legge di Bilancio 2027, che a questa data deve ancora essere approvato in via definitiva. Aggiorneremo la pagina appena la legge sarà pubblicata.</p>
<div class="toc"><strong>In questo articolo</strong><ol><li><a href="#aliquote">Quanto si detrae</a></li><li><a href="#chi">Chi ha diritto al 50%</a></li><li><a href="#strade">Ecobonus o bonus ristrutturazione</a></li><li><a href="#uw">Il requisito tecnico a Torino</a></li><li><a href="#come">Cosa fare per non perdere la detrazione</a></li><li><a href="#noi">Cosa facciamo noi</a></li></ol></div>
<h2 id="aliquote">Quanto si detrae</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Spese pagate</th><th>Abitazione principale</th><th>Altri immobili</th></tr></thead><tbody>
<tr><td>Nel 2026 (in vigore)</td><td>50%</td><td>36%</td></tr>
<tr><td>Nel 2027, se il DDL di Bilancio viene approvato così</td><td>50%</td><td>36%</td></tr>
<tr><td>Nel 2027, senza proroga (legge attuale)</td><td>36%</td><td>30%</td></tr></tbody></table></div>
<p>La detrazione si recupera in <strong>10 rate annuali uguali</strong> nella dichiarazione dei redditi. Un esempio: per 10.000 € di finestre sulla casa dove abiti recuperi 5.000 €, cioè 500 € l'anno per 10 anni.</p>
<h2 id="chi">Chi ha diritto al 50%</h2>
<p>Il 50% spetta se l'immobile è la tua <strong>abitazione principale</strong> e paghi tu come proprietario, nudo proprietario o titolare di usufrutto, uso o abitazione. Non conta aver avuto le agevolazioni “prima casa” all'acquisto: conta che sia la casa dove vivi.</p>
<p>Negli altri casi la detrazione è al 36%: seconde case, case date in affitto, spese pagate dall'inquilino o da chi ha la casa in comodato.</p>
<h2 id="strade">Ecobonus o bonus ristrutturazione</h2>
<p>Un “bonus infissi” a sé non esiste: la sostituzione delle finestre si detrae con una di queste due agevolazioni, che hanno le stesse aliquote.</p>
<ul class="check"><li><strong>Ecobonus.</strong> Vale per sostituire finestre esistenti che separano un ambiente riscaldato dall'esterno; una finestra nuova dove prima non c'era non rientra. Nel 2026 la detrazione massima è di 60.000 € per unità immobiliare; il DDL 2027 prevede un tetto unico di spesa di 96.000 €. Richiede i requisiti di isolamento spiegati sotto.</li>
<li><strong>Bonus ristrutturazione.</strong> Spesa massima di 96.000 € per unità immobiliare, da dividere con gli altri lavori agevolati sulla stessa casa. Spesso è la strada più semplice quando cambi le finestre insieme ad altri lavori.</li></ul>
<p>Quale conviene dipende dalla tua situazione e lo valuta il tuo commercialista o CAF. Noi ti diamo i documenti tecnici che servono per entrambe.</p>
<h2 id="uw">Il requisito tecnico a Torino: Uw fino a 1,30</h2>
<p>Per l'Ecobonus il nuovo serramento deve isolare abbastanza. Torino e gran parte dei comuni della provincia sono in <strong>zona climatica E</strong>: qui la trasmittanza del serramento completo, telaio più vetro (Uw), deve essere <strong>uguale o inferiore a 1,30 W/m²K</strong>, e quella della vecchia finestra deve essere più alta. Alcuni comuni di montagna sono in zona F: verifica la zona del tuo comune.</p>
<p>Nel preventivo indichiamo sempre l'Uw del serramento proposto.</p>
<h2 id="come">Cosa fare per non perdere la detrazione</h2>
<ol><li><strong>Paga con bonifico “parlante”</strong>, bancario o postale, con la causale della detrazione, il tuo codice fiscale e la nostra partita IVA. Per l'Ecobonus servono anche numero e data della fattura.</li>
<li><strong>Invia la comunicazione ENEA entro 90 giorni dalla fine dei lavori</strong>, sul portale Bonus Fiscali. Serve per l'Ecobonus e anche per il bonus ristrutturazione quando le nuove finestre fanno risparmiare energia. Conserva la ricevuta.</li>
<li><strong>Conserva i documenti</strong>: fatture, bonifici, schede tecniche e dichiarazioni del produttore.</li>
<li><strong>Controlla se serve una pratica edilizia.</strong> Una sostituzione senza cambiare forma, dimensioni o posizione delle aperture di solito non la richiede; se le modifichi può servire, per esempio una CILA. In condominio verifica il regolamento su colore e disegno.</li></ol>
<p>Sconto in fattura e cessione del credito, per i lavori del 2026, in generale non sono più disponibili: la detrazione si recupera nella dichiarazione dei redditi.</p>
<h2 id="noi">Cosa facciamo noi</h2>
<ul class="check"><li>Sopralluogo gratuito e preventivo scritto con l'Uw di ogni serramento.</li>
<li>Fattura dettagliata voce per voce: serramenti, posa, smaltimento.</li>
<li>Schede tecniche e dichiarazioni: le firmiamo noi, perché i serramenti li produciamo nella nostra officina di Alpignano.</li>
<li>Tutti i dati tecnici che servono per la comunicazione ENEA.</li></ul>
<h2>Conviene aspettare?</h2>
<p>Se la Legge di Bilancio 2027 sarà approvata come proposta, le aliquote restano uguali e non c'è motivo di rimandare. Se invece la proroga saltasse, dal 1° gennaio 2027 si scenderebbe al 36% e al 30%. Per le persone fisiche conta la data del pagamento.</p>
<p style="font-size:.9rem;color:var(--muted)">Questa guida ha scopo informativo e non sostituisce il parere di un commercialista o di un CAF. Fonti: <a href="https://www.edilizia.com/detrazioni-fiscali/bonus-infissi/" target="_blank" rel="noopener">Edilizia.com, guida al bonus infissi 2026</a>; <a href="https://www.fiscoetasse.com/new-rassegna-stampa/4725-bonus-casa-2027-detrazioni-al-50-e-36-nuovo-tetto-per-lecobonus.html" target="_blank" rel="noopener">FiscoeTasse, bonus casa 2027</a>.</p>"""))

def post_page(p):
    crumbs = [("blog.html", "Blog"), (p["slug"], p["title"])]
    d = datetime.date.fromisoformat(p["date"])
    mesi = ["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"]
    schema = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
              "datePublished": p["date"], "dateModified": p["date"], "author": {"@type": "Organization", "name": SITE["name"]},
              "publisher": {"@id": BASE_URL + "/#azienda"}, "mainEntityOfPage": BASE_URL + "/" + p["slug"]}
    body = f"""<section class="page-hero"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> › <a href="blog.html">Blog</a></div><h1>{esc(p['title'])}</h1><p>{esc(p['desc'])}</p></div></section>
<section class="s"><div class="wrap"><article class="article">
<div class="meta">Pubblicato il {d.day} {mesi[d.month-1]} {d.year} · Ceravolo Infissi</div>
{pic(p['img'],'wide',sizes='(max-width:840px) 100vw, 800px')}<div style="height:22px"></div>
{p['body']}
</article></div></section>{cta_band()}"""
    return layout(p["slug"], p["seo"], p["desc"], body, crumbs=crumbs, schema=schema, active="blog.html")

# ------------------------------------------------------------------ PAGINE PRINCIPALI
def home():
    prods = "".join(f'<a class="card" href="{p["slug"]}">{card_pic(p)}<h3>{esc(p["short"])}</h3><p>{esc(TEASER.get(p["slug"], p["lead"]))}</p><span class="more">Scopri di più</span></a>' for p in PRODUCTS[:6])
    faqs = [("Posso usare il bonus infissi?","Sì. Nel 2026 la sostituzione delle finestre si detrae al 50% sulla casa dove abiti e al 36% sulle altre, in 10 anni. Il disegno di Legge di Bilancio 2027 prevede le stesse aliquote anche per il 2027. Leggi la <a href=\"bonus-infissi-2027-torino.html\">guida al bonus infissi</a>."),
            ("Il sopralluogo è davvero gratuito?","Sì. Veniamo a casa tua, prendiamo le misure, valutiamo i problemi da risolvere e ti lasciamo un preventivo dettagliato. Non hai alcun obbligo."),
            ("In quali zone lavorate?","A Torino e in tutta la provincia, in particolare ad Alpignano, Rivoli, Collegno, Grugliasco, Pianezza, Venaria Reale, Borgaro, Caselle e Ciriè. Lavoriamo anche nelle <a href=\"infissi-langhe.html\">Langhe</a> e nel <a href=\"infissi-monferrato.html\">Monferrato</a>, dal Cuneese al Biellese, a Sestriere e in Valle d'Aosta; per altre zone contattaci."),
            ("Siete davvero produttori?","Sì: dal 1994 realizziamo i serramenti nella nostra officina di Alpignano e li installiamo con il nostro personale, senza intermediari. Scopri come funziona la nostra <a href=\"produzione-infissi-torino.html\">produzione diretta</a>."),
            ("Cosa succede se dopo l'installazione c'è un problema?","Ci chiami e interveniamo noi, direttamente. L'assistenza tecnica continua è uno dei motivi per cui i nostri clienti ci scelgono: non spariamo dopo la posa."),
            ("Riparate anche infissi installati da altri?","Sì. Ci occupiamo di <a href=\"riparazione-infissi-torino.html\">riparazione infissi</a> anche su serramenti che non abbiamo installato noi, e della <a href=\"sostituzione-serratura-porta-blindata-torino.html\">sostituzione della serratura e del cilindro</a> delle porte blindate.")]
    vals = [("Qualità garantita","Ogni serramento nasce nella nostra officina di Alpignano: materiali selezionati e controllo diretto su ogni lavorazione, senza intermediari."),
            ("Consulenza personalizzata","Ti aiutiamo a scegliere materiale, vetro e apertura in base alla tua casa, all'esposizione e al budget, con un sopralluogo gratuito."),
            ("Assistenza tecnica continua","Regolazioni, guarnizioni, ferramenta, qualsiasi problema: ci chiami e interveniamo noi, anche a distanza di anni.")]
    vh = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in vals)
    body = f"""<section class="hero"><div class="wrap">
<div class="txt">
<h1>Infissi su misura a Torino e provincia: produzione propria ad Alpignano dal 1994</h1>
<p class="lead">Serramenti, porte, oscuranti e soluzioni outdoor per la tua casa: consulenza, installazione e assistenza <strong>diretta, senza intermediari</strong>.</p>
<div class="ctas"><a class="btn btn-primary" href="#sopralluogo">{CALI} Richiedi sopralluogo</a><a class="btn btn-outline" href="{TEL_LINK}" aria-label="Chiama ora il {SITE['tel']}">{TELI} Chiama ora</a></div>
{gbadge(" hero-g")}
</div></div>
<div class="hero-img">{pic(("finestra-ad-arco-alluminio-torino","Finestra ad arco su misura installata a Torino"), eager=True, sizes="(max-width:900px) 100vw, 46vw")}</div>
</section>

<section class="nums" aria-label="Ceravolo Infissi in numeri"><div class="wrap nums-grid">
<div class="num"><strong>1994</strong><span>l'anno in cui abbiamo iniziato a produrre serramenti</span></div>
<div class="num"><strong>Centinaia</strong><span>di famiglie servite a Torino e in Piemonte</span></div>
<a class="num" href="{SITE['gbp']}" target="_blank" rel="noopener"><strong>5,0<small>★</small></strong><span>su Google, {SITE['gbp_n']} recensioni</span></a>
<div class="num"><strong>100%</strong><span>produzione propria e posa del nostro personale</span></div>
</div></section>

<section class="s"><div class="wrap">
<div class="center intro"><span class="kicker">Le nostre soluzioni</span><h2>Devi ristrutturare casa e diminuire il consumo energetico?</h2>
<p><strong>Finestre, porte, vetrate e sistemi oscuranti</strong>: ti guidiamo passo dopo passo nella scelta dei tuoi <strong>serramenti</strong> per migliorare comfort, sicurezza, isolamento ed estetica della casa.</p></div>
<div class="grid g3 home-prods">{prods}</div>
<p class="center" style="margin-top:30px"><a class="btn btn-outline" href="prodotti.html">Tutti i prodotti</a></p>
</div></section>

<section class="s alt"><div class="wrap">
<div class="center intro"><span class="kicker">Lavori realizzati</span><h2>Alcuni dei nostri ultimi lavori</h2><p>Serramenti prodotti nella nostra officina e installati dal nostro personale, da Torino alle Langhe.</p></div>
<div class="lav-grid"><figure class="lav">{pic(("scorrevole-alzante-legno-alluminio-piscina-monferrato","Vetrata scorrevole panoramica in legno-alluminio su piscina nel Monferrato"),"r43",sizes="(max-width:640px) 50vw, 33vw")}<figcaption>Monferrato</figcaption></figure><figure class="lav">{pic(("casa-serramenti-legno-alluminio-lecco-balcone","Serramenti in legno-alluminio scuri su casa indipendente a Lecco"),"r43",sizes="(max-width:640px) 50vw, 33vw")}<figcaption>Lecco</figcaption></figure><figure class="lav">{pic(("scorrevole-alluminio-antracite-terrazzo","Scorrevole parallelo in alluminio bicolore sul terrazzo a Caselette"),"r43",sizes="(max-width:640px) 50vw, 33vw")}<figcaption>Caselette</figcaption></figure><figure class="lav">{pic(("portafinestra-legno-alluminio-moncalieri","Portafinestra in legno-alluminio a Moncalieri"),"r43",sizes="(max-width:640px) 50vw, 33vw")}<figcaption>Moncalieri</figcaption></figure><figure class="lav">{pic(("scuri-alluminio-effetto-legno-langhe","Scuri in alluminio effetto legno su casa in pietra nelle Langhe"),"r43",sizes="(max-width:640px) 50vw, 33vw")}<figcaption>Langhe</figcaption></figure><figure class="lav">{pic(("finestra-alluminio-effetto-legno-rivoli","Finestra in alluminio effetto legno a Rivoli"),"r43",sizes="(max-width:640px) 50vw, 33vw")}<figcaption>Rivoli</figcaption></figure></div>
<p class="center" style="margin-top:30px"><a class="btn btn-outline" href="lavori-realizzati.html">Guarda tutti i lavori</a></p>
</div></section>
<section class="s light rev-sec"><div class="wrap">{reviews_block(["simone", "antonio", "alex"])}</div></section>

<section class="s alt"><div class="wrap split">
<div>{pic(PINO_LAB,'r43')}</div>
<div><span class="kicker">Perché sceglierci</span><h2>I valori che ci guidano nella nostra attività</h2>
<div class="grid">{vh}</div></div>
</div></section>

<section class="s"><div class="wrap">
<div class="center intro"><h2>Scopri la nostra storia e passione per gli infissi</h2><p>In oltre 30 anni abbiamo portato i nostri serramenti nelle case di centinaia di famiglie a Torino e in Piemonte, con soluzioni personalizzate e durature, la qualità della <a href="produzione-infissi-torino.html">produzione diretta</a> e il prezzo di fabbrica, senza intermediari.</p></div>
<div class="split story">
<div>{pic(PINO,'r34 portrait',sizes="(max-width:760px) 60vw, 300px")}</div>
<div class="card"><h3>Un'azienda con tradizione artigianale</h3>
<p>Tutto parte da Giuseppe Ceravolo, che a 16 anni entra in una fabbrica di serramenti in Calabria e impara il mestiere. Nel 1994 fonda Ceravolo Infissi e nei primi anni 2000 porta la produzione ad Alpignano.</p>
<p>Oggi realizziamo serramenti, porte blindate, zanzariere, tende da sole, pergole bioclimatiche e porte interne con lo stesso metodo: produciamo noi, installiamo noi, assistiamo noi.</p>
<p><a class="btn btn-primary" href="chi-siamo.html">Leggi di più</a></p></div>
</div></div></section>

<section class="s light"><div class="wrap">
<div class="center intro"><span class="kicker">Come lavoriamo</span><h2>Quattro passaggi, un solo interlocutore</h2></div>
{STEPS}
<div class="center intro" style="margin-top:56px"><h3>Infissi e serramenti a Torino, in provincia e in tutto il Piemonte</h3>
<p>Dalla nostra officina di Alpignano serviamo <strong>Torino</strong> e tutti i comuni della provincia, e seguiamo cantieri in tutto il Piemonte. Sopralluogo, posa e assistenza sempre con il nostro personale.</p></div>
<div class="center">{zones_list()}</div>
</div></section>
<section class="s"><div class="wrap"><div class="pro-band">
<div><span class="kicker">Imprese e professionisti</span><h2>Sei un architetto, un geometra o un'impresa?</h2>
<p>Schede tecniche dei nostri sistemi, invio dei progetti in DWG o PDF con un clic, rilievo in cantiere e un solo interlocutore dalla produzione alla posa.</p></div>
<div class="pro-btns"><a class="btn btn-primary" href="serramenti-architetti-geometri-torino.html">Area professionisti</a><a class="btn btn-outline" href="serramenti-architetti-geometri-torino.html#invia-progetto">Invia il progetto</a></div>
</div></div></section>

<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Domande frequenti</h2>{faq_html(faqs)}</div>
<div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form()}</div>
</div></section>"""
    return layout("index.html", "Ceravolo Infissi | Serramentista e produttore a Torino e provincia",
                  "Ceravolo Infissi, serramentista e produttore dal 1994: infissi su misura dalla nostra officina di Alpignano, con posa e assistenza a Torino e provincia.",
                  body, schema=faq_schema(faqs))

def prodotti():
    crumbs = [("prodotti.html", "Prodotti")]
    cards = "".join(f'<a class="card" href="{p["slug"]}">{card_pic(p)}<h3>{esc(p["short"])}</h3><p>{esc(p["lead"])}</p><span class="more">Scopri di più</span></a>' for p in PRODUCTS)
    body = page_hero("Finestre, porte e oscuranti su misura: i nostri prodotti", "Finestre e portefinestre in alluminio, legno-alluminio, PVC e legno, porte blindate, porte interne, pergole e sistemi oscuranti: tutto su misura, dal produttore.", crumbs) + f"""
<section class="s"><div class="wrap"><div class="grid g3">{cards}</div></div></section>
<section class="s alt"><div class="wrap">
<div class="center intro"><span class="kicker">Confronto</span><h2>Quale materiale scegliere?</h2><p>Una guida rapida. Al sopralluogo ti consigliamo in base alla tua casa, all'esposizione e al budget.</p></div>
<div class="table-scroll"><table class="cmp"><thead><tr><th></th><th>Alluminio</th><th>Legno-alluminio</th><th>PVC</th><th>Legno</th></tr></thead><tbody>
<tr><td>Manutenzione</td><td>Nessuna</td><td>Quasi nessuna</td><td>Nessuna</td><td>Ridotta, ritocchi dopo qualche anno</td></tr>
<tr><td>Isolamento</td><td>Molto buono con taglio termico</td><td>Ottimo</td><td>Molto buono</td><td>Buono</td></tr>
<tr><td>Grandi vetrate</td><td>Ideale</td><td>Molto adatto</td><td>Adatto, su misure medie</td><td>Adatto</td></tr>
<tr><td>Estetica</td><td>Moderna, anche effetto legno</td><td>Legno dentro, alluminio fuori</td><td>Lineare e pulita</td><td>Tradizionale, calda</td></tr>
<tr><td>Fascia di costo</td><td>Media</td><td>Alta</td><td>Accessibile</td><td>Media-alta</td></tr>
</tbody></table></div></div></section>{cta_band()}"""
    return layout("prodotti.html", "Finestre, porte e oscuranti su misura | Prodotti Ceravolo Infissi",
                  "Il catalogo Ceravolo Infissi: finestre in alluminio, legno-alluminio, PVC e legno, porte blindate e interne, pergole, tende, persiane e zanzariere su misura.", body, crumbs=crumbs)

def zone_hub():
    crumbs = [("zone-servite.html", "Zone servite")]
    cards = "".join(f'<a class="card zcard" href="{z["slug"]}"><h3>{esc(z["name"])}</h3><p>{esc(z["lead"])}</p><span class="more">Vai alla pagina</span></a>' for z in ZONES)
    body = page_hero("Zone servite: infissi e serramenti a Torino, provincia e Piemonte", "Dalla nostra officina di Alpignano raggiungiamo Torino e i comuni della cintura in tempi brevi, per sopralluoghi, posa e assistenza.", crumbs) + f"""
<section class="s"><div class="wrap">
<div class="intro"><p>Essere vicini al cliente è parte del nostro modo di lavorare: significa sopralluoghi rapidi, posa senza ritardi e, soprattutto, <strong>assistenza tecnica quando serve</strong>. Lavoriamo a <strong>Torino</strong> e in tutta la <strong>provincia</strong>, e seguiamo cantieri in tutto il <strong>Piemonte</strong>: dalle Langhe al Monferrato, dal <strong>Cuneese</strong> al <strong>Biellese</strong>, fino alle località di montagna come <strong>Sestriere</strong>, e anche in <strong>Valle d'Aosta</strong>. Per progetti in altre zone contattaci e valutiamo insieme.</p></div>
<div class="grid g3" style="margin-top:20px">{cards}</div></div></section>{cta_band()}"""
    return layout("zone-servite.html", "Serramentista a Torino e provincia: zone servite | Ceravolo Infissi",
                  "Infissi su misura a Torino e provincia: Alpignano, Rivoli, Collegno, Grugliasco, Pianezza, Venaria Reale, Borgaro, Caselle, Ciriè e Piemonte.", body, crumbs=crumbs)

PRIMA_DOPO = [
 dict(luogo="Grugliasco", titolo="Sostituzione portafinestra a Grugliasco",
      testo="Vecchia portafinestra in legno con vetro singolo, sostituita con una portafinestra in alluminio a taglio termico effetto legno chiaro.",
      foto=[("portafinestra-vecchia-grugliasco-prima","Prima","Prima dei lavori: vecchia portafinestra in legno a Grugliasco"),
            ("smontaggio-vecchio-serramento-grugliasco","Durante","Smontaggio del vecchio serramento a Grugliasco"),
            ("portafinestra-alluminio-taglio-termico-grugliasco","Dopo","Dopo i lavori: nuova portafinestra in alluminio a taglio termico a Grugliasco")]),
 dict(luogo="Moncalieri", titolo="Portafinestra in legno-alluminio a Moncalieri",
      testo="Ristrutturazione di un appartamento: la vecchia portafinestra è stata sostituita con una portafinestra in legno-alluminio, bianca all'interno.",
      foto=[("portafinestra-moncalieri-prima","Prima","Prima dei lavori: vecchia portafinestra durante la ristrutturazione a Moncalieri"),
            ("portafinestra-legno-alluminio-moncalieri-dopo","Dopo","Dopo i lavori: portafinestra in legno-alluminio a Moncalieri")]),
]
PORTFOLIO = [
 ("finestra-ad-arco-alluminio-torino","Finestra ad arco su misura a Torino"),
 ("portafinestra-finestra-alluminio-soggiorno-moncalieri","Portafinestra a tre ante e finestra in alluminio in un soggiorno a Moncalieri"),
 ("finestra-ad-arco-alluminio-palazzo-epoca","Finestra ad arco in alluminio in un palazzo d'epoca"),
 ("scuri-alluminio-effetto-legno-langhe","Scuri in alluminio effetto legno su casa in pietra nelle Langhe"),
 ("finestra-legno-alluminio-bagno-torino","Finestra in legno-alluminio bianca in un bagno a Torino"),
 ("casa-serramenti-legno-alluminio-lecco-balcone","Serramenti in legno-alluminio scuri su casa indipendente a Lecco"),
 ("portafinestra-tre-ante-alluminio-moncalieri","Portafinestra a tre ante in alluminio bianco a Moncalieri"),
 ("porta-interna-alluminio-vetro-uffici-orbassano","Porta interna in alluminio e vetro per uffici a Orbassano"),
 ("casa-indipendente-serramenti-legno-alluminio-lecco","Casa indipendente con nuovi serramenti in legno-alluminio dal design minimal"),
 ("finestra-alluminio-taglio-termico-torino-corso-moncalieri","Finestra in alluminio a taglio termico a Torino, corso Moncalieri"),
 ("scorrevole-alluminio-antracite-terrazzo","Scorrevole parallelo in alluminio bicolore a Caselette"),
 ("scorrevole-alzante-legno-alluminio-piscina-monferrato","Vetrata scorrevole panoramica in legno-alluminio su piscina nel Monferrato"),
 ("tenda-da-sole-collegno","Tenda da sole installata a Collegno"),
 ("scorrevole-alluminio-taglio-termico-rivoli","Vetrata scorrevole parallela in alluminio a taglio termico a Rivoli"),
 ("sostituzione-vetri-facciata-continua-orbassano","Sostituzione dei vetri di una facciata continua a Orbassano"),
 ("pareti-vetrate-alluminio-uffici-orbassano","Pareti vetrate in alluminio per uffici a Orbassano"),
 ("parete-vetrata-ufficio-orbassano","Parete vetrata interna in alluminio in un ufficio a Orbassano"),
 ("finestra-vasistas-alluminio-taglio-termico-avigliana","Finestre a vasistas in alluminio a taglio termico ad Avigliana"),
 ("portafinestra-legno-alluminio-moncalieri","Portafinestra in legno-alluminio a Moncalieri"),
 ("finestra-alluminio-bianca-giardino-piemonte","Finestra in alluminio bianca con vista sul giardino"),
 ("finestra-alluminio-effetto-legno-rivoli","Finestra in alluminio effetto legno a Rivoli"),
 ("vetrata-porta-alluminio-ingresso-uffici-orbassano","Vetrata e porta d'ingresso in alluminio per uffici a Orbassano"),
 ("portafinestra-alluminio-effetto-legno-alpignano","Portafinestra in alluminio effetto legno ad Alpignano"),
 ("finestra-anta-ribalta-alluminio-alpignano","Finestra anta ribalta in alluminio ad Alpignano"),
 ("portafinestra-legno-alluminio-moncalieri-aperta","Portafinestra in legno-alluminio aperta, Moncalieri"),
]

def lavori():
    crumbs = [("lavori-realizzati.html", "Lavori realizzati")]
    pd = ""
    for c in PRIMA_DOPO:
        n = len(c["foto"])
        figs = "".join(f'<figure class="pd-fig">{pic((f, alt), "r34", sizes=f"(max-width:640px) 100vw, {100//n}vw")}<figcaption class="pd-tag pd-{tag.lower()}">{tag}</figcaption></figure>' for f, tag, alt in c["foto"])
        pd += f'<div class="pd-case"><h3>{esc(c["titolo"])}</h3><p>{esc(c["testo"])}</p><div class="grid g{n}">{figs}</div></div>'
    gal = "".join(pic(im, "r34", sizes="(max-width:640px) 100vw, 33vw") for im in PORTFOLIO)
    body = page_hero("Lavori realizzati a Torino e provincia", "Serramenti prodotti nella nostra officina di Alpignano e installati dal nostro personale, dal sopralluogo alla posa.", crumbs) + f"""
<section class="s"><div class="wrap">
<div class="center intro"><span class="kicker">Prima e dopo</span><h2>Come cambiano le finestre con i nostri serramenti</h2></div>
{pd}
</div></section>
<section class="s alt"><div class="wrap">
<div class="center intro"><span class="kicker">Portfolio</span><h2>I nostri ultimi lavori</h2><p>Ecco alcune foto dei nostri ultimi lavori a Torino e provincia: finestre, portefinestre, scorrevoli e vetrate in alluminio e legno-alluminio, prodotti su misura e installati da noi.</p></div>
<div class="grid g3 gallery">{gal}</div></div></section>
<section class="s alt"><div class="wrap split" style="align-items:start">
<div><h2>Vuoi un risultato così anche a casa tua?</h2><p>Ogni lavoro che vedi in questa pagina è partito da un sopralluogo gratuito: veniamo a casa tua, prendiamo le misure e ti spieghiamo quale serramento risolve il tuo problema, che sia freddo, rumore o sicurezza.</p>
<p>Produciamo nella nostra officina di Alpignano e installiamo con la nostra squadra a Torino e in tutta la provincia.</p></div>
<div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form()}</div>
</div></section>"""
    return layout("lavori-realizzati.html", "Lavori realizzati: infissi prima e dopo a Torino | Ceravolo",
                  "Foto prima e dopo e portfolio dei nostri lavori: finestre, portefinestre e scorrevoli in alluminio e legno-alluminio installati a Torino, Grugliasco, Moncalieri, Avigliana, Rivoli e provincia.", body, crumbs=crumbs)

def riparazione():
    slug = "riparazione-infissi-torino.html"
    crumbs = [(slug, "Riparazione infissi")]
    faqs = [("Riparate anche infissi installati da altri?","Sì. Interveniamo anche su finestre, portefinestre e porte che non abbiamo prodotto noi: regolazioni, maniglie, cerniere, ferramenta e guarnizioni. Mandaci una foto e ti diciamo se e come possiamo intervenire."),
            ("Quanto costa riparare un infisso?","Dipende dal problema e dai ricambi necessari. Dopo aver visto le foto o fatto il sopralluogo ti diciamo il costo dell'intervento prima di iniziare, così decidi tu."),
            ("Conviene riparare infissi vecchi o sostituirli?","Dipende. Se il serramento è recente e il problema è meccanico, la riparazione è la scelta giusta. Se invece sono infissi di molti anni fa senza taglio termico, possiamo sistemare l'apertura o la chiusura, ma ti diremo onestamente che sostituirli migliora molto comfort e consumi. La scelta resta tua."),
            ("In quali zone fate riparazioni?","A Torino e in tutta la provincia, partendo dalla nostra officina di Alpignano: Rivoli, Collegno, Grugliasco, Pianezza, Venaria, Ciriè e gli altri comuni. Per zone più lontane valutiamo caso per caso."),
            ("Come richiedo una riparazione?",f"Il modo più veloce è WhatsApp al {SITE['wa']}: scrivici cosa non va e allega una foto o un breve video del serramento. Ti rispondiamo con le prime indicazioni.")]
    wa_txt = quote("Buongiorno, avrei bisogno di una riparazione su un infisso. Vi mando una foto.")
    body = page_hero("Riparazione infissi e serramenti a Torino e provincia",
                     "Ante che non chiudono, maniglie rotte, spifferi, guarnizioni consumate: interveniamo anche su infissi che non abbiamo installato noi.", crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Il serramentista che ripara i tuoi infissi</h2>
<p>Un infisso che non chiude bene fa entrare freddo, rumore e umidità, e con il tempo peggiora. Siamo <strong>serramentisti dal 1994</strong> con officina ad Alpignano: conosciamo i meccanismi dei serramenti perché li costruiamo ogni giorno, e sappiamo intervenire anche su <strong>infissi di altre marche e installati da altri</strong>.</p>
<h3>Cosa ripariamo</h3>
<ul class="check"><li>Ante che strisciano, scendono o non chiudono bene: <strong>regolazione</strong> delle ante e della ferramenta</li>
<li>Maniglie rotte o dure, cremonesi e chiusure</li>
<li>Cerniere e meccanismi anta-ribalta bloccati o danneggiati</li>
<li>Guarnizioni consumate che lasciano passare spifferi e acqua</li>
<li>Porte e portefinestre che non si chiudono più correttamente</li>
<li>Serrature e cilindri delle porte blindate: vedi la <a href="sostituzione-serratura-porta-blindata-torino.html">sostituzione serratura</a></li></ul>
<h3>Riparare o sostituire? Te lo diciamo con onestà</h3>
<p>Se il serramento è recente e il problema è meccanico, conviene ripararlo. Se invece si tratta di <strong>infissi vecchi senza taglio termico</strong>, possiamo sistemare l'apertura di un'anta o una chiusura, ma ti diremo chiaramente che la riparazione non risolve dispersioni di calore e condensa: in quel caso valuta la <a href="prodotti.html">sostituzione con infissi nuovi</a>, magari sfruttando il <a href="bonus-infissi-2027-torino.html">bonus infissi</a>. Decidi tu, senza pressioni.</p>
<h3>Come funziona</h3>
<ul class="check"><li><strong>Scrivici su WhatsApp</strong> con una foto o un breve video del problema</li>
<li>Ti diamo una prima indicazione e, se serve, fissiamo un sopralluogo</li>
<li>Ti comunichiamo il costo dell'intervento prima di iniziare</li>
<li>Interveniamo con il nostro personale, senza intermediari</li></ul>
<p class="btn-row"><a class="btn btn-wa" href="{WA_LINK}?text={wa_txt}" target="_blank" rel="noopener">{WAI()} Manda la foto su WhatsApp</a><a class="btn btn-outline" href="{TEL_LINK}">{TELI} Chiama il {SITE['tel']}</a></p>
<p style="margin-top:18px">Hai serramenti installati da noi? Per i nostri clienti c'è l'<a href="assistenza.html">assistenza tecnica continua</a>.</p></div>
<div>{pic(PINO_POSA,'r43')}<div style="height:28px"></div><div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form("Richiedi una riparazione o un sopralluogo")}</div></div>
</div></section>
<section class="s light"><div class="wrap split" style="align-items:start">
<div><span class="kicker">Domande frequenti</span><h2>Riparazione infissi: le domande più comuni</h2></div>
<div>{faq_html(faqs)}</div>
</div></section>
<section class="s alt more-sec"><div class="wrap"><div class="more-grid">
<div><h2>Dove interveniamo</h2><p>Riparazioni e regolazioni di infissi a Torino e in tutta la provincia, partendo dalla nostra officina di Alpignano.</p>{zones_list()}</div>
<div><h2>Infissi nuovi</h2><ul class="prod-links">{"".join(f'<li><a href="{x["slug"]}">{esc(x["short"])}</a></li>' for x in PRODUCTS[:6])}</ul></div>
</div></div></section>"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Riparazione infissi e serramenti", "serviceType": "Riparazione e regolazione di infissi",
           "provider": {"@type": "LocalBusiness", "name": SITE["name"], "url": BASE_URL + "/"},
           "areaServed": [{"@type": "City", "name": "Torino"}, {"@type": "AdministrativeArea", "name": "Città metropolitana di Torino"}]}
    return layout(slug, "Riparazione infissi Torino | Serramentista per riparazioni e regolazioni – Ceravolo",
                  "Riparazione infissi e serramenti a Torino e provincia: regolazione ante, maniglie, cerniere, ferramenta e guarnizioni, anche su infissi non nostri. Serramentista dal 1994, preventivo prima dell'intervento.",
                  body, crumbs=crumbs, schema=[svc, faq_schema(faqs)])

def serrature():
    slug = "sostituzione-serratura-porta-blindata-torino.html"
    crumbs = [("riparazione-infissi-torino.html", "Riparazione infissi"), (slug, "Serrature porte blindate")]
    faqs = [("Meglio cambiare solo il cilindro o tutta la serratura?","Dipende dalla porta e dallo stato della serratura. Se la serratura funziona bene, spesso basta sostituire il cilindro europeo con uno di sicurezza. Se è usurata, danneggiata o di vecchio tipo, conviene sostituirla. Lo valutiamo insieme al sopralluogo."),
            ("Intervenite anche su porte blindate non installate da voi?","Sì. Verifichiamo marca e modello della porta e della serratura e ti proponiamo il ricambio compatibile più adatto."),
            ("Quanto costa sostituire la serratura o il cilindro?","Dipende dal tipo di serratura e dal livello di sicurezza che scegli. Ti comunichiamo il costo prima dell'intervento, così decidi tu."),
            ("Quando conviene cambiare il cilindro?","Quando hai perso le chiavi o te le hanno rubate, quando entri in una casa nuova e non sai quante copie delle chiavi esistono, dopo un tentativo di scasso o quando la chiave gira male o si blocca."),
            ("In quali zone intervenite?","A Torino e in tutta la provincia, partendo dalla nostra officina di Alpignano.")]
    wa_txt = quote("Buongiorno, vorrei sostituire la serratura/il cilindro della porta blindata. Vi mando una foto.")
    body = page_hero("Sostituzione serratura e cilindro della porta blindata a Torino",
                     "Chiavi perse, casa nuova, tentato scasso o serratura che si blocca: sostituiamo il cilindro europeo o l'intera serratura, anche su porte blindate non nostre.", crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Più sicurezza per il tuo ingresso</h2>
<p>La serratura è il punto più importante di una porta blindata: una porta robusta con un cilindro vecchio o economico resta vulnerabile. Siamo <strong>serramentisti dal 1994</strong> e installiamo <a href="porte-blindate-torino.html">porte blindate</a> a Torino e provincia: conosciamo bene serrature e cilindri e sappiamo consigliarti il ricambio giusto per la tua porta.</p>
<h3>Cosa facciamo</h3>
<ul class="check"><li><strong>Cambio del cilindro europeo</strong> con cilindri di sicurezza, protetti contro le principali tecniche di scasso</li>
<li><strong>Sostituzione della serratura</strong> quando è usurata, danneggiata o di vecchio tipo</li>
<li>Protezioni esterne del cilindro (defender) per rendere più difficile l'attacco dall'esterno</li>
<li>Regolazione della porta blindata quando chiude male o la chiave gira a fatica</li>
<li>Interventi anche su <strong>porte blindate non installate da noi</strong>, previa verifica del modello</li></ul>
<h3>Quando conviene intervenire</h3>
<ul class="check"><li>Hai perso le chiavi o te le hanno rubate</li><li>Sei entrato in una casa nuova e non sai quante copie delle chiavi esistono</li><li>Hai subito un tentativo di scasso</li><li>La chiave gira male, si blocca o la serratura fa resistenza</li><li>Hai ancora una vecchia serratura e vuoi un livello di sicurezza più alto</li></ul>
<h3>Come funziona</h3>
<p>Mandaci su WhatsApp una foto della serratura e del bordo della porta: capiamo subito il modello e ti diciamo cosa serve e quanto costa, prima di intervenire.</p>
<p class="btn-row"><a class="btn btn-wa" href="{WA_LINK}?text={wa_txt}" target="_blank" rel="noopener">{WAI()} Manda la foto su WhatsApp</a><a class="btn btn-outline" href="{TEL_LINK}">{TELI} Chiama il {SITE['tel']}</a></p>
<p style="margin-top:18px">Se la porta è da cambiare, scopri le nostre <a href="porte-blindate-torino.html">porte blindate su misura</a>. Per altri problemi su finestre e porte vedi la <a href="riparazione-infissi-torino.html">riparazione infissi</a>.</p></div>
<div>{pic(("porta-blindata-noce-ingresso","Porta blindata con pannello effetto noce e maniglione verticale"),'r43')}<div style="height:28px"></div><div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form("Richiedi la sostituzione della serratura")}</div></div>
</div></section>
<section class="s light"><div class="wrap split" style="align-items:start">
<div><span class="kicker">Domande frequenti</span><h2>Serrature e cilindri: le domande più comuni</h2></div>
<div>{faq_html(faqs)}</div>
</div></section>
<section class="s alt more-sec"><div class="wrap"><div class="more-grid">
<div><h2>Dove interveniamo</h2><p>Sostituzione di serrature e cilindri per porte blindate a Torino e in tutta la provincia.</p>{zones_list()}</div>
<div><h2>Potrebbe interessarti</h2><ul class="prod-links"><li><a href="porte-blindate-torino.html">Porte blindate</a></li><li><a href="riparazione-infissi-torino.html">Riparazione infissi e serramenti</a></li><li><a href="assistenza.html">Assistenza tecnica</a></li><li><a href="porte-interne-torino.html">Porte interne</a></li></ul></div>
</div></div></section>"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Sostituzione serratura e cilindro porta blindata", "serviceType": "Sostituzione serrature e cilindri europei",
           "provider": {"@type": "LocalBusiness", "name": SITE["name"], "url": BASE_URL + "/"},
           "areaServed": [{"@type": "City", "name": "Torino"}, {"@type": "AdministrativeArea", "name": "Città metropolitana di Torino"}]}
    return layout(slug, "Sostituzione serratura porta blindata Torino | Cambio cilindro europeo – Ceravolo",
                  "Sostituzione serratura e cambio cilindro europeo per porte blindate a Torino e provincia: più sicurezza contro le effrazioni, anche su porte non nostre. Costo comunicato prima dell'intervento.",
                  body, crumbs=crumbs, schema=[svc, faq_schema(faqs)])

def assistenza():
    crumbs = [("assistenza.html", "Assistenza tecnica")]
    faqs = [("Fate assistenza solo sui serramenti installati da voi?","L'assistenza continua è pensata per i nostri clienti, ma interveniamo anche su infissi installati da altri: trovi tutto nella pagina <a href=\"riparazione-infissi-torino.html\">riparazione infissi a Torino</a>."),
            ("Quanto tempo serve per un intervento?","Dipende dal tipo di problema. Essendo ad Alpignano raggiungiamo Torino e provincia rapidamente, e ti diamo subito un'indicazione sui tempi."),
            ("Come segnalo un problema?","Il modo più veloce è WhatsApp: scrivici e, se puoi, mandaci una foto o un breve video del problema. Ci aiuta a capire subito cosa serve.")]
    body = page_hero("Assistenza tecnica continua sui tuoi infissi", "Non spariamo dopo l'installazione. Se un serramento va regolato o c'è qualsiasi problema, ci chiami e interveniamo noi, direttamente.", crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Il tuo serramentista di fiducia, anche dopo la posa</h2>
<p>Chi compra infissi teme soprattutto una cosa: che dopo il pagamento nessuno risponda più. Con noi è il contrario. Siamo un'azienda di famiglia con officina ad Alpignano: <strong>chi ha costruito e installato il tuo serramento è lo stesso che viene a sistemarlo</strong>.</p>
<h3>Esempi di interventi</h3>
<ul class="check"><li>Regolazione di ante che non chiudono bene o strisciano</li><li>Sostituzione di guarnizioni consumate</li><li>Maniglie, cerniere e ferramenta</li><li>Avvolgibili, persiane e zanzariere</li><li>Serrature e regolazioni delle porte blindate</li><li>Infiltrazioni d'aria o d'acqua e controlli sulla posa</li></ul>
<h3>Come richiederla</h3>
<p>Scrivici su <a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp al {SITE['wa']}</a> con una foto del problema, oppure chiamaci al <a href="{TEL_LINK}">{SITE['tel']}</a>. Ti ricontattiamo per organizzare l'intervento.</p>
<p><a class="btn btn-wa" href="{WA_LINK}?text={'Buongiorno, avrei bisogno di assistenza su un infisso.'.replace(' ','%20')}" target="_blank" rel="noopener">{WAI()} Richiedi assistenza</a></p></div>
<div>{pic(PINO_POSA,'r43')}<div style="height:28px"></div><h2>Domande frequenti</h2>{faq_html(faqs)}</div>
</div></section>{cta_band()}"""
    return layout("assistenza.html", "Assistenza tecnica infissi Torino e provincia | Ceravolo Infissi",
                  "Assistenza tecnica continua sugli infissi a Torino e provincia: regolazioni, guarnizioni, ferramenta, avvolgibili e porte blindate. Interveniamo direttamente da Alpignano.",
                  body, crumbs=crumbs, schema=faq_schema(faqs))

def chi_siamo():
    crumbs = [("chi-siamo.html", "Chi siamo")]
    body = page_hero("Ceravolo Infissi: la nostra storia, la tua sicurezza", "Passione e artigianalità locale dal 1994. Una famiglia di serramentisti che produce, installa e segue i propri serramenti ad Alpignano, alle porte di Torino.", crumbs) + f"""
<section class="s"><div class="wrap split">
<div><span class="kicker">Dal 1994</span><h2>Tre decenni di lavoro sul territorio</h2>
<p>La storia di Ceravolo Infissi inizia con Giuseppe Ceravolo, che a 16 anni entra per la prima volta in una fabbrica di serramenti in Calabria. Lì impara il mestiere, poi lo affina per anni sul campo.</p>
<p>Nel <strong>1994</strong> fonda Ceravolo Infissi, partendo da zero con il lavoro di cantiere e la cura artigianale di ogni dettaglio. Nei primi anni 2000 la produzione si trasferisce ad <strong>Alpignano</strong>, dove ancora oggi realizziamo ogni serramento.</p>
<p>Oggi in azienda c'è anche la seconda generazione, con Dino, che porta avanti lo stesso modo di lavorare.</p>
<p>Da allora centinaia di famiglie di Torino e provincia ci hanno affidato le proprie case. Il metodo non è cambiato: produciamo noi, installiamo noi, assistiamo noi.</p></div>
<div class="duo">
<figure>{pic(PINO,'r34',sizes="(max-width:640px) 50vw, 25vw")}<figcaption><strong>Giuseppe Ceravolo</strong><br>Fondatore</figcaption></figure>
<figure>{pic(DINO,'r34',sizes="(max-width:640px) 50vw, 25vw")}<figcaption><strong>Dino Ceravolo</strong><br>Seconda generazione</figcaption></figure>
</div>
</div></section>
<section class="s alt"><div class="wrap">
<div class="center intro"><span class="kicker">I nostri valori</span><h2>Cosa ci guida ogni giorno</h2></div>
<div class="grid g3">
<div class="card"><h3>Lavorazione diretta</h3><p>Ogni serramento nasce nella nostra officina di Alpignano: zero intermediari e controllo totale sulla qualità.</p></div>
<div class="card"><h3>Aggiornamento continuo</h3><p>Seguiamo l'evoluzione di materiali, tecniche di posa e normative sul risparmio energetico, per proporti soluzioni attuali.</p></div>
<div class="card"><h3>Presenza costante</h3><p>Siamo vicini ai nostri clienti prima, durante e dopo l'installazione, con un'assistenza tecnica continua.</p></div>
</div></div></section>
<section class="s"><div class="wrap split">
<div>{pic(LAB_EST,'r43')}</div>
<div><h2>L'officina di Alpignano</h2><p>Qui progettiamo e produciamo su misura finestre, portefinestre e serramenti per le case di Torino e provincia. Il sopralluogo lo facciamo direttamente a casa tua: vediamo le aperture, prendiamo le misure e ti consigliamo sul posto.</p>
<p><a class="btn btn-primary" href="contatti.html#sopralluogo">{CALI} Richiedi sopralluogo</a></p></div>
</div>
<div class="wrap" style="margin-top:40px"><div class="center intro"><h3>Dal profilo grezzo al serramento posato</h3><p>Lavoriamo i profili nella nostra officina, assembliamo i serramenti su misura e li consegniamo noi con i nostri mezzi, pronti per la posa.</p></div>
<div class="grid g4 gallery steps-gal">{"".join(f'<figure>{pic(x,"r34",sizes="(max-width:640px) 100vw, 25vw")}<figcaption><strong>{i}.</strong> {t}</figcaption></figure>' for i,(x,t) in enumerate([(LAB_MAG,"I profili arrivano in magazzino"),(TRONC,"Taglio su misura dei profili"),(PINO_LAB,"Lavorazione in officina"),(TELAI_BLU,"Assemblaggio dei telai"),(LAB_LEGNO,"Finiture anche effetto legno"),(LAB1,"Serramenti pronti per la consegna"),(FURGONE,"Trasporto con i nostri mezzi"),(PINO_POSA,"Posa fatta da noi")],1))}</div></div>
</section>{cta_band()}"""
    return layout("chi-siamo.html", "Chi siamo | Ceravolo Infissi, serramentisti e produttori ad Alpignano dal 1994",
                  "La storia di Ceravolo Infissi: dal 1994 produciamo serramenti su misura nella nostra officina di Alpignano e li installiamo a Torino e provincia.", body, crumbs=crumbs)

def contatti():
    crumbs = [("contatti.html", "Contatti")]
    orari = esc(SITE["orari"]) if SITE["orari"] else "Sopralluoghi su appuntamento"
    maps_q = "Via+dei+Ronchi+51B+10091+Alpignano+TO"
    body = page_hero("Contatti e sopralluogo gratuito", "Chiamaci, scrivici su WhatsApp o compila il modulo: ti ricontattiamo per fissare il sopralluogo gratuito a casa tua.", crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Parla direttamente con noi</h2>
<ul class="check"><li><strong>Telefono:</strong> <a href="{TEL_LINK}">{SITE['tel']}</a></li>
<li>{WAI()} <a href="{WA_LINK}" target="_blank" rel="noopener" aria-label="WhatsApp {SITE['wa']}">{SITE['wa']}</a></li>
<li><strong>Email:</strong> <a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
<li><strong>Officina:</strong> {SITE['street']}, {SITE['cap']} {SITE['city']} ({SITE['prov']})</li>
<li><strong>Orari:</strong> {orari}</li></ul>
<p>Il sopralluogo lo facciamo direttamente a casa tua, a Torino e in provincia.</p>
<figure class="off-fig">{pic(LAB_EST,'wide')}<figcaption>La nostra officina di Alpignano, dove produciamo i serramenti su misura.</figcaption></figure>
<div class="pro-box"><strong>Sei un architetto, un geometra o un'impresa?</strong><p>Inviaci direttamente il progetto in DWG, DXF o PDF, oppure le foto del cantiere: lo studiamo in officina e ti rispondiamo con un preventivo dettagliato.</p><a class="btn btn-primary" href="serramenti-architetti-geometri-torino.html#invia-progetto">Invia il tuo progetto</a></div>

<p class="btn-row"><a class="btn btn-outline" href="{SITE['gbp']}" target="_blank" rel="noopener">★ Recensioni su Google</a> <a class="btn btn-ghost" href="{SITE['gbp']}" target="_blank" rel="noopener">Apri su Google Maps</a></p>
<h3 style="margin-top:26px">Domande frequenti</h3>
{faq_html([("Il sopralluogo ha un costo?","No, è gratuito e senza impegno."),("Cosa comprende il preventivo?","Materiali, vetri, accessori, posa e smaltimento dei vecchi infissi, voce per voce."),("Posso mandarvi delle foto prima del sopralluogo?","Certo: su WhatsApp ci aiutano a capire già in anticipo cosa serve.")])}
</div>
<div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form()}</div>
</div></section>"""
    return layout("contatti.html", "Contatti e sopralluogo gratuito | Serramentista ad Alpignano – Ceravolo Infissi",
                  "Contatta Ceravolo Infissi: telefono 335 823 6273, WhatsApp 327 880 4426, officina in Via dei Ronchi 51/B ad Alpignano (TO). Sopralluogo gratuito a Torino e provincia.", body, crumbs=crumbs)

def blog():
    crumbs = [("blog.html", "Blog")]
    cards = "".join(f'<a class="card" href="{p["slug"]}">{card_pic(p)}<h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">Leggi l\'articolo</span></a>' for p in POSTS)
    body = page_hero("Blog: consigli per scegliere i tuoi infissi", "Guide pratiche su materiali, costi, isolamento e ristrutturazione, scritte da chi i serramenti li produce e li installa ogni giorno.", crumbs) + f"""
<section class="s"><div class="wrap"><div class="grid g2">{cards}</div></div></section>{cta_band()}"""
    return layout("blog.html", "Blog infissi e serramenti: guide e consigli | Ceravolo Infissi",
                  "Guide pratiche su infissi e serramenti: materiali, prezzi, isolamento termico e acustico, ristrutturazione. Dal produttore Ceravolo Infissi di Alpignano.", body, crumbs=crumbs)

AGG = "23 dicembre 2026"   # data ultimo aggiornamento documenti legali
TIT = lambda: f"<strong>{SITE['legal']}</strong> (ditta individuale), {SITE['street']}, {SITE['cap']} {SITE['city']} ({SITE['prov']}) – P.IVA {SITE['piva']} – REA {SITE['rea']} – email <a href=\"mailto:{SITE['email']}\">{SITE['email']}</a> – tel. <a href=\"{TEL_LINK}\">{SITE['tel']}</a>"

def PRIV_TRACK():
    if not (SITE["stat"] or SITE["mkt"]):
        return '<p>Il sito <strong>non usa</strong> strumenti di statistica o profilazione, pixel pubblicitari o cookie di terze parti (vedi la <a href="cookie-policy.html">Cookie policy</a>).</p>'
    t = []
    if SITE["stat"]: t.append("statistiche di Google Analytics 4 (visite, pagine viste, clic sui pulsanti di contatto, in forma aggregata)")
    if SITE["mkt"]: t.append("dati del Pixel di Meta sulle visite arrivate dalle nostre campagne su Facebook e Instagram")
    return f'<p><strong>Dati raccolti con cookie, solo con il tuo consenso.</strong> Se accetti dal banner, raccogliamo {" e ".join(t)}. Se rifiuti, questi strumenti non vengono caricati. Dettagli nella <a href="cookie-policy.html">Cookie policy</a>.</p>'
def PRIV_FIN():
    t = []
    if SITE["stat"]: t.append("<li><strong>Statistiche sull'uso del sito</strong>, per capire quali pagine funzionano e migliorarle. Base giuridica: il tuo consenso (art. 6.1.a GDPR), che puoi revocare quando vuoi.</li>")
    if SITE["mkt"]: t.append("<li><strong>Misurare le campagne pubblicitarie</strong> su Facebook e Instagram e mostrarti i nostri annunci. Base giuridica: il tuo consenso (art. 6.1.a GDPR).</li>")
    return "".join(t)
def PRIV_DEST():
    t = []
    if SITE["stat"]: t.append("Google Ireland Ltd, che fornisce Google Analytics come responsabile del trattamento")
    if SITE["mkt"]: t.append("Meta Platforms Ireland Ltd, per il Pixel di Meta (in parte come contitolare o titolare autonomo)")
    return f"<p>Con il tuo consenso ai cookie, i dati statistici o di marketing sono trattati anche da {' e da '.join(t)}.</p>" if t else ""

def privacy():
    body = page_hero("Privacy policy", "Informativa sul trattamento dei dati personali ai sensi degli artt. 13 e 14 del Regolamento (UE) 2016/679 (GDPR).", [("privacy.html", "Privacy policy")]) + f"""
<section class="s"><div class="wrap article">
<p class="meta">Ultimo aggiornamento: {AGG}</p>
<h2>1. Titolare del trattamento</h2><p>{TIT()}.</p><p>Non è stato nominato un Responsabile della protezione dei dati (DPO), non essendo obbligatorio per la nostra attività. Per qualsiasi richiesta sulla privacy puoi scrivere all'indirizzo email indicato sopra.</p>
<h2>2. Quali dati trattiamo</h2>
<p><strong>Dati che ci fornisci tu.</strong> Quando compili il modulo di richiesta sopralluogo, ci scrivi su WhatsApp, ci mandi un'email o ci telefoni, trattiamo i dati che decidi di comunicarci: nome e cognome, numero di telefono, email, comune e indirizzo dell'immobile, descrizione dell'intervento ed eventuali foto.</p>
<p><strong>Dati di navigazione.</strong> Il sito è ospitato su <strong>GitHub Pages</strong>, servizio di GitHub, Inc. (Stati Uniti). Quando visiti una pagina, i server di GitHub registrano automaticamente alcuni dati tecnici, come indirizzo IP, data e ora della richiesta e tipo di browser, per garantire la sicurezza e il funzionamento del servizio. Noi non abbiamo accesso a questi registri e non li usiamo per identificarti.</p>
{PRIV_TRACK()}
<h2>3. Come funzionano i moduli</h2><p><strong>Modulo di richiesta sopralluogo.</strong> Non salva nulla sul sito: quando premi “invia”, prepara un messaggio con i dati inseriti e apre WhatsApp (oppure il tuo programma di posta) sul tuo dispositivo. Il messaggio ci arriva solo se decidi tu di inviarlo.</p>
<p><strong>Modulo “Invia il tuo progetto”</strong> (pagina per architetti, geometri e progettisti). I dati inseriti (nome, studio, ruolo, email, telefono, comune del cantiere, tipo di intervento, note) e i file che carichi (disegni DWG, DXF o PDF e foto) vengono inviati a un servizio di Google Apps Script collegato al nostro account Google e salvati in una cartella del nostro <strong>Google Drive</strong>; contestualmente riceviamo un'email di avviso. I file possono contenere dati personali di terzi (per esempio il committente o l'indirizzo dell'immobile): caricali solo se sei autorizzato a comunicarceli.</p>
<h2>4. Finalità e basi giuridiche</h2>
<ul>
<li><strong>Rispondere alle tue richieste</strong> e organizzare sopralluogo, preventivo e assistenza tecnica. Base giuridica: esecuzione di misure precontrattuali o di un contratto richiesti da te (art. 6.1.b GDPR).</li>
<li><strong>Gestire ordini, fatture e garanzie di legge</strong>, se diventi nostro cliente. Base giuridica: contratto (art. 6.1.b) e obblighi di legge fiscali e contabili (art. 6.1.c).</li>
{PRIV_FIN()}<li><strong>Sicurezza e corretto funzionamento del sito.</strong> Base giuridica: nostro legittimo interesse (art. 6.1.f).</li>
<li><strong>Tutela dei nostri diritti</strong> in caso di contestazioni. Base giuridica: legittimo interesse (art. 6.1.f).</li>
</ul>
<p>Non usiamo i tuoi dati per newsletter e non li vendiamo né li cediamo a terzi per fini commerciali.</p>
<h2>5. Natura del conferimento</h2><p>Fornire i dati è facoltativo, ma senza un nome e un recapito non possiamo risponderti né fissare il sopralluogo.</p>
<h2>6. Modalità del trattamento</h2><p>I dati sono trattati con strumenti elettronici e cartacei, solo dai titolari e dai collaboratori dell'azienda che ne hanno bisogno per il loro lavoro, con misure adeguate a proteggerli da accessi non autorizzati, perdita o uso improprio. Non effettuiamo decisioni basate unicamente su trattamenti automatizzati né profilazione.</p>
<h2>7. A chi possono essere comunicati</h2>
<ul>
<li><strong>GitHub, Inc.</strong>, che ospita il sito (GitHub Pages) e tratta i dati di navigazione come titolare autonomo, secondo la propria <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">informativa privacy</a>.</li>
<li><strong>Google</strong> (Google Ireland Ltd e Google LLC), che fornisce i servizi Google Drive, Gmail e Apps Script con cui riceviamo e conserviamo i progetti inviati dal modulo per professionisti, come responsabile del trattamento.</li>
<li>Commercialista e consulenti, per gli adempimenti fiscali e contabili.</li>
<li>Fornitori e partner coinvolti nella fornitura e posa (per esempio un trasportatore), solo per i dati strettamente necessari.</li>
<li>Autorità pubbliche, quando la legge lo richiede.</li>
</ul>
{PRIV_DEST()}<p>Se ci contatti tramite <strong>WhatsApp</strong>, il messaggio passa attraverso il servizio di WhatsApp Ireland Ltd (gruppo Meta), che tratta i dati come titolare autonomo secondo la propria informativa privacy.</p>
<h2>8. Trasferimento fuori dall'Unione europea</h2><p>Alcuni fornitori (GitHub per l'hosting, WhatsApp, Google{" e Meta" if SITE["mkt"] else ""}) possono trattare dati anche fuori dall'UE, in particolare negli Stati Uniti. In questi casi il trasferimento avviene solo con le garanzie previste dagli artt. 44–49 del GDPR, come la decisione di adeguatezza “EU-US Data Privacy Framework” o le clausole contrattuali standard approvate dalla Commissione europea.</p>
<h2>9. Per quanto tempo conserviamo i dati</h2>
<ul>
<li>Richieste di informazioni o preventivo non seguite da un ordine, compresi i file di progetto caricati dal modulo per professionisti: fino a 24 mesi, per poter riprendere la pratica se ci ricontatti.</li>
<li>Dati di clienti, contratti e fatture: 10 anni, come previsto dalla legge (art. 2220 del Codice civile).</li>
<li>Dati di navigazione: sono conservati da GitHub per il tempo indicato nella sua informativa privacy; noi non li conserviamo.</li>
</ul>
<h2 id="diritti">10. I tuoi diritti</h2><p>In base agli artt. 15–22 del GDPR puoi chiederci in qualsiasi momento:</p>
<ul>
<li><strong>accesso</strong> ai tuoi dati e una copia di essi;</li>
<li><strong>rettifica</strong> dei dati inesatti o incompleti;</li>
<li><strong>cancellazione</strong> (“diritto all'oblio”), nei casi previsti;</li>
<li><strong>limitazione</strong> del trattamento;</li>
<li><strong>portabilità</strong> dei dati che ci hai fornito;</li>
<li><strong>opposizione</strong> al trattamento basato sul legittimo interesse;</li>
<li><strong>revoca del consenso</strong> in qualsiasi momento, per esempio dal link “Preferenze cookie”, senza effetti sui trattamenti già fatti.</li>
</ul>
<p>Per esercitarli scrivi a <a href="mailto:{SITE['email']}">{SITE['email']}</a>: ti rispondiamo entro 30 giorni, senza costi.</p>
<p>Se ritieni che il trattamento violi il GDPR, puoi presentare reclamo al <strong>Garante per la protezione dei dati personali</strong> (<a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">www.garanteprivacy.it</a>) o rivolgerti all'autorità giudiziaria.</p>
<h2>11. Minori</h2><p>I nostri servizi sono rivolti a persone maggiorenni. Non raccogliamo consapevolmente dati di minori di 18 anni.</p>
<h2>12. Modifiche a questa informativa</h2><p>Possiamo aggiornare questa informativa, per esempio per cambiamenti di legge o dei servizi offerti. La versione in vigore è sempre quella pubblicata in questa pagina, con la data di ultimo aggiornamento indicata in alto.</p>
</div></section>"""
    return layout("privacy.html", "Privacy policy | Ceravolo Infissi", "Informativa sul trattamento dei dati personali (GDPR) del sito Ceravolo Infissi di Alpignano.", body, noindex=True)

def cookie_policy():
    stat, mkt = SITE["stat"], SITE["mkt"]
    righe = '<tr><td>cvConsent</td><td>Tecnico (local storage)</td><td>Ceravolo Infissi</td><td>Ricorda le tue scelte sui cookie</td><td>6 mesi</td></tr>' if (stat or mkt) else ""
    righe += '<tr><td>waPopChiuso</td><td>Tecnico (session storage)</td><td>Ceravolo Infissi</td><td>Ricorda che hai chiuso il riquadro WhatsApp durante la visita</td><td>Fino alla chiusura della scheda</td></tr>'
    if stat: righe += '<tr><td>_ga, _ga_&lt;ID&gt;</td><td>Statistica (solo con consenso)</td><td>Google Ireland Ltd – Google Analytics 4</td><td>Distinguere i visitatori e misurare visite, pagine viste e contatti in forma aggregata</td><td>2 anni</td></tr>'
    if mkt: righe += '<tr><td>_fbp</td><td>Marketing (solo con consenso)</td><td>Meta Platforms Ireland Ltd – Pixel di Meta</td><td>Misurare l\'efficacia delle campagne su Facebook e Instagram e mostrare annunci pertinenti</td><td>3 mesi</td></tr>'
    if stat or mkt:
        cosa = ("<p>Questo sito usa cookie <strong>tecnici</strong>, sempre attivi, e, <strong>solo se dai il consenso</strong>, cookie "
                + " e ".join(x for x in (("<strong>statistici</strong> (Google Analytics 4)" if stat else ""), ("<strong>di marketing</strong> (Pixel di Meta)" if mkt else "")) if x)
                + ". Finché non accetti, questi strumenti non vengono caricati e non ricevono alcun dato.</p>")
        consenso = """<h2>3. Il consenso</h2><p>Gli strumenti tecnici non richiedono consenso (art. 122 del Codice privacy, D.Lgs. 196/2003, e Linee guida del Garante privacy del 10 giugno 2021). Per gli altri, alla prima visita compare un banner con cui puoi:</p>
<ul><li><strong>accettare tutti</strong> i cookie;</li><li><strong>rifiutarli</strong>, con il pulsante “Rifiuta” o chiudendo il banner con la X: in questo caso restano attivi solo quelli tecnici;</li><li><strong>scegliere</strong> categoria per categoria con “Personalizza”.</li></ul>
<p>Scorrere la pagina o continuare la navigazione non vale come consenso. La tua scelta resta memorizzata per 6 mesi, poi te la richiediamo. Puoi cambiarla o ritirare il consenso in qualsiasi momento con il link <button type="button" class="link-btn" data-cookie-prefs>Preferenze cookie</button>, che trovi anche in fondo a ogni pagina.</p>"""
        ga = """<h2>4. Google Analytics 4</h2><p>Usiamo Google Analytics 4, servizio di Google Ireland Ltd, per sapere quante persone visitano il sito, da quali pagine e se ci contattano (per esempio con un clic su “Chiama ora”, su WhatsApp o sull'invio del modulo). I dati sono aggregati: GA4 non registra l'indirizzo IP completo e non li usiamo per identificarti. Abbiamo disattivato la condivisione dei dati con Google per fini pubblicitari e la conservazione è impostata a 14 mesi. Google può trattare dati negli Stati Uniti, con le garanzie dell'EU-US Data Privacy Framework. Informativa di Google: <a href="https://policies.google.com/privacy?hl=it" target="_blank" rel="noopener">policies.google.com/privacy</a>.</p>""" if stat else ""
        px = """<h2>Pixel di Meta</h2><p>Il Pixel di Meta Platforms Ireland Ltd ci permette di misurare le visite arrivate dalle nostre campagne su Facebook e Instagram e di mostrare annunci a chi ha già visitato il sito. Meta tratta questi dati anche come titolare autonomo, secondo la propria informativa: <a href="https://www.facebook.com/privacy/policy/" target="_blank" rel="noopener">facebook.com/privacy/policy</a>.</p>""" if mkt else ""
    else:
        cosa = "<p>Questo sito <strong>non installa cookie di profilazione, pubblicitari o di statistica</strong>, né cookie di terze parti.</p>"
        consenso = "<h2>3. Serve il consenso?</h2><p>No. Gli strumenti tecnici non richiedono il consenso (art. 122 del Codice privacy e Linee guida del Garante del 10 giugno 2021). Per questo il sito non mostra il banner dei cookie.</p>"
        ga = px = ""
    body = page_hero("Cookie policy", "Come il sito usa cookie e tecnologie simili.", [("cookie-policy.html", "Cookie policy")]) + f"""
<section class="s"><div class="wrap article">
<p class="meta">Ultimo aggiornamento: {AGG}</p>
<h2>1. Cosa sono i cookie</h2><p>I cookie sono piccoli file di testo che un sito salva nel tuo browser. Strumenti simili, come il local storage e il session storage, funzionano in modo analogo. Possono essere <strong>tecnici</strong>, cioè necessari al funzionamento del sito, oppure <strong>statistici</strong> e <strong>di marketing</strong>, che misurano la navigazione o servono a mostrare pubblicità.</p>
<h2>2. Quali cookie usa questo sito</h2>{cosa}
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Nome</th><th>Tipo</th><th>Fornitore</th><th>Scopo</th><th>Durata</th></tr></thead><tbody>{righe}</tbody></table></div>
<p>I caratteri tipografici del sito sono caricati dal nostro server, non da servizi esterni.</p>
{consenso}{ga}{px}
<h2>Link a servizi esterni</h2><p>Nel sito ci sono link e pulsanti verso WhatsApp, Google Maps, Facebook e Instagram. Finché non li clicchi, questi servizi non vengono caricati. Se li apri, passi sul loro sito o app e valgono le loro informative.</p>
<h2>Gestire i cookie dal browser</h2><p>Puoi anche cancellare o bloccare cookie e dati dei siti dalle impostazioni del browser (Chrome, Safari, Firefox, Edge).</p>
<h2>Contatti</h2><p>Titolare: {TIT()}. Per il trattamento dei dati personali leggi la <a href="privacy.html">Privacy policy</a>.</p>
</div></section>"""
    return layout("cookie-policy.html", "Cookie policy | Ceravolo Infissi", "Cookie policy del sito Ceravolo Infissi: cookie tecnici e, solo con consenso, statistici.", body, noindex=True)

def note_legali():
    body = page_hero("Note legali", "Dati aziendali e condizioni d'uso del sito.", [("note-legali.html", "Note legali")]) + f"""
<section class="s"><div class="wrap article">
<p class="meta">Ultimo aggiornamento: {AGG}</p>
<h2>1. Dati aziendali</h2>
<p><strong>{SITE['legal']}</strong><br>Ditta individuale – titolare: {SITE['titolare']}<br>Sede e officina: {SITE['street']}, {SITE['cap']} {SITE['city']} ({SITE['prov']})<br>Partita IVA: {SITE['piva']}<br>Iscrizione REA: {SITE['rea']} (Camera di commercio di Torino)<br>Email: <a href="mailto:{SITE['email']}">{SITE['email']}</a><br>Telefono: <a href="{TEL_LINK}">{SITE['tel']}</a> · WhatsApp: <a href="{WA_LINK}" target="_blank" rel="noopener">{SITE['wa']}</a></p>
<h2>2. Contenuti del sito</h2><p>Le informazioni pubblicate su prodotti, materiali e lavorazioni hanno scopo informativo. Non costituiscono un'offerta al pubblico ai sensi dell'art. 1336 del Codice civile: caratteristiche, prestazioni e prezzi di ogni serramento sono definiti nel preventivo scritto, dopo il sopralluogo.</p>
<p>Le foto della sezione Lavori realizzati e delle pagine dedicate ai comuni mostrano lavori eseguiti da noi. Alcune immagini nelle pagine dei prodotti sono illustrative e servono a mostrare la tipologia di prodotto.</p>
<h2>3. Proprietà intellettuale</h2><p>Testi, foto, logo e grafica di questo sito appartengono a Ceravolo Infissi o sono usati con autorizzazione. Non è consentito copiarli, riprodurli o usarli a fini commerciali senza il nostro consenso scritto. Puoi condividere i link alle pagine liberamente.</p>
<h2>4. Responsabilità</h2><p>Curiamo con attenzione i contenuti del sito, ma non possiamo garantire che siano sempre completi e privi di errori. Non rispondiamo dei contenuti dei siti esterni raggiungibili tramite link.</p>
<h2>5. Privacy e cookie</h2><p>Il trattamento dei dati personali è descritto nella <a href="privacy.html">Privacy policy</a>. L'uso dei cookie è descritto nella <a href="cookie-policy.html">Cookie policy</a>.</p>
<h2>6. Legge applicabile</h2><p>Il sito e queste note sono regolati dalla legge italiana. Per i consumatori resta competente il foro del luogo di residenza o domicilio, come previsto dal Codice del consumo (D.Lgs. 206/2005).</p>
</div></section>"""
    return layout("note-legali.html", "Note legali | Ceravolo Infissi", "Note legali e dati aziendali di Ceravolo Infissi di Ceravolo Giuseppe Agostino, Alpignano (TO). P.IVA 00953850799.", body, noindex=True)

def produzione():
    slug = "produzione-infissi-torino.html"
    crumbs = [(slug, "Produzione diretta")]
    faqs = [("Cosa vuol dire comprare infissi dal produttore?","Che il serramento viene progettato, costruito e installato dalla stessa azienda. Non ci sono rivenditori o agenti in mezzo: parli con chi lo fa, e chi lo fa è anche chi lo installa e lo assiste negli anni."),
            ("Comprare dal produttore costa meno?","Senza passaggi intermedi il prezzo non deve coprire i margini di un rivenditore. Ma il vantaggio più grande è un altro: misure, materiali e posa sono sotto il controllo di un solo responsabile."),
            ("Dove producete i vostri infissi?","Nella nostra officina in Via dei Ronchi 51/B ad Alpignano, alle porte di Torino. Da qui partono i serramenti che installiamo a Torino e in provincia."),
            ("Posso vedere dove vengono fatti i miei serramenti?","Sì. Su appuntamento puoi venire in officina, vedere profili e campioni e parlare direttamente con chi realizzerà le tue finestre.")]
    fasi = [(LAB_MAG, "Scegliamo e stocchiamo i profili"), (TRONC, "Tagliamo i profili su misura"), (TELAI_BLU, "Assembliamo telai e ante"), (PINO_POSA, "Installiamo con il nostro personale")]
    gal = "".join(f'<figure>{pic(x,"r34",sizes="(max-width:640px) 100vw, 25vw")}<figcaption><strong>{i}.</strong> {t}</figcaption></figure>' for i,(x,t) in enumerate(fasi,1))
    body = page_hero("Produzione diretta di infissi a Torino: dalla nostra officina a casa tua",
                     "Non rivendiamo serramenti fatti da altri: li produciamo noi, su misura, nella nostra officina di Alpignano dal 1994, e li installiamo con il nostro personale.", crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Produttori, non rivenditori</h2>
<p>Molte aziende che vendono infissi a Torino sono <strong>rivenditori</strong>: prendono le misure, ordinano i serramenti a una fabbrica e affidano la posa a squadre esterne. Ogni passaggio aggiunge un intermediario, un margine e un rischio di errore.</p>
<p>Ceravolo Infissi è un <strong>produttore diretto</strong>. Tagliamo, assembliamo e rifiniamo i serramenti nella nostra officina di <a href="infissi-alpignano.html">Alpignano</a>, a pochi chilometri da Torino, e li installiamo noi. Chi ti fa il preventivo, chi costruisce la finestra e chi la monta lavorano nella stessa azienda.</p>
<h2 style="font-size:1.35rem;margin-top:1.2em">Cosa cambia per te</h2>
<ul class="check"><li><strong>Prezzo di fabbrica</strong>, senza i margini di rivenditori e agenti.</li>
<li><strong>Misure esatte</strong>: le prendiamo noi e le usiamo noi in produzione.</li>
<li><strong>Un solo responsabile</strong>, dal sopralluogo alla posa.</li>
<li><strong>Assistenza tecnica continua</strong>: chi ha costruito il serramento sa come regolarlo e ripararlo, anche dopo anni.</li>
<li><strong>Soluzioni su misura</strong> anche per aperture fuori standard, archi e grandi vetrate.</li></ul>
<p><a class="btn btn-primary" href="#sopralluogo">{CALI} Richiedi sopralluogo</a></p></div>
<div>{pic(PINO_LAB,'r43')}<div style="height:16px"></div>{pic(LAB1,'r43')}</div>
</div></section>
<section class="s alt"><div class="wrap">
<div class="center intro"><span class="kicker">Come nasce un serramento</span><h2>Dalla barra di alluminio alla finestra installata</h2></div>
<div class="grid g4 gallery steps-gal">{gal}</div>
<p class="center" style="margin-top:28px">Scopri i nostri serramenti in <a href="infissi-alluminio-torino.html">alluminio</a>, <a href="infissi-legno-alluminio-torino.html">legno-alluminio</a> e <a href="infissi-pvc-torino.html">PVC</a>, e le nostre <a href="persiane-scuri-oscuranti-torino.html">persiane e scuri</a>. Scopri i <a href="lavori-realizzati.html">lavori realizzati</a> a Torino e in provincia.</p>
</div></section>
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Domande frequenti sulla produzione diretta</h2>{faq_html(faqs)}
<p style="margin-top:20px">Approfondisci: <a href="produttore-infissi-o-rivenditore.html">produttore di infissi o rivenditore, che differenza c'è?</a></p></div>
<div class="card form-hl" id="sopralluogo"><span class="form-tag">{CALI} Gratuito e senza impegno</span>{lead_form()}</div>
</div></section>"""
    return layout(slug, "Produzione infissi Torino | Produttore diretto dal 1994 – Ceravolo",
                  "Produzione diretta di infissi su misura per Torino e provincia: officina propria ad Alpignano dal 1994, prezzo di fabbrica, posa e assistenza senza intermediari.",
                  body, crumbs=crumbs, schema=faq_schema(faqs))

# ------------------------------------------------------------------ AREA PROFESSIONISTI (bozza)
SCHEDE = [  # per ora tutte su richiesta; quando arrivano i PDF: pdf="assets/schede/....pdf" e i dati
    dict(nome="Alluminio a taglio termico", sotto="Sistema base: battente, anta-ribalta, scorrevole", pdf=None, dati=[]),
    dict(nome="Alluminio minimale", sotto="Profili sottili e grandi vetrate", pdf=None, dati=[]),
    dict(nome="Legno-alluminio", sotto="Legno dentro, alluminio fuori", pdf=None, dati=[]),
    dict(nome="PVC", sotto="Isolamento e convenienza", pdf=None, dati=[]),
]

def scheda_links(nome=None):
    from urllib.parse import quote
    oggetto = "Richiesta scheda tecnica" + (f" – {nome}" if nome else "")
    corpo = f"Buongiorno, sono un professionista e vorrei ricevere la scheda tecnica{(' del sistema ' + nome) if nome else ' dei vostri sistemi'}.\n\nNome:\nStudio:\nTelefono:\n"
    mail = f"mailto:{SITE['email']}?subject={quote(oggetto)}&body={quote(corpo)}"
    wa = WA_LINK + "?text=" + quote(f"Buongiorno, sono un professionista e vorrei ricevere la scheda tecnica{(' del sistema ' + nome) if nome else ' dei vostri sistemi'}.")
    return mail, wa

def professionisti():
    slug = "serramenti-architetti-geometri-torino.html"
    crumbs = [(slug, "Architetti e geometri")]
    faqs = [("Lavorate su capitolato o su progetto dello studio?","Sì. Puoi inviarci il progetto in DWG, DXF o PDF, oppure le foto e le misure indicative: lo studiamo in officina e ti mandiamo un preventivo voce per voce, aperture per aperture."),
            ("Che file posso inviarvi?",f"DWG e DXF per piante, prospetti e abachi dei serramenti, PDF per capitolati e computi, foto per i rilievi in cantiere. Puoi caricarli direttamente dal modulo di questa pagina, oppure inviarceli via email a <a href=\"mailto:{SITE['email']}\">{SITE['email']}</a> o su <a href=\"{WA_LINK}\">WhatsApp</a>."),
            ("Fate sopralluoghi e rilievi in cantiere?","Sì. Prima della produzione veniamo in cantiere a verificare le misure dei fori finiti, così il serramento arriva esatto e la posa non riserva sorprese."),
            ("Fornite i valori di trasmittanza per le pratiche di detrazione?","Sì: per ogni serramento indichiamo la trasmittanza (Uw) e consegniamo la documentazione tecnica necessaria alle pratiche. Trovi un riepilogo delle agevolazioni nella nostra <a href=\"bonus-infissi-2027-torino.html\">guida al bonus infissi 2027</a>."),
            ("Realizzate serramenti fuori standard?","Sì, essendo produttori lavoriamo su misura: archi, grandi vetrate, scorrevoli, forme speciali e serramenti per edifici storici con vincoli estetici."),
            ("Lavorate anche fuori dalla provincia di Torino?","Sì. Oltre a Torino e provincia seguiamo cantieri in tutto il Piemonte, dalle Langhe al Monferrato, dal Cuneese al Biellese, fino alle località di montagna come Sestriere, e anche in Valle d'Aosta. E, a seconda del progetto, lavoriamo anche più lontano: abbiamo realizzato cantieri a Lecco, in Toscana e perfino a Nizza, in Francia. Raccontaci il tuo progetto e valutiamo insieme tempi e logistica.")]
    def scheda(x):
        rows = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in x["dati"])
        tab = f'<table class="tbl sk-tbl">{rows}</table>' if rows else '<p class="sk-note">Sezioni, trasmittanza e tipologie di apertura: ti inviamo la scheda completa.</p>'
        if x["pdf"]:
            return f'<div class="card sk"><span class="sk-tag">PDF</span><h3>{esc(x["nome"])}</h3><p class="sk-sub">{esc(x["sotto"])}</p>{tab}<a class="btn btn-primary" href="{x["pdf"]}" download>Scarica la scheda</a></div>'
        mail, wa = scheda_links(x["nome"])
        return (f'<div class="card sk"><span class="sk-tag">Su richiesta</span><h3>{esc(x["nome"])}</h3><p class="sk-sub">{esc(x["sotto"])}</p>{tab}'
                f'<div class="sk-btns"><a class="btn btn-outline" href="{mail}">Via email</a><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener" aria-label="Richiedi la scheda {esc(x["nome"])} su WhatsApp">{WAI()} WhatsApp</a></div></div>')
    schede = "".join(scheda(x) for x in SCHEDE)
    opts = "".join(f"<option>{c}</option>" for c in COMUNI + AREE_PIEMONTE) + "<option>Altro comune della provincia</option><option>Altra zona del Piemonte</option>"
    ruoli = "".join(f"<option>{r}</option>" for r in ["Architetto", "Geometra", "Ingegnere", "Impresa edile", "Interior designer", "Altro"])
    tipi = "".join(f"<option>{r}</option>" for r in ["Ristrutturazione", "Nuova costruzione", "Sostituzione serramenti", "Edificio storico / vincolato", "Commerciale / uffici"])
    mat = "".join(f"<option>{r}</option>" for r in ["Alluminio a taglio termico", "Alluminio minimale", "Legno-alluminio", "PVC", "Legno", "Da valutare insieme"])
    form = f"""<form class="pform" id="pform" novalidate>
<h2 style="font-size:1.3rem">Invia il tuo progetto</h2>
<p style="font-size:.95rem;color:var(--muted)">Carica i file del progetto o le foto del cantiere: li studiamo in officina e ti rispondiamo con un preventivo dettagliato. Puoi anche chiederci le schede tecniche dei sistemi che ti interessano.</p>
<div class="two"><div class="row"><label for="p-nome">Nome e cognome</label><input id="p-nome" name="nome" autocomplete="name" required></div>
<div class="row"><label for="p-studio">Studio / impresa</label><input id="p-studio" name="studio" autocomplete="organization"></div></div>
<div class="two"><div class="row"><label for="p-ruolo">Sei</label><select id="p-ruolo" name="ruolo">{ruoli}</select></div>
<div class="row"><label for="p-com">Comune del cantiere</label><select id="p-com" name="comune">{opts}</select></div></div>
<div class="two"><div class="row"><label for="p-mail">Email</label><input id="p-mail" name="email" type="email" autocomplete="email" required></div>
<div class="row"><label for="p-tel">Telefono</label><input id="p-tel" name="telefono" type="tel" autocomplete="tel" required></div></div>
<div class="two"><div class="row"><label for="p-tipo">Tipo di intervento</label><select id="p-tipo" name="intervento">{tipi}</select></div>
<div class="row"><label for="p-mat">Materiale</label><select id="p-mat" name="materiale">{mat}</select></div></div>
<div class="row"><label for="p-dwg">File di progetto <span class="hint">DWG, DXF o PDF</span></label><input id="p-dwg" name="progetto" type="file" accept=".dwg,.dxf,.pdf" multiple></div>
<div class="row"><label for="p-foto">Foto del cantiere <span class="hint">anche più di una</span></label><input id="p-foto" name="foto" type="file" accept="image/*" multiple></div>
<div class="row"><label for="p-msg">Note</label><textarea id="p-msg" name="messaggio" rows="3" placeholder="Es. 14 aperture, villa in ristrutturazione, consegna prevista a primavera"></textarea></div>
<div class="hp" aria-hidden="true"><label>Sito web<input name="sito" tabindex="-1" autocomplete="off"></label></div>
<div class="row privacy"><input type="checkbox" id="p-pr" required><label for="p-pr" style="font-weight:400">Ho letto l'<a href="privacy.html">informativa privacy</a>.</label></div>
<button class="btn btn-primary" type="submit">Invia il progetto</button>
<p class="pf-msg" role="status" aria-live="polite"></p>
<p class="alt">Preferisci parlarne a voce? Chiama il <a href="{TEL_LINK}">{SITE['tel']}</a></p>
</form>
<script>
(function(){{var f=document.getElementById('pform'),m=f.querySelector('.pf-msg'),ENDPOINT={json.dumps(SITE.get('upload_endpoint',''))};
document.querySelectorAll('[data-scheda]').forEach(function(a){{a.addEventListener('click',function(){{var t=document.getElementById('p-msg');if(t&&!t.value)t.value='Vorrei ricevere la scheda tecnica: '+a.dataset.scheda+'.';}});}});
function b64(file){{return new Promise(function(ok,ko){{var r=new FileReader();r.onload=function(){{ok({{name:file.name,type:file.type||'application/octet-stream',data:r.result.split(',')[1]}});}};r.onerror=ko;r.readAsDataURL(file);}});}}
f.addEventListener('submit',function(e){{e.preventDefault();
 if(!f.checkValidity()){{f.reportValidity();return;}}
 var files=[].slice.call(f.querySelector('#p-dwg').files).concat([].slice.call(f.querySelector('#p-foto').files));
 var tot=files.reduce(function(s,x){{return s+x.size;}},0);
 if(tot>20*1024*1024){{m.textContent='I file superano 20 MB in totale: carica i più importanti e incolla nelle note un link WeTransfer o Drive per gli altri.';return;}}
 if(!ENDPOINT){{m.textContent='Bozza: il caricamento dei file non è ancora collegato.';return;}}
 m.textContent='Invio in corso…';
 Promise.all(files.map(b64)).then(function(list){{var d={{}};new FormData(f).forEach(function(v,k){{if(typeof v==='string')d[k]=v;}});d.files=list;
  return fetch(ENDPOINT,{{method:'POST',headers:{{'Content-Type':'text/plain;charset=utf-8'}},body:JSON.stringify(d)}});}})
 .then(function(r){{return r.json();}}).then(function(j){{if(!j||!j.ok)throw new Error('ko');m.textContent='Grazie! Abbiamo ricevuto il progetto: ti ricontattiamo a breve.';f.reset();if(window.cvTrack)cvTrack('generate_lead',{{form:'professionisti'}});}})
 .catch(function(){{m.textContent='Invio non riuscito. Riprova o scrivici a {SITE["email"]}.';}});
}});}})();
</script>"""
    mail_all, wa_all = scheda_links()
    richiesta = f"""<h2 style="font-size:1.3rem">Richiedi le schede tecniche</h2>
<p>Scrivici quali sistemi ti interessano: ti inviamo le schede tecniche con sezioni e valori di trasmittanza, pronte per il capitolato.</p>
<div class="sk-btns"><a class="btn btn-primary" href="{mail_all}">Richiedi via email</a><a class="btn btn-wa" href="{wa_all}" target="_blank" rel="noopener">{WAI()} Richiedi su WhatsApp</a></div>
<h3 style="margin-top:26px">Hai già un progetto?</h3>
<p>Mandaci i file DWG, DXF o PDF, oppure le foto del cantiere, a <a href="mailto:{SITE['email']}">{SITE['email']}</a> o su WhatsApp al <a href="{WA_LINK}">{SITE['wa']}</a>: lo studiamo in officina e ti rispondiamo con un preventivo dettagliato.</p>
<p class="alt" style="margin-top:14px">Preferisci parlarne a voce? Chiama il <a href="{TEL_LINK}">{SITE['tel']}</a></p>"""
    body = page_hero("Serramenti su misura per architetti, geometri e progettisti a Torino",
                     "Un produttore diretto per i tuoi progetti: schede tecniche, valori di trasmittanza, invio dei file DWG e rilievo in cantiere. Dalla nostra officina di Alpignano a Torino, provincia e in tutto il Piemonte.", crumbs) + f"""
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Un serramentista che parla la tua lingua</h2>
<p>Quando progetti una ristrutturazione o una nuova costruzione ti serve un fornitore che legga il progetto, rispetti le scelte architettoniche e consegni serramenti esatti al millimetro. Ceravolo Infissi produce su misura nella propria <a href="produzione-infissi-torino.html">officina di Alpignano</a> dal 1994: chi studia il tuo abaco è lo stesso che costruisce e installa i serramenti.</p>
<ul class="check"><li><strong>Un solo interlocutore</strong>, dal preventivo alla posa, senza rivenditori in mezzo.</li>
<li><strong>Schede tecniche e valori Uw</strong> da inserire nel capitolato e nelle pratiche.</li>
<li><strong>File DWG, DXF e foto</strong>: carichi il progetto così com'è dal modulo, con un clic.</li>
<li><strong>Rilievo in cantiere</strong> sui fori finiti prima della produzione.</li>
<li><strong>Fuori standard</strong>: archi, grandi vetrate, scorrevoli, profili minimali, edifici vincolati.</li>
<li><strong>Posa del nostro personale</strong> e <a href="assistenza.html">assistenza tecnica continua</a>.</li></ul>
<p class="btn-row"><a class="btn btn-primary" href="#invia-progetto">Invia il tuo progetto</a><a class="btn btn-outline" href="#schede">Schede tecniche</a></p></div>
<div>{pic(PINO_LAB,'r43')}<div style="height:16px"></div>{pic(TELAI_BLU,'r43')}</div>
</div></section>
<section class="s alt" id="schede"><div class="wrap">
<div class="center intro"><span class="kicker">Area tecnica</span><h2>Schede tecniche dei nostri sistemi</h2><p>Sezioni, trasmittanze e tipologie di apertura dei serramenti che produciamo, pronte per il capitolato. Richiedile via email o WhatsApp: te le inviamo noi.</p></div>
<div class="grid g4 sk-grid">{schede}</div>
</div></section>
<section class="s"><div class="wrap split" style="align-items:start">
<div><h2>Per geometri e pratiche di detrazione</h2>
<p>Nelle ristrutturazioni con detrazione fiscale servono dati precisi: per ogni serramento indichiamo la <strong>trasmittanza termica (Uw)</strong> e forniamo la documentazione tecnica richiesta per la pratica. Lavoriamo spesso su condomini, case indipendenti e cascine in cui il geometra coordina più lavorazioni: ti diamo tempi chiari e un referente unico.</p>
<p>Approfondisci nella nostra <a href="bonus-infissi-2027-torino.html">guida al bonus infissi 2027</a>.</p>
<h2 style="margin-top:1.2em">Dove lavoriamo</h2>
<p>Seguiamo cantieri a <a href="infissi-torino.html">Torino</a> e in tutta la provincia, da <a href="infissi-rivoli.html">Rivoli</a> a <a href="infissi-pianezza.html">Pianezza</a>, da <a href="infissi-venaria-reale.html">Venaria</a> a <a href="infissi-cirie.html">Ciriè</a>, oltre alle <a href="infissi-langhe.html">Langhe</a> e al <a href="infissi-monferrato.html">Monferrato</a>. E lavoriamo in tutto il Piemonte, dal Cuneese al Biellese, fino alle località di montagna come Sestriere, e anche in Valle d'Aosta: concordiamo insieme tempi e logistica del cantiere.</p>
<h2 style="margin-top:1.2em">Domande frequenti</h2>{faq_html(faqs)}</div>
<div class="card form-hl" id="invia-progetto"><span class="form-tag">{CALI} Preventivo gratuito su progetto</span>{form if ARCH_UPLOAD else richiesta}</div>
</div></section>{cta_band("Hai un progetto in corso? Parliamone.", "Caricalo dal modulo, mandacelo via email o WhatsApp, oppure chiamaci: ti rispondiamo noi, dall'officina.")}"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Serramenti su misura per architetti, geometri e progettisti",
           "serviceType": "Produzione e posa di serramenti su progetto", "provider": {"@type": "LocalBusiness", "name": SITE["name"], "url": BASE_URL + "/"},
           "audience": {"@type": "BusinessAudience", "audienceType": "Architetti, geometri, ingegneri, imprese edili"},
           "areaServed": [{"@type": "AdministrativeArea", "name": "Città metropolitana di Torino"}, {"@type": "AdministrativeArea", "name": "Piemonte"}]}
    return layout(slug, "Serramenti per architetti e geometri a Torino | Ceravolo Infissi",
                  "Serramenti su misura per architetti, geometri e imprese a Torino e in tutto il Piemonte: schede tecniche, valori Uw, invio file DWG e foto, rilievo in cantiere. Produttore dal 1994.",
                  body, crumbs=crumbs, schema=[faq_schema(faqs), svc])

def notfound():
    body = page_hero("Pagina non trovata", "La pagina che cerchi non esiste o è stata spostata.", [("404.html", "404")]) + f"""
<section class="s"><div class="wrap center"><p><a class="btn btn-primary" href="index.html">Torna alla home</a> &nbsp; <a class="btn btn-outline" href="contatti.html">Contattaci</a></p></div></section>"""
    return layout("404.html", "Pagina non trovata | Ceravolo Infissi", "Pagina non trovata.", body, noindex=True)

# ------------------------------------------------------------------ BUILD
def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    here = os.path.dirname(os.path.abspath(__file__))
    for f in ("style.css", "main.js", "logo.png"):
        shutil.copy(os.path.join(here, "assets", f), os.path.join(OUT, "assets", f))
    shutil.copytree(os.path.join(here, "assets", "fonts"), os.path.join(OUT, "assets", "fonts"))
    for d in ("og", "icons"):
        shutil.copytree(os.path.join(here, "assets", d), os.path.join(OUT, "assets", d))
    shutil.copy(os.path.join(here, "assets", "favicon.ico"), os.path.join(OUT, "favicon.ico"))
    shutil.copytree(os.path.join(here, "assets", "img"), os.path.join(OUT, "assets", "img"), ignore=shutil.ignore_patterns("meta.json"))
    if os.path.isdir(os.path.join(here, "img")):
        shutil.copytree(os.path.join(here, "img"), os.path.join(OUT, "img"))
    pages = {"index.html": home(), "prodotti.html": prodotti(), "zone-servite.html": zone_hub(),
             "lavori-realizzati.html": lavori(), "assistenza.html": assistenza(), "riparazione-infissi-torino.html": riparazione(), "sostituzione-serratura-porta-blindata-torino.html": serrature(), "chi-siamo.html": chi_siamo(),
             "contatti.html": contatti(), "produzione-infissi-torino.html": produzione(), "blog.html": blog(), "privacy.html": privacy(), "cookie-policy.html": cookie_policy(), "note-legali.html": note_legali(), "404.html": notfound()}
    if ARCH: pages["serramenti-architetti-geometri-torino.html"] = professionisti()
    for p in PRODUCTS: pages[p["slug"]] = product_page(p)
    for z in ZONES: pages[z["slug"]] = zone_page(z)
    for p in POSTS: pages[p["slug"]] = post_page(p)
    for name, content in pages.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh: fh.write(content)
    # sitemap + robots
    urls = [n for n in pages if n not in ("404.html", "privacy.html", "cookie-policy.html", "note-legali.html")]
    prio = lambda n: "1.0" if n == "index.html" else ("0.9" if n in [p["slug"] for p in PRODUCTS] else "0.8")
    sm = "".join(f"<url><loc>{BASE_URL}/{'' if n=='index.html' else n}</loc><lastmod>{TODAY}</lastmod><priority>{prio(n)}</priority></url>" for n in urls)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    if LIVE:
        open(os.path.join(OUT, "CNAME"), "w").write(BASE_URL.split("//")[1] + "\n")
        open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"{len(pages)} pagine generate in {OUT}")

if __name__ == "__main__":
    main()
