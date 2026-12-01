"""Builds the Guides section from content/guides/*.html, then the nav link. Run before seo.py (build.py runs both).

Each article is one file: content/guides/<slug>.<lang>.html  (lang = en | fr)
First line is a JSON header, the rest is the article body (HTML, starting at the first <h2>):
  {"title": "...", "h1": "...", "desc": "...", "date": "2026-12-01", "pair": "<slug of the other-language twin or null>", "lede": "..."}
EN pages go to /guides/<slug>.html, FR pages to /fr/guides/<slug>.html.

CONTENT RULES (from the owner; they override any task instruction that asks for more):
Guides teach WHAT a good plan needs and WHY. They must never give away how the plugin works, so an article can't replace it.
- Never reproduce or paraphrase the plugin's skill instructions, question lists, checklists, quality checks, scoring rubrics, report structure spec or chart specifications.
- At most ONE short, generic starter prompt per article (2-3 lines). No prompt libraries, no step-by-step prompt chains.
- At most ONE worked example per article. Concepts and formulas that are public knowledge are fine (e.g. TAM/SAM/SOM, runway = cash / net burn).
- Overview articles summarise and link; they don't lay out an end-to-end workflow.
- Every article names honestly what is hard to do by hand (judging which questions matter, keeping numbers consistent across sections, ~30 matching charts, the Word layout, the checks): that gap is what the plugin sells.
- Public copy describes outcomes; it doesn't list the plugin's internal methods.
"""
import json, re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / 'content' / 'guides'
T = {
 'en': {'dir': 'guides', 'idx_title': 'Guides for founders · Useful Agents',
        'idx_h1': 'Guides for founders', 'idx_desc': 'Practical guides for founders: business plans with AI, market sizing, runway and fundraising.',
        'idx_lede': 'Practical, worked guides to the questions founders face before they raise or launch.',
        'ref': 'legal/privacy.html', 'cta_h': 'Want the whole plan done for you?',
        'cta_p': 'Useful Agents for Founders runs these methods inside Claude or ChatGPT and writes a complete business plan in Word with about 30 charts.',
        'cta_a': 'Get the free edition', 'cta_href': '/founders/#free', 'cta_b': 'See the full edition', 'cta_bhref': '/founders/',
        'by': 'Useful Agents', 'nav': 'Guides', 'faq': '<a href="/faq.html">FAQ</a>', 'updated': 'Updated'},
 'fr': {'dir': 'fr/guides', 'idx_title': 'Guides pour les fondateurs · Useful Agents',
        'idx_h1': 'Guides pour les fondateurs', 'idx_desc': 'Guides pratiques pour les fondateurs : plan d’affaires avec l’IA, taille de marché, encaisse et financement.',
        'idx_lede': 'Des guides concrets pour les questions qui se posent avant de lancer ou de financer une entreprise.',
        'ref': 'fr/legal/confidentialite.html', 'cta_h': 'Vous voulez le plan complet ?',
        'cta_p': 'Useful Agents pour les fondateurs applique ces méthodes dans Claude ou ChatGPT et rédige un plan d’affaires complet dans Word, avec une trentaine de graphiques.',
        'cta_a': 'Obtenir l’édition gratuite', 'cta_href': '/fr/fondateurs/#free', 'cta_b': 'Voir l’édition complète', 'cta_bhref': '/fr/fondateurs/',
        'by': 'Useful Agents', 'nav': 'Guides', 'faq': '<a href="/fr/faq.html">FAQ</a>', 'updated': 'Mis à jour le'},
}
CSS = ('<style>.guide{max-width:720px;font-size:1.06rem;line-height:1.65}.guide h1{font-size:clamp(2rem,4vw,2.8rem);line-height:1.08;letter-spacing:-.02em;margin:48px 0 12px}'
       '.guide .lede{font-size:1.2rem;color:var(--ink2);margin:0 0 8px}.guide .meta{color:var(--muted);font-size:.9rem;margin:0 0 32px}'
       '.guide h2{margin:44px 0 12px}.guide figure{margin:28px 0}.guide figure img{width:100%;height:auto;border:1px solid var(--line);border-radius:12px}'
       '.guide figcaption{font-size:.88rem;color:var(--muted);margin-top:6px}.guide pre{white-space:pre-wrap;background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:16px;font-size:.95rem}'
       '.guide .cta{background:var(--ink);color:#fff;border-radius:20px;padding:32px;margin:56px 0}.guide .cta h2{margin:0 0 8px;color:#fff}.guide .cta p{color:#D5D8DE}'
       '.guide .cta .btn{margin:8px 12px 0 0}.guide-list{list-style:none;padding:0;max-width:720px}.guide-list li{border-top:1px solid var(--line);padding:20px 0}'
       '.guide-list a{font-family:var(--head);font-size:1.25rem;color:var(--ink);text-decoration:none}.guide-list a:hover{color:var(--accent)}.guide-list p{margin:4px 0 0;color:var(--ink2)}</style>')

def chrome(lang):
    s = (ROOT / T[lang]['ref']).read_text(encoding='utf-8')
    head = s.split('<head>', 1)[1].split('</head>', 1)[0]
    head = re.sub(r'<title>.*?</title>', '', head, flags=re.S)
    head = re.sub(r'\n?<!-- seo -->.*?<!-- /seo -->', '', head, flags=re.S)
    body = s.split('<body', 1)[1]; body = body[body.index('>') + 1:]
    header = body.split('<main', 1)[0]
    footer = '<footer' + body.split('<footer', 1)[1].rsplit('</body>', 1)[0]
    return head, header, footer

