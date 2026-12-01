"""SEO pass for usefulagents.net. Safe to re-run: run it after build.py (build.py calls it at the end).
Adds canonical, reciprocal hreflang, meta descriptions, Open Graph/Twitter tags, JSON-LD,
noindex on archived legal versions, and writes sitemap.xml, robots.txt and llms.txt."""
import re, json, html, pathlib, subprocess, datetime
ROOT = pathlib.Path(__file__).resolve().parent
SITE = 'https://usefulagents.net'
ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'Useful Agents', 'url': SITE + '/',
       'logo': SITE + '/assets/logo.svg', 'email': 'support@usefulagents.net'}

# en path, fr path, en title (None = keep), en description, fr title, fr description, og image key, sitemap priority
PAGES = [
 ('/', '/fr/', None,
  'Useful Agents makes plugins for Claude and ChatGPT that apply proven professional methods to your work. First product: an AI business plan generator for founders.',
  'Useful Agents · Agents d’IA pour Claude et ChatGPT',
  'Useful Agents conçoit des plugins pour Claude et ChatGPT qui appliquent des méthodes éprouvées à votre travail. Premier produit : un plan d’affaires par IA pour fondateurs.',
  'founders', '1.0'),
 ('/founders/', '/fr/fondateurs/',
  'AI Business Plan Generator for Claude & ChatGPT | Useful Agents',
  '11 research-backed founder skills plus a complete, investor-ready business plan in Word with 30 charts. Works with Claude and ChatGPT. Free, or US$49 once.',
  'Plan d’affaires par IA pour Claude et ChatGPT | Useful Agents',
  '11 compétences fondées sur la recherche et un plan d’affaires complet dans Word, avec 30 graphiques. Pour Claude et ChatGPT. Gratuit, ou 49 $ US une fois.',
  'founders', '0.9'),
 ('/foundations.html', '/fr/fondements.html', None,
  'The entrepreneurship and strategy frameworks behind each Useful Agents for Founders skill: market sizing, business models, go-to-market, finance and pitching.',
  None,
  'Les cadres d’entrepreneuriat et de stratégie derrière chaque compétence de Useful Agents pour les fondateurs : marché, modèle d’affaires, finances, pitch.',
  'founders', '0.7'),
 ('/start.html', '/fr/demarrer.html', None,
  'First prompts to try with Useful Agents for Founders in Claude or ChatGPT: brief it like an advisor and get market, runway, pitch and business plan answers.',
  None,
  'Premières questions à poser à Useful Agents pour les fondateurs dans Claude ou ChatGPT : présentez votre projet comme à un conseiller.',
  'founders', '0.6'),
 ('/faq.html', '/fr/faq.html', None,
  'Answers about Useful Agents for Founders: what you need, Claude and ChatGPT support, French edition, pricing, updates, refunds and support.',
  None,
  'Réponses sur Useful Agents pour les fondateurs : prérequis, Claude et ChatGPT, édition française, prix, mises à jour, remboursements et soutien.',
  'founders', '0.6'),
 ('/legal/terms.html', '/fr/legal/conditions.html', None, 'Product terms for Useful Agents for Founders.', None, 'Conditions du produit Useful Agents pour les fondateurs.', None, '0.2'),
 ('/legal/license.html', '/fr/legal/licence.html', None, 'Licence for the full edition of Useful Agents for Founders.', None, 'Licence de l’édition complète de Useful Agents pour les fondateurs.', None, '0.2'),
 ('/legal/free-edition-license.html', '/fr/legal/licence-edition-gratuite.html', None, 'Licence for the free edition of Useful Agents for Founders.', None, 'Licence de l’édition gratuite de Useful Agents pour les fondateurs.', None, '0.2'),
 ('/legal/privacy.html', '/fr/legal/confidentialite.html', None, 'How Useful Agents handles personal information on usefulagents.net and at purchase.', None, 'Comment Useful Agents traite les renseignements personnels sur usefulagents.net et à l’achat.', None, '0.2'),
 ('/legal/notices.html', '/fr/legal/avis-de-tiers.html', None, 'Third-party notices for Useful Agents for Founders.', None, 'Avis de tiers pour Useful Agents pour les fondateurs.', None, '0.1'),
 ('/legal/versions.html', '/fr/legal/versions.html', None, 'Past versions of the Useful Agents terms and policies.', None, 'Versions antérieures des conditions et politiques de Useful Agents.', None, '0.1'),
]
OG = {'founders': {'en': SITE + '/img/og-founders-en.jpg', 'fr': SITE + '/img/og-founders-fr.jpg'}}

def file_of(url): return ROOT / (url.lstrip('/') + ('index.html' if url.endswith('/') else ''))
def esc(s): return html.escape(s, quote=True)
def lastmod(p):
    try: return subprocess.check_output(['git', 'log', '-1', '--format=%cs', '--', str(p)], cwd=ROOT, text=True).strip() or None
    except Exception: return None

def faq_ld(s):
    # hand-built accordion (Nov 30, 2026); falls back to the old <p><strong>Q</strong> A</p> layout
    qa = re.findall(r'<summary>(.*?)</summary><div class="a">(.*?)</div></details>', s, re.S) or re.findall(r'<p><strong>(.*?)</strong>(.*?)</p>', s, re.S)
    clean = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', t.replace(' →', '')))).strip()
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': clean(q),
            'acceptedAnswer': {'@type': 'Answer', 'text': clean(a)}} for q, a in qa if clean(q).endswith('?')]}

