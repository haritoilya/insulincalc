# -*- coding: utf-8 -*-
"""Переход карты v1.5 → v1.6: в v1.6 ко всем примечаниям добавлен автоматический раздел «СТРЕЛКИ НА СХЕМЕ».
Скрипт берёт русский текст из tools/t1d_v16_cells.json, а английский получает переводом добавленного раздела
(имена элементов и подписи стрелок берутся из уже готового английского перевода).
Запуск из корня репозитория: python3 -I tools/apply_v16.py"""
import json, re
rd = lambda p: json.load(open(p, encoding='utf-8'))
dump = lambda p, o: json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
v15, v16 = rd('tools/t1d_v15_cells.json'), rd('tools/t1d_v16_cells.json')
en = rd('assets/data/t1d-en.json')
o15 = {c['id']: c for c in v15}
def first(l):
    m = re.match(r'\s*<b>(.*?)</b>', l or '')
    return re.sub(r'<[^>]+>', '', m.group(1)) if m else re.sub(r'<[^>]+>', ' ', l or '').strip()
nodes, edges = {}, {}
for c in v16:
    if c.get('edge') == '1':
        if c.get('label'): edges[c['label']] = en[c['id']]['l']
    elif c.get('label'):
        nodes[first(c['label'])] = first(en[c['id']]['l'])
both = {k for k in nodes if k in edges and nodes[k] != edges[k]}
assert not both, both
names = {**nodes, **edges}
TAG = {'⚡ Метаболическая поддержка · цикл Кребса': '⚡ Metabolic support · Krebs cycle',
       '🔴 Патологическое действие / риск': '🔴 Pathological action / risk',
       '🟠 Подавление / блокировка': '🟠 Suppression / blocking',
       '🟢 Защита · связь с циклом Кребса': '🟢 Protection · link to the Krebs cycle',
       '🟢 Защитное действие · подавление': '🟢 Protective action · suppression',
       '🟢 Стимуляция / поддержка': '🟢 Stimulation / support'}
FIX = {'【СТРЕЛКИ НА СХЕМЕ】': '【ARROWS ON THE DIAGRAM】', '⬅️ Входящие связи': '⬅️ Incoming links',
       '➡️ Исходящие связи': '➡️ Outgoing links',
       'На схеме нет входящих стрелок.': 'There are no incoming arrows on the diagram.',
       'На схеме нет исходящих стрелок.': 'There are no outgoing arrows on the diagram.', '': ''}
def nm(s):
    if s not in names: raise SystemExit('нет перевода имени: ' + s)
    return names[s]
def tr(line):
    if line in FIX: return FIX[line]
    m = re.match(r'^•\s*\[(.*?)\]\s*(.*?) → (.*)$', line)
    if m: return '• [%s] %s → %s' % (TAG[m.group(1)], nm(m.group(2)), nm(m.group(3)))
    m = re.match(r'^\[(.*?)\]$', line)
    if m: return '[%s]' % TAG[m.group(1)]
    m = re.match(r'^⬅️ Откуда: (.*)$', line)
    if m: return '⬅️ From: ' + nm(m.group(1))
    m = re.match(r'^➡️ Куда: (.*)$', line)
    if m: return '➡️ To: ' + nm(m.group(1))
    m = re.match(r'^Подпись стрелки: (.*)$', line)
    if m: return 'Arrow label: ' + nm(m.group(1))
    raise SystemExit('не знаю как перевести строку: ' + line)
geo = [{k: x for k, x in c.items() if k not in ('label', 'note')} for c in v16]
ru, en2 = {}, {}
for c in v16:
    k = c['id']; l, n = c.get('label') or '', c.get('note') or ''
    if not (l or n): continue
    ru[k] = {a: b for a, b in (('l', l), ('n', n)) if b}
ru['legend_box']['l'] = ru['legend_box']['l'].replace('НАВЕДИТЕ КУРСОР НА ЯЧЕЙКУ', 'НАВЕДИТЕ КУРСОР ИЛИ НАЖМИТЕ НА ЯЧЕЙКУ')
for k, r in ru.items():
    o = {}
    if 'l' in r: o['l'] = en[k]['l']
    if 'n' in r:
        prev = (o15[k].get('note') or '') if k in o15 else ''
        assert r['n'].startswith(prev), k
        add = r['n'][len(prev):]
        if add:
            body = '\n'.join(tr(x.strip()) for x in add.split('\n'))
            o['n'] = (en[k].get('n') or '') + body if not prev else en[k]['n'] + body
        else:
            o['n'] = en[k]['n']
    en2[k] = o
en2['v1_subtitle']['l'] = 'Planetary model · Scientific Universe v1.6'
dump('assets/data/t1d-map.json', geo); dump('assets/data/t1d-ru.json', ru); dump('assets/data/t1d-en.json', en2)
print('cells', len(geo), 'ru', len(ru), 'en', len(en2), 'notes ru/en', sum('n' in r for r in ru.values()), sum('n' in r for r in en2.values()))
