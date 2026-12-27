# -*- coding: utf-8 -*-
"""Собирает assets/data/t1d-{map,ru,en}.json из tools/t1d_v15_cells.json (клетки draw.io v1.5, русский оригинал)
и английского перевода (прежний assets/data/t1d-en.json + правки tools/t1d_en_v15.py).
Запуск из корня репозитория: python3 -I tools/build_t1d_data.py"""
import json, sys
sys.path.insert(0, 'tools')
import t1d_en_v15 as v
cells = json.load(open('tools/t1d_v15_cells.json', encoding='utf-8'))
old_en = json.load(open('assets/data/t1d-en.json', encoding='utf-8'))
dump = lambda p, o: json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
geo = [{k: x for k, x in c.items() if k not in ('label', 'note')} for c in cells]
ru = {}
for c in cells:
    l, n = c.get('label') or '', c.get('note') or ''
    if l or n: ru[c['id']] = {k: x for k, x in (('l', l), ('n', n)) if x}
# подсказка для сенсорных экранов (в оригинале только «наведите курсор»)
ru['legend_box']['l'] = ru['legend_box']['l'].replace('НАВЕДИТЕ КУРСОР НА ЯЧЕЙКУ', 'НАВЕДИТЕ КУРСОР ИЛИ НАЖМИТЕ НА ЯЧЕЙКУ')
en = {}
for k, r in ru.items():
    o = {}
    if 'l' in r:
        o['l'] = v.L.get(k) or old_en.get(k, {}).get('l')
        if not o['l']: raise SystemExit('нет английской подписи: ' + k)
    if 'n' in r:
        o['n'] = v.N.get(k) or old_en.get(k, {}).get('n')
        if not o['n']: raise SystemExit('нет английского примечания: ' + k)
    en[k] = o
# защита от устаревшего перевода: если русский текст изменился, а перевода в v15 нет — остановиться
old_ru = json.load(open('assets/data/t1d-ru.json', encoding='utf-8'))
for k, r in ru.items():
    for f, key in (('l', v.L), ('n', v.N)):
        if f in r and old_ru.get(k, {}).get(f) != r[f] and k not in key:
            raise SystemExit('русский текст изменён, перевода нет: %s/%s' % (k, f))
dump('assets/data/t1d-map.json', geo); dump('assets/data/t1d-ru.json', ru); dump('assets/data/t1d-en.json', en)
print('cells', len(geo), 'ru', len(ru), 'en', len(en))