def product_ld(lang, url, desc):
    fr = lang == 'fr'
    return {'@type': 'SoftwareApplication', 'name': 'Useful Agents pour les fondateurs' if fr else 'Useful Agents for Founders',
            'url': url, 'description': desc, 'applicationCategory': 'BusinessApplication',
            'operatingSystem': 'Claude, ChatGPT', 'inLanguage': ['en', 'fr'], 'image': OG['founders'][lang],
            'publisher': {'@id': SITE + '/#org'},
            'offers': [{'@type': 'Offer', 'name': 'Édition gratuite' if fr else 'Free edition', 'price': '0', 'priceCurrency': 'USD'},
                       {'@type': 'Offer', 'name': 'Édition complète' if fr else 'Full edition', 'price': '49', 'priceCurrency': 'USD',
                        'availability': 'https://schema.org/InStock'}]}

def process(path, lang, url, alt, title, desc, og, s, extra_ld=None):
    s = re.sub(r'\n?<!-- seo -->.*?<!-- /seo -->', '', s, flags=re.S)
    s = re.sub(r'\n?<(?:link rel="alternate" hreflang|link rel="canonical"|meta (?:property="og:|name="twitter:|name="description"|name="robots"))[^>]*>', '', s)
    if title: s = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', s, count=1, flags=re.S)
    t = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    tags = [f'<meta name="description" content="{esc(desc)}">', f'<link rel="canonical" href="{SITE}{url}">']
    if alt:
        en, fr = (url, alt) if lang == 'en' else (alt, url)
        tags += [f'<link rel="alternate" hreflang="en" href="{SITE}{en}">', f'<link rel="alternate" hreflang="fr" href="{SITE}{fr}">',
                 f'<link rel="alternate" hreflang="x-default" href="{SITE}{en}">']
    if og:
        img = OG[og][lang]
        tags += [f'<meta property="og:type" content="website">', f'<meta property="og:site_name" content="Useful Agents">',
                 f'<meta property="og:locale" content="{"fr_CA" if lang == "fr" else "en_US"}">',
                 f'<meta property="og:url" content="{SITE}{url}">', f'<meta property="og:title" content="{esc(t)}">',
                 f'<meta property="og:description" content="{esc(desc)}">', f'<meta property="og:image" content="{img}">',
                 '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
                 '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{esc(t)}">',
                 f'<meta name="twitter:description" content="{esc(desc)}">', f'<meta name="twitter:image" content="{img}">']
    graph = []
    if url in ('/', '/fr/'):
        graph += [ORG, {'@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': 'Useful Agents',
                        'inLanguage': ['en', 'fr'], 'publisher': {'@id': SITE + '/#org'}}]
    if url in ('/founders/', '/fr/fondateurs/'): graph += [ORG, product_ld(lang, SITE + url, desc)]
    if url in ('/faq.html', '/fr/faq.html'): graph.append(faq_ld(s))
    if extra_ld: graph.append(extra_ld)
    if graph:
        tags.append('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    s = re.sub(r'(</title>)', r'\1\n<!-- seo -->\n' + '\n'.join(tags).replace('\\', r'\\') + '\n<!-- /seo -->', s, count=1)
    # one h1 per page: the FAQ pages open with an h2
    if url in ('/faq.html', '/fr/faq.html') and '<h1' not in s:
        s = re.sub(r'<h2>(FAQ|Foire aux questions)</h2>', r'<h1>\1</h1>', s, count=1)
    path.write_text(s, encoding='utf-8')

def main():
    urls = []
    for en, fr, te, de, tf, df, og, pr in PAGES:
        for lang, url, alt, t, d in (('en', en, fr, te, de), ('fr', fr, en, tf, df)):
            p = file_of(url); process(p, lang, url, alt, t, d, og, p.read_text(encoding='utf-8'))
        urls.append((en, fr, pr))
    import guides
    gp = guides.seo_pages(guides.load())
    for lang, url, alt, desc, ld, pr in gp:
        p = file_of(url); process(p, lang, url, alt, None, desc, 'founders', p.read_text(encoding='utf-8'), ld)
    # archived legal versions: keep reachable, keep out of search
    for p in list(ROOT.glob('legal/20*/*.html')) + list(ROOT.glob('fr/legal/20*/*.html')):
        s = p.read_text(encoding='utf-8')
        if 'name="robots"' not in s:
            p.write_text(s.replace('</title>', '</title>\n<meta name="robots" content="noindex, follow">', 1), encoding='utf-8')
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for en, fr, pr in urls:
        for u in (en, fr):
            lm = lastmod(file_of(u)) or datetime.date.today().isoformat()
            sm += [f'<url><loc>{SITE}{u}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority>',
                   f'  <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>',
                   f'  <xhtml:link rel="alternate" hreflang="fr" href="{SITE}{fr}"/>',
                   f'  <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en}"/></url>']
    for lang, url, alt, desc, ld, pr in gp:
        lm = lastmod(file_of(url)) or datetime.date.today().isoformat()
        sm.append(f'<url><loc>{SITE}{url}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority>')
        if alt:
            en, fr = (url, alt) if lang == 'en' else (alt, url)
            sm += [f'  <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>', f'  <xhtml:link rel="alternate" hreflang="fr" href="{SITE}{fr}"/>',
                   f'  <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en}"/>']
        sm[-1] += '</url>'
    (ROOT / 'sitemap.xml').write_text('\n'.join(sm + ['</urlset>', '']), encoding='utf-8')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')

if __name__ == '__main__': main()
