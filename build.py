#!/usr/bin/env python3
"""Build usefulagents.net static site from project markdown (EN + FR)."""
import re, subprocess, pathlib, html

P = pathlib.Path('/home/claude/gmgwork-site/src')
OUT = pathlib.Path('/home/claude/site')
SITE = 'https://usefulagents.net'
BUY = 'https://www.creem.io/product/prod_1YsTl9XaEpvvkQn0pmUQUA'  # LIVE product
SUPPORT = 'support@usefulagents.net'

def L(name): return (P / f'Entrepreneur_Plugin_Packaging_legal_{name}').read_text()

# doc key: (en src, en path, en title, fr src, fr path, fr title)
DOCS = [
 ('terms',  'en_PRODUCT_TERMS.md', 'legal/terms.html', 'Product Terms',
            'fr_CONDITIONS_DU_PRODUIT.md', 'fr/legal/conditions.html', 'Conditions du produit'),
 ('license','en_LICENSE.txt', 'legal/license.html', 'Licence',
            'fr_LICENCE.txt', 'fr/legal/licence.html', 'Licence'),
 ('free',   'en_FREE_EDITION_LICENSE.txt', 'legal/free-edition-license.html', 'Free Edition Licence',
            'fr_LICENCE_EDITION_GRATUITE.txt', 'fr/legal/licence-edition-gratuite.html', "Licence de l'édition gratuite"),
 ('privacy','en_PRIVACY_POLICY.md', 'legal/privacy.html', 'Privacy Policy',
            'fr_POLITIQUE_DE_CONFIDENTIALITE.md', 'fr/legal/confidentialite.html', 'Politique de confidentialité'),
 ('notices','en_NOTICES.md', 'legal/notices.html', 'Notices',
            'fr_AVIS_DE_TIERS.md', 'fr/legal/avis-de-tiers.html', 'Avis de tiers'),
]
U = {d[0]: (f'{SITE}/{d[2]}', f'{SITE}/{d[5]}') for d in DOCS}

COMMON = {  # EN placeholder -> value ; FR placeholder -> value
 'en': {'[support email]': SUPPORT, '[privacy email]': SUPPORT, '[Website URL]': SITE + '/',
        '[Product Terms URL]': U['terms'][0], '[Privacy Policy URL]': U['privacy'][0],
        '[Licence URL]': U['license'][0], '[Free Edition download URL]': SITE + '/#free',
        '[Past versions URL]': SITE + '/legal/versions.html', '[Reseller name]': 'Creem',
        '[Website host]': 'GitHub, Inc. (GitHub Pages)', '[Website host location]': 'United States', '[Seller legal name]': 'Youssoupha Gueye', '[address]': '4-7305 Rue de Chambéry, Brossard, QC, Canada', '[Founder full name]': 'Youssoupha Gueye', '[effective date]': 'November 29, 2026', '[Reseller buyer terms URL]': 'https://www.creem.io/buyer-terms', '[Reseller location]': 'Estonia (European Union)', '[Business email provider]': 'Zoho Corporation (Zoho Mail)', '[Business email provider location]': 'United States', '[Email service provider]': 'Zoho Corporation (Zoho Mail)', '[Email service provider location]': 'United States'},
 'fr': {'[courriel du soutien]': SUPPORT, '[courriel relatif à la confidentialité]': SUPPORT,
        '[URL du site Web]': SITE + '/fr/', '[URL des Conditions du produit]': U['terms'][1],
        '[URL de la Politique de confidentialité]': U['privacy'][1], '[URL de la licence]': U['license'][1],
        "[URL de téléchargement de l'Édition gratuite]": SITE + '/fr/#gratuit',
        '[URL des versions antérieures]': SITE + '/fr/legal/versions.html', '[nom du revendeur]': 'Creem',
        "[hébergeur du site Web]": 'GitHub, Inc. (GitHub Pages)',
        "[emplacement de l'hébergeur du site Web]": 'États-Unis', '[nom légal du vendeur]': 'Youssoupha Gueye', '[adresse]': '4-7305 Rue de Chambéry, Brossard, QC, Canada', '[nom complet du fondateur]': 'Youssoupha Gueye', "[date d'entrée en vigueur]": '29 novembre 2026', "[URL des conditions d'achat du revendeur]": 'https://www.creem.io/buyer-terms', '[emplacement du revendeur]': 'Estonie (Union européenne)', "[fournisseur de courriel d'entreprise]": 'Zoho Corporation (Zoho Mail)', "[emplacement du fournisseur de courriel d'entreprise]": 'États-Unis', '[fournisseur de services de courriel]': 'Zoho Corporation (Zoho Mail)', '[emplacement du fournisseur de services de courriel]': 'États-Unis'},
}
NB = ' '
PRE = [  # applied before placeholder fill
 (r' ?Québec enterprise number \(NEQ\):\s*\[NEQ, if registered\]\.', ''),
 (r", \[NEQ, if registered\]", ''),
 (r" ?Numéro d'entreprise du Québec \(NEQ\)\s*:\s*\[NEQ, s'il y a immatriculation\]\.", ''),
 (r", \[NEQ, s'il y a immatriculation\]", ''),
 (r'\s?\[default — change if needed\]', ''),
 (r'\s?\[par défaut — à modifier au besoin\]', ''),
]

