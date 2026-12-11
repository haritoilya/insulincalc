# -*- coding: utf-8 -*-
"""Генерирует страницы «Об СД1» (RU) и «About T1D» (EN) из assets/data/t1d-*.json.
Запуск из корня репозитория:  python3 -I tools/build_t1d.py"""
import json, re, html, os
V = '20261124a'
def load(p): return json.load(open(p, encoding='utf-8'))
RU, EN = load('assets/data/t1d-ru.json'), load('assets/data/t1d-en.json')
def esc(s): return html.escape(s, quote=True)
def plain(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()

L = {
 'ru': dict(
  lang='ru', url='/o-sd1/', alt='/en/about-t1d/', altlang='en', txt='/assets/data/t1d-ru.json', data=RU,
  title='Об СД1 — интерактивная карта гипотез о диабете 1 типа — InsulinCalc',
  desc='Интерактивная карта «Вселенная СД1»: бета-, альфа- и дельта-клетки, иммунитет, ER-стресс, TXNIP, регенерация. Исходные гипотезы, не медицинская рекомендация.',
  h1='Об СД1: интерактивная карта «Вселенная СД1»', crumb='Об СД1', home='/',
  intro='Это справочная карта о том, как устроены островки Лангерганса при диабете 1 типа и какие вмешательства обсуждаются в научной литературе: иммунитет, стресс эндоплазматической сети, сенсор глюкозы TXNIP, деление и регенерация бета-клеток, ось «кишечник — поджелудочная». Наведите курсор или нажмите на карточку или стрелку, чтобы увидеть описание, входящие и исходящие связи.',
  warn='⚠️ <b>Медицинские утверждения на карте не проверены.</b> Карта содержит исходные гипотезы и утверждения о лечении (в том числе о препаратах и добавках, у части которых нет доказательной базы). Не используйте её для принятия медицинских решений и не меняйте терапию самостоятельно — это решает ваш лечащий эндокринолог. Для расчёта дозы инсулина используйте <a href="/app/">калькулятор</a>.',
  maph='Карта', hint='Наведите на карточку или стрелку. Нажмите, чтобы закрепить описание. На телефоне карту можно прокручивать пальцем.',
  plus='Увеличить', minus='Уменьшить', close='Закрыть', loading='Загрузка карты…', err='Не удалось загрузить карту.', aria='Карта Вселенная СД1',
  noscript='Для интерактивной карты нужен JavaScript. Текстовое описание всех элементов приведено ниже.',
  refh='Все элементы карты списком', refp='То же содержание в текстовом виде: удобно для чтения с телефона и поиска по странице.',
  groups=[('c','Ядро: клетки островка'),('b','Долька 1 — бета-клетка'),('d','Долька 2 — дельта-клетка'),('a','Долька 3 — альфа-клетка')],
  orb={'1':'Орбита 1 · внутриклеточные пути','2':'Орбита 2 · системные клетки и гормоны','3':'Орбита 3 · препараты, биотех, добавки','':''},
  links='Связи между элементами',
  footer_home='Главная', fl=[('/kak-rasschitat-dozu-insulina/','Как рассчитать дозу'),('/privacy/','Конфиденциальность'),('/terms/','Условия'),('/en/about-t1d/','English')],
  upd='Обновлено: 24.11.2026'),
 'en': dict(
  lang='en', url='/en/about-t1d/', alt='/o-sd1/', altlang='ru', txt='/assets/data/t1d-en.json', data=EN,
  title='About T1D — Interactive Map of Type 1 Diabetes Hypotheses — InsulinCalc',
  desc='Interactive “T1D Universe” map: beta, alpha and delta cells, immunity, ER stress, TXNIP, regeneration. Original hypotheses, not medical advice.',
  h1='About T1D: the interactive “T1D Universe” map', crumb='About T1D', home='/en/',
  intro='This is a reference map of how the islets of Langerhans work in type 1 diabetes and which interventions are discussed in the scientific literature: immunity, endoplasmic reticulum stress, the glucose sensor TXNIP, beta-cell division and regeneration, and the gut–pancreas axis. Hover over or tap any card or arrow to see its description and its incoming and outgoing links.',
  warn='⚠️ <b>The medical statements on this map are unverified.</b> The map contains original hypotheses and claims about treatment (including drugs and supplements, some of which have no evidence base). Do not use it to make medical decisions and do not change your treatment on your own — that is for your diabetes care team. To calculate an insulin dose, use the <a href="/app/" onclick="try{localStorage.setItem(\'ic_lang\',\'en\')}catch(e){}">calculator</a>.',
  maph='Map', hint='Hover over a card or arrow. Click to pin the description. On a phone, drag the map with your finger.',
  plus='Zoom in', minus='Zoom out', close='Close', loading='Loading map…', err='Could not load the map.', aria='T1D Universe map',
  noscript='The interactive map needs JavaScript. A text description of every element is given below.',
  refh='All map elements as a list', refp='The same content as text: handy for reading on a phone and for searching the page.',
  groups=[('c','Core: islet cells'),('b','Lobe 1 — beta cell'),('d','Lobe 2 — delta cell'),('a','Lobe 3 — alpha cell')],
  orb={'1':'Orbit 1 · intracellular pathways','2':'Orbit 2 · systemic cells and hormones','3':'Orbit 3 · drugs, biotech, supplements','':''},
  links='Links between elements',
  footer_home='Home', fl=[('/en/insulin-dose-guide/','Insulin dose guide'),('/privacy/','Privacy'),('/terms/','Terms'),('/o-sd1/','Русский')],
  upd='Updated: 24 Nov 2026'),
}

def terms(c):
    d = c['data']; items = {k: v for k, v in d.items() if v.get('n') and not k.startswith('e_')}
    out = {}
    for k, v in items.items():
        m = re.match(r'([a-z])_(?:o(\d)_)?', k)
        g, o = m.group(1), (m.group(2) or '')
        out.setdefault(g, {}).setdefault(o, []).append(k)
    return out
def edges(c):
    d = c['data']; return [(k, v) for k, v in d.items() if k.startswith('e_') and v.get('n')]

def render(key):
    c = L[key]; d = c['data']; t = terms(c)
    ref = []
    for g, gname in c['groups']:
        if g not in t: continue
        ref.append('<h3>%s</h3>' % esc(gname))
        for o in sorted(t[g]):
            if c['orb'].get(o): ref.append('<h4>%s</h4>' % esc(c['orb'][o]))
            for k in t[g][o]:
                title = plain(d[k].get('l') or k)
                ref.append('<details class="t1d-card"><summary>%s</summary><div class="t1d-note">%s</div></details>' % (esc(title), esc(d[k]['n'])))
    ref.append('<h3>%s</h3>' % esc(c['links']))
    for k, v in edges(c):
        n = v['n'].split('\n', 1)
        ref.append('<details class="t1d-card"><summary>%s</summary><div class="t1d-note">%s</div></details>' % (esc(n[0].strip('【】')), esc(n[1] if len(n) > 1 else '')))
    notice = plain(d['v1_medical_notice']['l'])
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "InsulinCalc", "item": "https://insulincalc.online" + c['home']},
            {"@type": "ListItem", "position": 2, "name": c['crumb'], "item": "https://insulincalc.online" + c['url']}]},
        {"@type": "WebPage", "name": c['h1'], "inLanguage": c['lang'], "url": "https://insulincalc.online" + c['url'], "dateModified": "2026-11-24"}]}, ensure_ascii=False)
    nav = ('<nav class="nav"><a href="/app/">Калькулятор</a><a href="/report/">Отчёты</a></nav>' if key == 'ru' else
           '<nav class="nav"><a href="/app/" onclick="try{localStorage.setItem(\'ic_lang\',\'en\')}catch(e){}">Calculator</a><a href="/report/" onclick="try{localStorage.setItem(\'ic_lang\',\'en\')}catch(e){}">Reports</a></nav>')
    fl = ''.join('<a href="%s"%s>%s</a>' % (u, ' hreflang="%s"' % ('en' if u.startswith('/en/') or u == '/o-sd1/' and False else 'ru') if i == len(c['fl']) - 1 else '', n) for i, (u, n) in enumerate(c['fl']))
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(c['title'])}</title>
<meta name="description" content="{esc(c['desc'])}">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://insulincalc.online{c['url']}">
<link rel="alternate" hreflang="{c['lang']}" href="https://insulincalc.online{c['url']}">
<link rel="alternate" hreflang="{c['altlang']}" href="https://insulincalc.online{c['alt']}">
<meta name="theme-color" content="#1a73e8">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(c['h1'])}">
<meta property="og:description" content="{esc(c['desc'])}">
<meta property="og:url" content="https://insulincalc.online{c['url']}">
<meta property="og:image" content="https://insulincalc.online/assets/img/og-image{'-en' if key == 'en' else ''}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/css/style.css?v={V}">
<link rel="stylesheet" href="/assets/css/t1d.css?v={V}">
<script type="application/ld+json">{ld}</script>
<script src="/assets/js/analytics.js?v={V}" defer></script>
</head>
<body>
<header class="topbar"><div class="topbar-in">
  <a class="brand" href="{c['home']}"><img src="/assets/img/favicon.svg" alt="InsulinCalc" width="28" height="28"><span>InsulinCalc</span></a>
  {nav}
  <div class="right"><a class="lang-btn" href="{c['alt']}" hreflang="{c['altlang']}" style="text-decoration:none">{c['altlang'].upper()}</a></div>
