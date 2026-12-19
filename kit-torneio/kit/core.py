"""Núcleo do kit de torneio do TomarPadel.

Lê a ficha do torneio (config/<slug>.json) e a API do site
(https://tomarpadel.pt/api/torneio/<slug>) e dá a todos os geradores:
tema de cores, nomes de equipas ou duplas, classificações calculadas,
finais, campeões, Barril, e a função render() para gerar PNG.
"""
import json, os, subprocess, colorsys, itertools
from functools import lru_cache

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = 'file://' + os.path.join(KIT, 'assets') + '/'
FONTS = ASSETS + 'fonts/'
LOGOS = ASSETS + 'logos/'
NAVY = '#15406e'
GOLD = '#C9A227'
DIAS_PT = {'sexta-feira': 'Sexta', 'sábado': 'Sábado', 'domingo': 'Domingo', 'segunda-feira': 'Segunda',
           'terça-feira': 'Terça', 'quarta-feira': 'Quarta', 'quinta-feira': 'Quinta'}
MESES = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro',
         'Outubro', 'Novembro', 'Dezembro']
CAT_CORES = ['#12ACE3', '#E88A1E', '#8B5CF6', '#22A86B', '#E5484D', '#C99A1E']


# ---------- ficha e API ----------
@lru_cache(None)
def cfg(slug):
    p = os.path.join(KIT, 'config', f'{slug}.json')
    with open(p) as f:
        c = json.load(f)
    c.setdefault('formato', 'equipas')          # equipas | duplas
    c.setdefault('pontos_vitoria', 2)
    c.setdefault('pontos_derrota', 0)
    c.setdefault('passam_final', 2)              # quantos de cada grupo/categoria seguem
    c.setdefault('barril', {'ativo': False})
    c.setdefault('patrocinador', None)
    c.setdefault('campos', [])
    return c


@lru_cache(None)
def api(slug):
    s = cfg(slug).get('slug', slug)
    r = subprocess.run(['curl', '-s', '--fail', f'https://tomarpadel.pt/api/torneio/{s}'],
                       capture_output=True, timeout=60)
    if r.returncode:
        raise SystemExit(f'API do torneio "{slug}" não respondeu. Confirma o slug na app.')
    return json.loads(r.stdout)


def refresh(slug):
    api.cache_clear()
    return api(slug)


# ---------- texto ----------
def termo(slug, plural=False):
    t = 'dupla' if cfg(slug)['formato'] == 'duplas' else 'equipa'
    return t + ('s' if plural else '')


def nome(slug, team):
    """Nome a mostrar: nome da equipa; numa dupla sem nome, os dois jogadores."""
    if not team:
        return 'A definir'
    n = (team.get('name') or '').replace('…', '').strip()
    pl = team.get('players')
    if isinstance(pl, str):
        try: pl = json.loads(pl)
        except Exception: pl = [p.strip() for p in pl.replace('/', ',').split(',') if p.strip()]
    if cfg(slug)['formato'] == 'duplas' and pl and (not n or n.lower().startswith('dupla')):
        n = ' / '.join(p.split()[0] + (' ' + p.split()[-1] if len(p.split()) > 1 else '') for p in pl[:2])
    return n or 'A definir'


def dias(slug):
    d = api(slug)['event'].get('days')
    return json.loads(d) if isinstance(d, str) else (d or {})


def rotulo_dia(slug, dia, hora=None):
    """'sábado' -> 'Sábado · 5 Dezembro' (+ ' · 16:00')."""
    data = dias(slug).get(dia, '')
    s = DIAS_PT.get(dia, dia.capitalize())
    if data:
        y, m, dd = data.split('-')
        s += f' · {int(dd)} {MESES[int(m) - 1]}'
    return s + (f' · {hora}' if hora else '')


def rotulo_datas(slug):
    ds = sorted(dias(slug).values())
    if not ds: return ''
    a, b = ds[0].split('-'), ds[-1].split('-')
    if a[1] == b[1]:
        return f'{int(a[2])} a {int(b[2])} {MESES[int(b[1]) - 1]} {b[0]}'
    return f'{int(a[2])} {MESES[int(a[1]) - 1]} a {int(b[2])} {MESES[int(b[1]) - 1]} {b[0]}'


# ---------- tema ----------
def _mix(hexc, f):
    hexc = hexc.lstrip('#'); r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    l = max(0, min(1, l * f))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))


def tema(slug):
    c = cfg(slug)['cor']
    h = c.lstrip('#'); rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    suave = '#%02x%02x%02x' % tuple(int(v + (255 - v) * .9) for v in rgb)
    return dict(cor=c, claro=_mix(c, 1.12), escuro=_mix(c, .9), suave=suave,
                fundo=f'radial-gradient(120% 80% at 50% 45%,{_mix(c, 1.12)} 0%,{c} 50%,{_mix(c, .9)} 100%)')


def cat_cor(slug, cat):
    cats = categorias(slug)
    return (cfg(slug).get('cores_categorias') or {}).get(cat) or CAT_CORES[cats.index(cat) % len(CAT_CORES)] if cat in cats else '#12ACE3'