def fill(text, lang, key=None):
    for a, b in PRE:
        text = re.sub(a, b, text)
    for k, v in COMMON[lang].items():
        text = text.replace(k, v)
    if key:
        other = U[key][1] if lang == 'en' else U[key][0]
        text = text.replace('[French version URL]', other).replace('[URL de la version anglaise]', other)
    return text

def mark(h):
    # highlight any remaining placeholder so nothing unfinished goes unnoticed
    return re.sub(r'\[([^\[\]<>]{2,90})\]', r'<mark class="todo">[\1]</mark>', h)

def linkify(h):
    h = re.sub(r'(?<![">=/])(https://[^\s<)"]+[^\s<).,;"])', r'<a href="\1">\1</a>', h)
    return re.sub(r'(?<![\w:>/])(support@usefulagents\.net)', r'<a href="mailto:\1">\1</a>', h)

def md(text):
    return subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5'], input=text, capture_output=True, text=True, check=True).stdout

T = {
 'en': dict(lang='en', home='/', other_home='/fr/', other='Français', buy='Get Useful Agents for Founders: $49',
            free='Try the free edition', contact='Contact', foot_note=''),
 'fr': dict(lang='fr-CA', home='/fr/', other_home='/', other='English', buy=f'Obtenir Useful Agents pour les fondateurs{NB}: 49{NB}$ US',
            free="Essayer l'édition gratuite", contact='Nous joindre', foot_note=''),
}

def footer(lang):
    t = T[lang]; i = 2 if lang == 'en' else 5; ti = 3 if lang == 'en' else 6
    links = ' · '.join(f'<a href="/{d[i]}">{d[ti]}</a>' for d in DOCS)
    seller = ('Useful Agents · a brand of Youssoupha Gueye' if lang == 'en' else f'Useful Agents · une marque de Youssoupha Gueye') + ' · 4-7305 Rue de Chambéry, Brossard, QC, Canada'
    return (f'<footer><p>{links} · <a href="mailto:{SUPPORT}">{t["contact"]}</a> · '
            f'<a href="#" onclick="gmgCookieSettings(event)">{"Cookie settings" if lang=="en" else "Paramètres des témoins"}</a> · '
            f'<a href="{t["other_home"]}" lang="{"fr" if lang=="en" else "en"}">{t["other"]}</a></p>'
            f'<p>© 2026 {seller}</p>{('<p class="small">'+t["foot_note"]+'</p>') if t["foot_note"] else ''}</footer>')

import hashlib
VER = hashlib.md5((OUT/'assets/style.css').read_bytes()+(OUT/'assets/consent.js').read_bytes()).hexdigest()[:8]