</div></header>

<article class="article t1d-article">
  <p class="small muted"><a href="{c['home']}">{'Главная' if key == 'ru' else 'Home'}</a> › {esc(c['crumb'])}</p>
  <h1>{esc(c['h1'])}</h1>
  <div class="note warn">{c['warn']}</div>
  <p>{esc(c['intro'])}</p>
  <p class="small muted">{esc(c['upd'])}</p>
</article>

<section class="t1d-wrap" aria-label="{esc(c['maph'])}">
  <div class="t1d-bar"><span class="t1d-hint">{esc(c['hint'])}</span>
    <button type="button" id="t1d-minus" aria-label="{esc(c['minus'])}">−</button>
    <button type="button" id="t1d-plus" aria-label="{esc(c['plus'])}">+</button></div>
  <div id="t1d-scroll" class="t1d-scroll">
    <div id="t1d-map" data-geo="/assets/data/t1d-map.json?v={V}" data-text="{c['txt']}?v={V}" data-aria="{esc(c['aria'])}" data-error="{esc(c['err'])}">
      <p id="t1d-loading" class="t1d-loading">{esc(c['loading'])}</p>
    </div>
  </div>
  <noscript><p class="t1d-loading">{esc(c['noscript'])}</p></noscript>
</section>
<aside id="t1d-popup" hidden role="dialog"><button type="button" id="t1d-close" aria-label="{esc(c['close'])}">×</button><div id="t1d-note"></div></aside>

<article class="article t1d-article">
  <h2>{esc(c['refh'])}</h2>
  <p class="muted">{esc(c['refp'])}</p>
  <div class="note warn">{esc(notice)}</div>
  {chr(10).join(ref)}
</article>

<footer class="site"><div class="container foot-grid">
  <div>© 2026 InsulinCalc</div>
  <div class="foot-links">{fl}</div>
</div></footer>
<script src="/assets/js/t1d-map.js?v={V}" defer></script>
</body>
</html>
'''

for key in ('ru', 'en'):
    p = L[key]['url'].strip('/') + '/index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(render(key))
    print('wrote', p)