def css_base(w, h, bg, fg='#fff'):
    return f"""@font-face{{font-family:'Archivo';src:url('{FONTS}archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'IS';src:url('{FONTS}instrument-italic.woff2')}}
*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;overflow:hidden;position:relative;font-family:Archivo;color:{fg};background:{bg}}}
.k{{font-weight:900;font-stretch:125%;text-transform:uppercase}}.is{{font-family:IS;font-weight:400}}"""


def cabecalho(slug, top, rotulo, claro=False):
    """Linha de cima: só a data/dia e o logo (regra: sem 'TomarPadel 2.0 Tomar')."""
    logo = 'azul_horizontal.png' if claro else 'branco_horizontal.png'
    return (f'<div style="position:absolute;left:64px;right:64px;top:{top}px;display:flex;justify-content:space-between;align-items:center">'
            f'<div class="k" style="font-size:22px;letter-spacing:.06em">{rotulo}</div><img src="{LOGOS}{logo}" style="height:30px"></div>')


def chip(slug, invert=False, size=28):
    T = tema(slug)
    bg, fg = ('#fff', T['cor']) if not invert else (T['cor'], '#fff')
    return (f'<div style="display:inline-block;background:{bg};color:{fg};font-weight:900;font-stretch:115%;font-size:{size}px;'
            f'letter-spacing:.06em;padding:8px 20px;text-transform:uppercase">{cfg(slug)["nome"]}</div>')


def patrocinador(slug, claro=False, h=52):
    p = cfg(slug).get('patrocinador')
    if not p: return ''
    logo = p.get('logo_azul' if claro else 'logo_branco') or p.get('logo')
    cor = '#7a8ca3' if claro else 'rgba(255,255,255,.8)'
    return (f'<div style="display:flex;align-items:center;gap:16px"><span style="font-weight:800;font-size:17px;letter-spacing:.16em;color:{cor};line-height:1.2">PATROCINADOR<br>OFICIAL</span>'
            f'<img src="{LOGOS}{logo}" style="height:{h}px"></div>')


def barril_marca(slug, claro=False, h=44):
    b = cfg(slug)['barril']
    if not b.get('ativo') or not b.get('marca'): return ''
    logo = b.get('logo_cor' if claro else 'logo_branco')
    cor = '#7a8ca3' if claro else 'rgba(255,255,255,.8)'
    return (f'<div style="display:flex;align-items:center;gap:10px"><span style="font-weight:800;font-size:15px;letter-spacing:.16em;color:{cor}">POWERED BY</span>'
            + (f'<img src="{LOGOS}{logo}" style="height:{h}px">' if logo else f'<b>{b["marca"]}</b>') + '</div>')


# ---------- jogos ----------
def sets(m):
    s = m.get('sets')
    if isinstance(s, str):
        try: s = json.loads(s or '[]')
        except Exception: s = []
    return [x for x in (s or []) if x]


def set_feito(x):
    hi, lo = max(x), min(x)
    return (hi >= 6 and hi - lo >= 2) or (hi == 7 and lo in (5, 6))


def resultado(m):
    """(sets equipa1, sets equipa2). Usa score1/score2 do site; se faltar, conta os sets."""
    if m.get('score1') is not None and m.get('score2') is not None and m.get('status') == 'terminado':
        return int(m['score1']), int(m['score2'])
    s = sets(m)
    return (sum(1 for x in s if set_feito(x) and x[0] > x[1]), sum(1 for x in s if set_feito(x) and x[1] > x[0]))


def vencedor(m):
    if m.get('status') != 'terminado': return None
    a, b = resultado(m)
    return 1 if a > b else 2 if b > a else None


def equipas(slug):
    return {t['id']: t for t in api(slug)['teams']}


def categorias(slug):
    out = []
    for t in api(slug)['teams']:
        if t['category'] not in out: out.append(t['category'])
    return out


def grupos(slug, cat):
    g = sorted({t.get('group_name') or '' for t in api(slug)['teams'] if t['category'] == cat})
    return g


def jogos(slug, fase=None):
    ordem = {d: i for i, d in enumerate(dias(slug))}
    ms = api(slug)['matches']
    if fase: ms = [m for m in ms if (m.get('stage') == fase if fase != 'eliminatoria' else m.get('stage') != 'grupo')]
    return sorted(ms, key=lambda m: (ordem.get(m.get('day'), 9), m.get('time') or '', m.get('n') or 0))


def lado(slug, m, k):
    t = equipas(slug).get(m.get(f'team{k}_id'))
    return nome(slug, t) if t else (m.get(f'slot{k}') or 'A definir')


