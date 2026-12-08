"""Builds ep1/web/i18n.js: Tajik source string -> Uzbek / Russian, plus the language switch and legal texts."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, '..', 'web')
# Tajik originals are taken from the game code, in order of first appearance
S = []
for f in ['core.js', 'game.js', 'levels.js', 'levels2.js', 'ui.js', 'index.html', 'levels3.js']:
    t = open(os.path.join(WEB, f), encoding='utf-8').read()
    for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|`((?:[^`\\]|\\.)*)`", t):
        s = m.group(1) if m.group(1) is not None else m.group(2)
        if re.search('[А-яӯӣҷқғҳъӮӢҶҚҒҲЁё]', s) and s not in S: S.append(s)
rows = [l.rstrip('\n').split('|') for l in open(os.path.join(HERE, 'tr.txt'), encoding='utf-8')]
assert len(rows) == len(S), (len(rows), len(S))
uz, ru = {}, {}
for i, (n, a, b) in enumerate(rows):
    assert int(n) == i
    uz[S[i]] = a; ru[S[i]] = b
legal = json.load(open(os.path.join(HERE, 'legal.json'), encoding='utf-8'))
js = open(os.path.join(HERE, 'i18n_runtime.js'), encoding='utf-8').read()
js = js.replace('/*UZ*/{}', json.dumps(uz, ensure_ascii=False)).replace('/*RU*/{}', json.dumps(ru, ensure_ascii=False)).replace('/*LEGAL*/{}', json.dumps(legal, ensure_ascii=False))
open(os.path.join(WEB, 'i18n.js'), 'w', encoding='utf-8').write(js)
print('i18n.js', len(S), 'strings')