def page(lang, title, main, other):
    head, header, footer = chrome(lang)
    # language switch in header/footer points to the twin when there is one, else to the other-language home
    sw_from = 'lang="fr"' if lang == 'en' else 'lang="en"'
    header = re.sub(r'<a href="[^"]*" ' + sw_from, f'<a href="{other}" {sw_from}', header)
    footer = re.sub(r'<a href="[^"]*" ' + sw_from, f'<a href="{other}" {sw_from}', footer)
    lang_attr = 'en' if lang == 'en' else 'fr-CA'
    return (f'<!DOCTYPE html>\n<html lang="{lang_attr}"><head>{head.rstrip()}\n<title>{html.escape(title)}</title>\n{CSS}</head>\n'
            f'<body>{header}<main><div class="wrap">{main}</div></main>{footer}</body></html>\n')

def load():
    arts = []
    for f in sorted(SRC.glob('*.html')):
        slug, lang = f.stem.rsplit('.', 1)
        first, body = f.read_text(encoding='utf-8').split('\n', 1)
        m = json.loads(first); m.update(slug=slug, lang=lang, body=body)
        m['url'] = f"/{T[lang]['dir']}/{slug}.html"
        arts.append(m)
    by = {(a['slug'], a['lang']): a for a in arts}
    for a in arts:
        o = 'fr' if a['lang'] == 'en' else 'en'
        a['alt'] = by[(a['pair'], o)]['url'] if a.get('pair') and (a['pair'], o) in by else None
    return arts

def langs_with(arts): return sorted({a['lang'] for a in arts})

def add_nav(lang):
    """Adds the Guides link to every page of that language, once."""
    link = f'<a href="/{T[lang]["dir"]}/">Guides</a>'
    pre = '' if lang == 'en' else 'fr/'
    files = [p for p in ROOT.glob(pre + '**/*.html') if '/20' not in str(p) and (lang == 'fr' or not str(p.relative_to(ROOT)).startswith('fr/'))]
    for p in files:
        s = p.read_text(encoding='utf-8')
        if link in s or '<header' not in s: continue
        nav = re.search(r'<nav[^>]*>.*?</nav>', s, re.S)
        if not nav: continue
        n = nav.group(0)
        n2 = n.replace(T[lang]['faq'], link + T[lang]['faq'], 1) if T[lang]['faq'] in n else n.replace('</details>', '</details>' + link, 1)
        if n2 != n: p.write_text(s.replace(n, n2, 1), encoding='utf-8')

def build():
    arts = load(); out = []
    for lang in langs_with(arts):
        t = T[lang]; mine = sorted([a for a in arts if a['lang'] == lang], key=lambda a: a['date'], reverse=True)
        other_home = '/fr/' if lang == 'en' else '/'
        for a in mine:
            main = (f'<article class="legal guide"><h1>{a["h1"]}</h1><p class="lede">{a["lede"]}</p>'
                    f'<p class="meta">{t["by"]} · {t["updated"]} <time datetime="{a["date"]}">{a["date"]}</time></p>{a["body"]}'
                    f'<div class="cta"><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p><a class="btn" href="{t["cta_href"]}" data-goatcounter-click="guide-cta-free">{t["cta_a"]}</a>'
                    f'<a class="btn ghost" href="{t["cta_bhref"]}">{t["cta_b"]}</a></div></article>')
            p = ROOT / a['url'].lstrip('/'); p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(page(lang, a['title'], main, a['alt'] or other_home), encoding='utf-8')
            out.append(a)
        items = ''.join(f'<li><a href="{a["url"]}">{a["h1"]}</a><p>{html.escape(a["desc"])}</p></li>' for a in mine)
        idx_other = ('/fr/guides/' if lang == 'en' else '/guides/') if len(langs_with(arts)) == 2 else other_home
        main = f'<article class="legal guide"><h1>{t["idx_h1"]}</h1><p class="lede">{t["idx_lede"]}</p><ul class="guide-list">{items}</ul></article>'
        p = ROOT / t['dir'] / 'index.html'; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(page(lang, t['idx_title'], main, idx_other), encoding='utf-8')
        add_nav(lang)
    return arts

def seo_pages(arts):
    """Entries for seo.py: (lang, url, alt_url or None, desc, json-ld dict or None, priority)."""
    langs = langs_with(arts); res = []
    for lang in langs:
        t = T[lang]; idx = f"/{t['dir']}/"
        alt = ('/fr/guides/' if lang == 'en' else '/guides/') if len(langs) == 2 else None
        res.append((lang, idx, alt, t['idx_desc'], None, '0.7'))
    for a in arts:
        ld = {'@type': 'Article', 'headline': a['h1'], 'description': a['desc'], 'datePublished': a['date'], 'dateModified': a['date'],
              'inLanguage': a['lang'], 'author': {'@id': 'https://usefulagents.net/#org'}, 'publisher': {'@id': 'https://usefulagents.net/#org'},
              'mainEntityOfPage': 'https://usefulagents.net' + a['url']}
        img = re.search(r'<img[^>]*src="([^"]+)"', a['body'])
        if img: ld['image'] = 'https://usefulagents.net' + img.group(1)
        res.append((a['lang'], a['url'], a['alt'], a['desc'], ld, '0.8'))
    return res

if __name__ == '__main__': build()