def classificacao(slug, cat, grupo=None):
    """Tabela calculada dos jogos de grupo: J, V, sets (+/-), games (+/-), pts."""
    c = cfg(slug)
    ts = [t for t in api(slug)['teams'] if t['category'] == cat and (grupo is None or (t.get('group_name') or '') == grupo)]
    R = {t['id']: dict(id=t['id'], nome=nome(slug, t), j=0, v=0, sp=0, sc=0, gp=0, gc=0, pts=0) for t in ts}
    for m in api(slug)['matches']:
        if m.get('stage') != 'grupo' or m.get('status') != 'terminado': continue
        a, b = m.get('team1_id'), m.get('team2_id')
        if a not in R or b not in R: continue
        s1, s2 = resultado(m)
        g1 = sum(x[0] for x in sets(m)); g2 = sum(x[1] for x in sets(m))
        for t, sp, sc, gp, gc in ((a, s1, s2, g1, g2), (b, s2, s1, g2, g1)):
            r = R[t]; r['j'] += 1; r['sp'] += sp; r['sc'] += sc; r['gp'] += gp; r['gc'] += gc
            ganhou = sp > sc
            r['v'] += ganhou; r['pts'] += c['pontos_vitoria'] if ganhou else c['pontos_derrota']
    rows = list(R.values())
    rows.sort(key=lambda r: (-r['pts'], -(r['sp'] - r['sc']), -(r['gp'] - r['gc']), r['nome'].lower()))
    return rows


def fase_grupos_terminada(slug, cat=None):
    return all(m.get('status') == 'terminado' for m in api(slug)['matches']
               if m.get('stage') == 'grupo' and (cat is None or m['category'] == cat))


def final_de(slug, cat):
    return next((m for m in api(slug)['matches'] if m['category'] == cat and m.get('stage') == 'final'), None)


def campeoes(slug):
    """[(categoria, campeão, finalista, '3-0')] a partir do resultado de cada final."""
    out = []
    for cat in categorias(slug):
        m = final_de(slug, cat)
        if not m or m.get('status') != 'terminado': continue
        w = vencedor(m)
        if not w: continue
        a, b = resultado(m)
        win, lose = lado(slug, m, w), lado(slug, m, 3 - w)
        # se o site ainda mostra "1.º lugar", traduz pela classificação
        if win.lower().startswith(('1', '2')) or lose.lower().startswith(('1', '2')):
            tab = classificacao(slug, cat)
            sl = {1: tab[0]['nome'], 2: tab[1]['nome']}
            win, lose = sl[w], sl[3 - w]
        out.append((cat, win, lose, f'{max(a, b)}-{min(a, b)}'))
    return out


def ordem_final(slug, cat):
    """Classificação final: 1.º e 2.º pelo resultado da final, resto pelos grupos."""
    tab = classificacao(slug, cat)
    m = final_de(slug, cat)
    if m and vencedor(m) == 2 and len(tab) > 1:
        tab[0], tab[1] = tab[1], tab[0]
    return tab


def finalistas_certos(slug, cat):
    """Equipas que já têm a final garantida, mesmo com jogos de grupo por jogar."""
    c = cfg(slug); n = c['passam_final']
    rows = classificacao(slug, cat); pts = {r['id']: r['pts'] for r in rows}
    rem = [m for m in api(slug)['matches'] if m['category'] == cat and m.get('stage') == 'grupo' and m.get('status') != 'terminado']
    cert = None
    for out in itertools.product((1, 2), repeat=len(rem)):
        p = dict(pts)
        for m, w in zip(rem, out): p[m[f'team{w}_id']] = p.get(m[f'team{w}_id'], 0) + c['pontos_vitoria']
        v = sorted(p.values(), reverse=True); corte = v[n] if len(v) > n else -1
        s = {t for t in p if p[t] > corte}
        cert = s if cert is None else cert & s
    return [r['nome'] for r in rows if r['id'] in (cert or set())]


# ---------- Barril ----------
def barril(slug):
    tot = {}
    for b in api(slug).get('beers') or []:
        tot[b.get('team_id')] = tot.get(b.get('team_id'), 0) + int(float(b.get('total') or 0))
    T = equipas(slug)
    rk = [(nome(slug, T[i]), T[i]['category'], v) for i, v in tot.items() if i in T and v > 0]
    rk.sort(key=lambda r: (-r[2], r[0].lower()))
    return rk


# ---------- render ----------
def render(html, out, w=1080, h=1350, check=None):
    """Grava o PNG/JPG. check: JS que devolve um número para validar (ex.: fundo dos cartões)."""
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    tmp = os.path.join(KIT, 'saida', '_render.html')
    with open(tmp, 'w') as f:
        f.write(html.replace('</body>', '<script>document.fonts.ready.then(()=>{document.body.dataset.ok=1})</script></body>'))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h})
        pg.goto('file://' + tmp); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(300)
        val = pg.evaluate(check) if check else None
        if out.endswith('.jpg'): pg.screenshot(path=out, type='jpeg', quality=93)
        else: pg.screenshot(path=out)
        b.close()
    if check and h == 1920 and val and val > 1700:
        print(f'AVISO: o conteúdo vai até y={int(val)} e passa a zona segura (1700).')
    print('ok', out)
    return val

# Fundo claro oficial (posts/stories claros): usar SEMPRE este tom
CLARO = "#eef3f7"