def page(lang, title, body, other_url, desc=''):
    t = T[lang]
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="alternate" hreflang="{'fr' if lang=='en' else 'en'}" href="{other_url}">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v=proof3">
<script src="/assets/consent.js?v=proof3" defer></script><script>(function(){{try{{var k='ua-lang',s=localStorage;document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[lang]');if(a)s.setItem(k,a.getAttribute('lang'))}});var p=location.pathname,m={{'/':'/fr/','/index.html':'/fr/','/founders/':'/fr/fondateurs/','/founders/index.html':'/fr/fondateurs/'}};if(m[p]&&!s.getItem(k)){{var l=(navigator.languages&&navigator.languages[0])||navigator.language||'';if(/^fr\b/i.test(l))location.replace(m[p]+location.search+location.hash)}}}}catch(e){{}}}})();</script></head>
<body><header class="top"><a class="brand" href="{t['home']}">Useful Agents <span class="by">{'for Founders' if lang=='en' else 'pour les fondateurs'}</span></a>
<nav><a href="{'/faq.html' if lang=='en' else '/fr/faq.html'}">FAQ</a><a href="{other_url}" lang="{'fr' if lang=='en' else 'en'}">{t['other']}</a></nav></header>
<main>{body}</main>{footer(lang)}</body></html>'''

def write(rel, s):
    f = OUT / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(mark(s))

# ---------- legal pages ----------
for key, es, ep, et, fs, fp, ft in DOCS:
    for lang, src, path, title, other in (('en', es, ep, et, f'/{fp}'), ('fr', fs, fp, ft, f'/{ep}')):
        raw = fill(L(src), lang, key)
        if src.endswith('.txt'):
            body = f'<h1>{title}</h1><pre class="licence">{linkify(html.escape(raw))}</pre>'
        else:
            body = linkify(md(raw))
        write(path, page(lang, f'{title} · {"Useful Agents for Founders" if lang == "en" else "Useful Agents pour les fondateurs"}', f'<article class="legal">{body}</article>', other))

write('legal/versions.html', page('en', 'Past versions · Useful Agents for Founders',
      '<article class="legal"><h1>Past versions of our terms</h1><p>The current versions are linked at the bottom of this page. Earlier versions:</p><h2>In force from November 27 to November 28, 2026</h2><ul><li><a href="/legal/2026-11-27/terms.html">Product Terms</a></li><li><a href="/legal/2026-11-27/license.html">Licence</a></li><li><a href="/legal/2026-11-27/free-edition-license.html">Free Edition Licence</a></li><li><a href="/legal/2026-11-27/privacy.html">Privacy Policy</a></li><li><a href="/legal/2026-11-27/notices.html">Notices</a></li></ul></article>', '/fr/legal/versions.html'))
write('fr/legal/versions.html', page('fr', 'Versions antérieures · Useful Agents pour les fondateurs',
      "<article class=\"legal\"><h1>Versions antérieures de nos conditions</h1><p>Les versions en vigueur sont accessibles au bas de cette page. Versions antérieures :</p><h2>En vigueur du 27 au 28 novembre 2026</h2><ul><li><a href=\"/fr/legal/2026-11-27/conditions.html\">Conditions du produit</a></li><li><a href=\"/fr/legal/2026-11-27/licence.html\">Licence</a></li><li><a href=\"/fr/legal/2026-11-27/licence-edition-gratuite.html\">Licence de l'édition gratuite</a></li><li><a href=\"/fr/legal/2026-11-27/confidentialite.html\">Politique de confidentialité</a></li><li><a href=\"/fr/legal/2026-11-27/avis-de-tiers.html\">Avis de tiers</a></li></ul></article>", '/legal/versions.html'))

# ---------- sales pages ----------
GAL = {
 'en': [('chart-1-en.jpg', "Porter's five forces"), ('chart-2-en.jpg', 'Unit economics'),
        ('chart-3-en.jpg', 'Market size (TAM, SAM, SOM)'), ('chart-4-en.jpg', 'Ecosystem pillars'),
        ('chart-5-en.jpg', 'Cash runway with a fundraise')],
 'fr': [('chart-1-fr.jpg', 'Les cinq forces de Porter'), ('chart-2-fr.jpg', 'Analyse PEST'),
        ('chart-3-fr.jpg', 'Business Model Canvas'), ('chart-4-fr.jpg', 'Économie unitaire'),
        ('chart-5-fr.jpg', 'Piste de trésorerie')],
}
PLAN = [('plan-1-01.jpg', 'Cover'), ('plan-5-05.jpg', 'Contents'), ('plan-8-08.jpg', 'Analysis page'), ('plan-18-18.jpg', 'Chart page')]

def gallery(lang):
    figs = ''.join(f'<figure><a href="/img/{f}"><img src="/img/{f}" alt="{a}" loading="lazy"></a><figcaption>{a}</figcaption></figure>' for f, a in GAL[lang])
    line = 'more proven industry frameworks' if lang == 'en' else "autres cadres d'analyse reconnus dans l'industrie"
    out = f'<div class="gallery">{figs}<figure class="morecard"><div class="big">+15</div><div class="line">{line}</div></figure></div>'
    if lang == 'en':
        pages = ''.join(f'<figure><img src="/img/{f}" alt="Sample plan: {a}" loading="lazy"><figcaption>{a}</figcaption></figure>' for f, a in PLAN)
        out += ('<h3>A sample full business plan</h3><p class="small">ThermoPass is a fictional test venture (heat-pump retrofits). '
                '65 pages and 30 charts, written by the plugin in one pass.</p>' f'<div class="pages">{pages}</div>')
    return out

def sections(text):
    parts = re.split(r'^## ', text, flags=re.M)
    return {pp.split('\n', 1)[0].strip(): '## ' + pp for pp in parts if pp.strip()}

COPY = {
 'en': dict(
  h1='Turn Claude into your startup coach and business-plan writer.',
  sub='11 skills for founders. Size your market, stress-test your business model, plan your runway, prepare your pitch. Then get a full, investor-ready business plan in Word, with professional charts.',
  paid_h='Full edition', paid_p='All 11 skills and the full business plan, in English and French. Plus every new version we release in the 12 months after your purchase, free.',
  paid_btn='Buy for US$49, one-time',
  free_h='Free edition', free_p="The opportunity-analysis skill: a clear read on your market and your competition, ending in a go / don't-go verdict. No email needed.",
  free_btn='Download free (English)', free_file='useful-agents-founders-free-1.0.3.plugin',
  free_lic='/legal/free-edition-license.html', free_lic_t='Free Edition Licence',
  creem='Secure checkout by Creem, our authorised reseller. Your card statement will show CREEM.',
  tag='One payment. No subscription. Works inside the Claude you already use.',
  order=['Who it\'s for', 'How it works', 'The problem', 'What changes with the plugin', 'The 11 skills'], faq='FAQ', faq_more='Questions? Read the FAQ',
  pair=('Who it\'s for', 'How it works'), see='See real output',
  cta_h='Your next investor meeting deserves a better plan.',
  aff=f'<section id="affiliates" class="box"><h2>Become an affiliate</h2><p>Coach founders, teach entrepreneurship or create content for startups? Earn 30% on every sale you refer. Tracking and payouts are handled by Creem, our reseller.</p><p><a class="link" href="mailto:{SUPPORT}?subject=Affiliate%20program">Email us to join</a></p></section>',
  title='Useful Agents for Founders: a Claude plugin that coaches founders and writes business plans',
  desc='11 entrepreneurship skills for Claude and a full investor-ready business plan in Word. $49 one-time.'),
 'fr': dict(
  h1="Faites de Claude votre coach en démarrage d'entreprise et votre rédacteur de plan d'affaires.",
  sub="11 compétences pour les fondateurs. Évaluez la taille de votre marché, mettez votre modèle d'affaires à l'épreuve, planifiez votre piste de trésorerie, préparez votre pitch. Puis obtenez un plan d'affaires complet, prêt pour les investisseurs, dans Word et avec des graphiques professionnels.",
  paid_h='Édition complète', paid_p="Les 11 compétences et le plan d'affaires complet, en français et en anglais. Et toutes les nouvelles versions publiées dans les 12 mois suivant votre achat, gratuitement.",
  paid_btn=f'Acheter pour 49{NB}$ US, paiement unique',
  free_h='Édition gratuite', free_p=f"La compétence d'analyse d'opportunité{NB}: une lecture claire de votre marché et de votre concurrence, avec un verdict{NB}: on y va ou pas. Aucune adresse courriel requise.",
  free_btn='Télécharger gratuitement (français)', free_file='useful-agents-founders-free-fr-1.0.3.plugin',
  free_lic='/fr/legal/licence-edition-gratuite.html', free_lic_t="Licence de l'édition gratuite",
  creem='Paiement sécurisé par Creem, notre revendeur autorisé. Votre relevé de carte indiquera CREEM.',
  tag='Un seul paiement. Aucun abonnement. Fonctionne dans le Claude que vous utilisez déjà.',
  order=['Pour qui ?', 'Comment ça marche', 'Le problème', 'Ce que le plugin change', 'Les 11 compétences'], faq='Foire aux questions', faq_more='Des questions ? Consultez la foire aux questions',
  pair=('Pour qui ?', 'Comment ça marche'), see='Voyez de vrais résultats',
  cta_h='Votre prochaine rencontre avec des investisseurs mérite un meilleur plan.',
  aff=f'<section id="affilies" class="box"><h2>Devenez affilié</h2><p>Vous accompagnez des fondateurs, enseignez l\'entrepreneuriat ou créez du contenu pour les jeunes entreprises{NB}? Touchez 30{NB}% sur chaque vente que vous recommandez. Le suivi et les paiements sont gérés par Creem, notre revendeur.</p><p><a class="link" href="mailto:{SUPPORT}?subject=Programme%20d%27affiliation">Écrivez-nous pour vous joindre au programme</a></p></section>',
  title="Useful Agents pour les fondateurs : un plugin Claude qui accompagne les fondateurs et rédige des plans d'affaires",
  desc="11 compétences en entrepreneuriat pour Claude et un plan d'affaires complet dans Word. 49 $ US, paiement unique."),
}

def sales(lang):
    c = COPY[lang]
    src = L('en_LANDING_COPY.md' if lang == 'en' else 'fr_PAGE_DE_VENTE.md')
    start = '## The problem' if lang == 'en' else '## Le problème'
    end = '## Final call to action' if lang == 'en' else "## Appel à l'action final"
    mid = src[src.index(start):src.index(end)]
    mid = re.sub(r'^(Layout note|Note de mise en page)\s?:.*\n?', '', mid, flags=re.M)
    sec = sections(fill(mid, lang))
    def h(name): return re.sub(r'<h2 id="[^"]*">', '<h2>', linkify(md(sec[[k for k in sec if k.replace(NB, ' ').startswith(name.replace(NB, ' ').rstrip(' ?'))][0]])))
    offer = f'''<div class="offer" id="buy">
<div class="card paid"><h3>{c['paid_h']}</h3><p>{c['paid_p']}</p><p><a class="btn" href="{BUY}">{c['paid_btn']}</a></p><p class="small">{c['creem']}</p></div>
<div class="card freecard" id="{'free' if lang=='en' else 'gratuit'}"><h3>{c['free_h']}</h3><p>{c['free_p']}</p><p><a class="btn alt" href="/downloads/{c['free_file']}" download>{c['free_btn']}</a></p><p class="small"><a href="{c['free_lic']}">{c['free_lic_t']}</a></p></div>
</div>'''
    hero = f'''<section class="hero"><h1>{c['h1']}</h1><p class="sub">{c['sub']}</p>{offer}<p class="small"><em>{c['tag']}</em></p></section>'''
    output = f'<section id="output"><h2>{c["see"]}</h2>{gallery(lang)}</section>'
    a, b = c['pair']
    pair = f'<div class="two"><div>{h(a)}</div><div>{h(b)}</div></div>'
    keys = [k for k in c['order'] if k not in c['pair']]
    rest = ''.join(h(k) + (output if k.startswith(('What changes', 'Ce que le plugin')) else '') for k in keys)
    cta = f'''<section class="cta"><h2>{c['cta_h']}</h2><p><a class="btn" href="{BUY}">{c['paid_btn']}</a> <a class="link" href="#buy">{T[lang]['free']}</a></p><p class="small">{c['creem']}</p></section>'''
    faqp = '/faq.html' if lang == 'en' else '/fr/faq.html'
    more = f'<p class="faqlink"><a class="link" href="{faqp}">{c["faq_more"]} →</a></p>'
    body = hero + pair + rest + more + c['aff'] + cta
    fq = f'<article class="legal">{h(c["faq"])}<p><a class="btn" href="{BUY}">{c["paid_btn"]}</a></p><p class="small">{c["creem"]}</p></article>'
    # FAQ pages are hand-built since the Nov 30, 2026 redesign; do not regenerate them.
    # write(faqp.lstrip('/'), page(lang, ('FAQ' if lang == 'en' else 'Foire aux questions') + ' · ' + ('Useful Agents for Founders' if lang == 'en' else 'Useful Agents pour les fondateurs'), fq, '/fr/faq.html' if lang == 'en' else '/faq.html'))
    # Homepages are hand-built since the Nov 28, 2026 redesign; do not regenerate them.
    # write('index.html' if lang == 'en' else 'fr/index.html', page(lang, c['title'], body, '/fr/' if lang == 'en' else '/', c['desc']))

sales('en'); sales('fr')
(OUT / 'CNAME').write_text('usefulagents.net\n')
(OUT / '.nojekyll').write_text('')
print('built')

# ---------- legal texts for inside the .plugin packages ----------
PKG = pathlib.Path('/home/claude/pkg/legal_out'); PKG.mkdir(parents=True, exist_ok=True)
for key, src, lang, out in [('license','en_LICENSE.txt','en','LICENSE.txt'), ('free','en_FREE_EDITION_LICENSE.txt','en','FREE_EDITION_LICENSE.txt'),
                            ('notices','en_NOTICES.md','en','NOTICES.md'), ('license','fr_LICENCE.txt','fr','LICENCE.txt'),
                            ('free','fr_LICENCE_EDITION_GRATUITE.txt','fr','LICENCE_EDITION_GRATUITE.txt'), ('notices','fr_AVIS_DE_TIERS.md','fr','AVIS_DE_TIERS.md')]:
    (PKG / out).write_text(fill(L(src), lang, key))

# SEO pass (canonical, hreflang, meta, JSON-LD, sitemap, robots): keep last
import guides; guides.build()
import seo; seo.main()
