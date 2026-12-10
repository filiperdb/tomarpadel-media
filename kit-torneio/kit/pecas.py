"""Peças do kit. Cada função gera um ou mais ficheiros e devolve os caminhos.

Todas leem a ficha (config) e a API do site; nada está escrito à mão para um torneio.
"""
import os
from . import core as k

NAVY = k.NAVY


def _out(slug, nome):
    d = os.path.join(k.KIT, 'saida', slug)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, nome)


def _fit(texto, base, maxc):
    """Reduz o tamanho da letra em nomes compridos (nunca corta nomes)."""
    n = len(texto)
    return base if n <= maxc else max(int(base * maxc / n), int(base * .55))


# ======================================================================
# 1. COMEÇA HOJE (post + story, cor do torneio, foto de atletas opcional)
# ======================================================================
def comeca_hoje(slug, dia=None, n_jogos=3):
    c = k.cfg(slug); T = k.tema(slug)
    dia = dia or list(k.dias(slug))[0]
    js = [m for m in k.jogos(slug) if m.get('day') == dia][:n_jogos]
    hora = (js[0].get('time') or '').replace('H', ':') if js else ''
    foto = c.get('foto_atletas')
    outs = []
    for kind, H in (('post', 1350), ('story', 1920)):
        st = kind == 'story'
        top = 200 if st else 56; fs = 44 if st else 38
        ph = (f'<div style="position:absolute;left:0;right:0;top:{690 if st else 380}px;height:{1230 if st else 950}px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 90px,#000 60%,rgba(0,0,0,.35) 100%)">'
              f'<img src="{k.ASSETS}{foto}" style="position:absolute;left:{110 if st else 200}px;top:20px;width:{980 if st else 820}px"></div>') if foto else ''
        cards = ''.join(
            f'<div style="background:#fff;color:{NAVY};border-radius:18px;box-shadow:0 10px 30px rgba(0,0,0,.2);padding:{fs*.42}px {fs*.6}px;margin-top:{fs*.3}px">'
            f'<div style="font-weight:900;font-stretch:112%;font-size:{_fit(k.lado(slug,m,1)+k.lado(slug,m,2), fs, 30)}px;line-height:1.05">{k.lado(slug,m,1)} <span class="is" style="color:{T["cor"]}">vs</span> {k.lado(slug,m,2)}</div>'
            f'<div style="font-weight:700;font-size:{fs*.5}px;letter-spacing:.1em;text-transform:uppercase;color:#7a8ca3;margin-top:6px">{(m.get("court") or "").replace("Campo ","Campo ")} · {m.get("category")}</div></div>' for m in js)
        bar = (f'<div style="position:absolute;left:64px;right:64px;top:{1600 if st else 1200}px;display:flex;align-items:center;gap:18px;background:#fff;color:{NAVY};border-radius:18px;padding:{fs*.4}px {fs*.5}px">'
               f'<div style="flex:none;background:{T["cor"]};color:#fff;font-weight:900;font-stretch:115%;font-size:{fs*.6}px;letter-spacing:.06em;padding:6px 14px;text-transform:uppercase">Torneio do Barril</div>'
               f'<div style="font-weight:700;font-size:{fs*.72}px;line-height:1.2">Também arranca hoje. A primeira ronda é de quem?</div></div>') if c['barril'].get('ativo') else ''
        html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,T["fundo"])}</style><body>{ph}
{k.cabecalho(slug, top, k.rotulo_dia(slug, dia))}
<div style="position:absolute;left:64px;right:64px;top:{top+84}px">{k.chip(slug)}
<div class="k" style="font-size:{160 if st else 140}px;line-height:.86;letter-spacing:-.03em;margin-top:20px">Começa<br>hoje</div></div>
<div class="is" style="position:absolute;left:64px;right:64px;top:{645 if st else 450}px;font-size:{fs*1.2}px;line-height:1.1">Bom torneio a todos os atletas e visitantes!</div>
<div style="position:absolute;left:64px;right:64px;top:{1140 if st else 795}px"><div style="display:flex;align-items:baseline;gap:18px"><div class="k" style="font-size:{fs*1.05}px">Primeiros jogos</div><div class="k" style="font-size:{fs*1.05}px;opacity:.6">{hora}</div></div>{cards}</div>
{bar}</body>'''
        o = _out(slug, f'comeca-hoje-{kind}.png'); k.render(html, o, h=H); outs.append(o)
    return outs


# ======================================================================
# 2. JOGOS A DECORRER (story, estilo da TV)
# ======================================================================
def ao_vivo(slug, hora_label):
    T = k.tema(slug); api = k.refresh(slug)
    campos = k.cfg(slug)['campos'] or sorted({m.get('court') for m in api['matches'] if m.get('court')})
    ms = k.jogos(slug)
    def card(cp):
        cm = [m for m in ms if m.get('court') == cp]
        live = next((m for m in cm if m.get('status') == 'aovivo'), None)
        nxt = next((m for m in cm if m.get('status') not in ('aovivo', 'terminado')), None)
        h = f'<div class="card"><div class="ct">{cp.replace("Campo ","")}</div>'
        if live:
            a, b = k.resultado(live)
            ss = ' · '.join(f'<b class="{"" if k.set_feito(x) else "cur"}">{x[0]}-{x[1]}</b>' for x in k.sets(live)) or 'a começar'
            h += (f'<div class="st"><span class="dot" style="background:#ff4d5e"></span>A decorrer <span style="color:{k.cat_cor(slug,live["category"])}">{live["category"]}</span></div>'
                  f'<div class="tm"><span>{k.lado(slug,live,1)}</span><span class="sc">{a}</span></div><div class="tm"><span>{k.lado(slug,live,2)}</span><span class="sc">{b}</span></div><div class="sets">Sets: {ss}</div>')
        else:
            h += '<div class="st" style="color:#8fa3bd">Sem jogo a decorrer</div>'
        if nxt and nxt is not live:
            h += f'<div class="nx"><div class="nxl">A seguir · {(nxt.get("time") or "").replace("H",":")}</div><div class="nxt">{k.lado(slug,nxt,1)} <span>vs</span> {k.lado(slug,nxt,2)}</div></div>'
        return h + '</div>'
    css = f'''.card{{background:{NAVY};border:1.5px solid rgba(255,255,255,.12);box-shadow:0 14px 36px rgba(0,0,0,.3);border-radius:24px;padding:20px 30px}}
.ct{{font-weight:800;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:#a9bfd8}}
.st{{display:flex;align-items:center;gap:10px;font-weight:800;font-size:20px;letter-spacing:.1em;text-transform:uppercase;color:#ff6b7a;margin:6px 0 2px}}
.st span:last-child{{letter-spacing:.02em;text-transform:none;font-size:22px;margin-left:6px}}
.dot{{width:12px;height:12px;border-radius:50%;background:#bfd84a;box-shadow:0 0 0 6px rgba(191,216,74,.25)}}
.tm{{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:36px;padding:1px 0}}.sc{{font-weight:900;font-size:40px}}
.sets{{font-size:22px;color:#a9bfd8;margin-top:2px}}.sets b{{color:#fff;font-weight:700}}.sets b.cur{{color:#ff6b7a}}
.nx{{border-top:1.5px solid rgba(255,255,255,.1);margin-top:12px;padding-top:10px;display:flex;align-items:baseline;gap:14px;white-space:nowrap;overflow:hidden}}
.nxl{{font-weight:800;font-size:19px;letter-spacing:.1em;text-transform:uppercase;color:#8fa3bd}}.nxt{{font-weight:700;font-size:24px;overflow:hidden;text-overflow:ellipsis}}.nxt span{{font-family:IS;font-weight:400;color:#8fa3bd}}'''
    nome = k.cfg(slug)['nome'].split(' ')
    titulo = f'<span style="font-weight:900;font-stretch:118%;font-size:96px;line-height:1">{" ".join(nome[:-1])}</span><span class="is" style="font-size:110px;line-height:1">{nome[-1]}</span>' if len(nome) > 1 else f'<span class="k" style="font-size:110px">{nome[0]}</span>'
    html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1920,T["fundo"])}{css}</style><body>
{k.cabecalho(slug, 200, hora_label)}
<div style="position:absolute;left:64px;right:64px;top:290px">
<div style="display:inline-flex;align-items:center;gap:12px;font-weight:800;font-size:24px;letter-spacing:.14em;text-transform:uppercase"><span class="dot"></span>Ao vivo</div>
<div style="display:flex;align-items:baseline;gap:22px;margin-top:10px;flex-wrap:wrap">{titulo}</div>
<div style="margin-top:22px">{k.patrocinador(slug)}</div></div>
<div id="c" style="position:absolute;left:64px;right:64px;top:590px"><div style="display:flex;align-items:baseline;gap:16px;margin-bottom:18px"><span style="font-weight:900;font-stretch:112%;font-size:42px">Agora e a seguir</span><span style="font-size:26px;opacity:.75">por campo</span></div>
<div style="display:flex;flex-direction:column;gap:16px">{"".join(card(cp) for cp in campos)}</div></div>
<div style="position:absolute;left:64px;right:64px;top:1585px;display:flex;align-items:center;justify-content:space-between;gap:20px">
<div class="is" style="font-size:40px;line-height:1.05">Acompanha tudo<br>ao vivo</div>
<div style="background:#fff;color:{NAVY};border-radius:40px;padding:16px 28px;font-weight:900;font-size:27px">tomarpadel.pt/torneio/{k.cfg(slug)['slug']}</div></div></body>'''
    o = _out(slug, 'ao-vivo-story.png')
    k.render(html, o, h=1920, check="Math.max(...[...document.querySelectorAll('.card')].map(e=>e.getBoundingClientRect().bottom))")
    return [o]


# ======================================================================
# 3. CLASSIFICAÇÃO (claro/azul, post/story). final=True usa o resultado das finais
# ======================================================================
def classificacao(slug, tema='claro', kind='post', rotulo='', sub='', final=False):
    c = k.cfg(slug); T = k.tema(slug); k.refresh(slug); dark = tema == 'azul'
    th = (dict(bg=f'radial-gradient(120% 80% at 50% 0%,#1f5a96 0%,{NAVY} 55%,#0f3157 100%)', fg='#fff', card='rgba(255,255,255,.07)', line='rgba(255,255,255,.14)', mut='rgba(255,255,255,.6)', top='rgba(255,255,255,.08)', num='#ff8a9b')
          if dark else dict(bg='#f4f6f9', fg=NAVY, card='#fff', line='#e3e9f1', mut='#7a8ca3', top=T['suave'], num=T['cor']))
    st = kind == 'story'; H = 1920 if st else 1350; fs = 25 if st else 21; gap = 22 if st else 16; top = 190 if st else 50
    blocos = []
    for cat in k.categorias(slug):
        gs = k.grupos(slug, cat)
        for g in (gs if len(gs) > 1 else [None]):
            rows = k.ordem_final(slug, cat) if final else k.classificacao(slug, cat, g)
            titulo = cat + (f' · Grupo {g}' if g else '')
            blocos.append((titulo, rows))
    cols = 2 if len(blocos) > 1 else 1
    sh = 'box-shadow:0 2px 10px rgba(21,64,110,.07);' if not dark else ''
    def tabela(t, rows):
        h = f'<div style="background:{th["card"]};border-radius:18px;overflow:hidden;{sh}"><div style="background:{T["cor"]};color:#fff;padding:{fs*.55}px {fs*.9}px;font-weight:900;font-stretch:115%;font-size:{fs}px;text-transform:uppercase;letter-spacing:.03em">{t}</div>'
        grid = f'grid-template-columns:{fs*1.6}px 1fr {fs*1.7}px {fs*2.2}px {fs*1.9}px'
        h += f'<div style="display:grid;{grid};padding:{fs*.45}px {fs*.9}px {fs*.2}px;font-size:{fs*.62}px;font-weight:700;letter-spacing:.1em;color:{th["mut"]}"><span>#</span><span>{k.termo(slug).upper()}</span><span style="text-align:center">J</span><span style="text-align:center">SETS</span><span style="text-align:right">PTS</span></div>'
        for i, r in enumerate(rows):
            tp = i < c['passam_final']; d = r['sp'] - r['sc']
            h += (f'<div style="display:grid;{grid};align-items:center;padding:{fs*.42}px {fs*.9}px;border-top:1.5px solid {th["line"]};{("background:"+th["top"]+";") if tp else ""}font-size:{_fit(r["nome"], fs*.92, 22)}px">'
                  f'<span style="font-weight:900;color:{th["num"] if tp else th["mut"]}">{i+1}</span><span style="font-weight:{800 if tp else 600};line-height:1.1;padding-right:8px">{r["nome"]}</span>'
                  f'<span style="text-align:center;color:{th["mut"]}">{r["j"]}</span><span style="text-align:center;color:{th["mut"]}">{"+" if d>0 else ""}{d}</span><span style="text-align:right;font-weight:900">{r["pts"]}</span></div>')
        return h + '</div>'
    baixo = ''
    if c['barril'].get('ativo') or c.get('patrocinador'):
        br = k.barril(slug)[:5 if st else 3]
        linhas = ''.join(f'<div style="display:grid;grid-template-columns:{fs*1.5}px 1fr auto;align-items:center;padding:{fs*.36}px {fs*.9}px;border-top:1.5px solid {th["line"]};font-size:{fs*.9}px"><span style="font-weight:900;color:{k.GOLD if i==0 else th["mut"]}">{i+1}</span><span style="font-weight:700;line-height:1.1">{n}<span style="display:block;font-weight:600;font-size:{fs*.6}px;color:{th["mut"]};letter-spacing:.04em;text-transform:uppercase">{ct}</span></span><span style="font-weight:900">{v} <span style="font-weight:600;font-size:{fs*.6}px;color:{th["mut"]}">imperiais</span></span></div>' for i, (n, ct, v) in enumerate(br)) \
            or f'<div style="padding:{fs*.6}px {fs*.9}px;border-top:1.5px solid {th["line"]};font-size:{fs*.85}px;color:{th["mut"]}">Ainda não há imperiais registadas. A primeira ronda é de quem?</div>'
        bar = (f'<div style="background:{th["card"]};border-radius:18px;overflow:hidden;border-top:6px solid {k.GOLD};{sh}"><div style="display:flex;justify-content:space-between;align-items:center;padding:{fs*.5}px {fs*.9}px"><div style="font-weight:900;font-stretch:115%;font-size:{fs}px;text-transform:uppercase">Torneio do Barril</div>{k.barril_marca(slug, not dark, fs*1.5)}</div>{linhas}</div>') if c['barril'].get('ativo') else ''
        p = c.get('patrocinador')
        spn = (f'<div style="background:{th["card"]};border-radius:18px;{sh}display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{fs*.5}px;padding:{fs*.8}px"><div style="font-size:{fs*.55}px;font-weight:800;letter-spacing:.16em;color:{th["mut"]}">PATROCINADOR OFICIAL</div><img src="{k.LOGOS}{p["logo_branco" if dark else "logo_azul"]}" style="width:85%;max-width:{fs*13}px"></div>') if p else ''
        baixo = f'<div style="display:grid;grid-template-columns:{"1.6fr 1fr" if bar and spn else "1fr"};gap:{gap}px;margin-top:{gap}px">{bar}{spn}</div>'
    if final: nota = f'1.º e 2.º definidos pela final'
    elif k.fase_grupos_terminada(slug): nota = f'1.º e 2.º jogam a final'
    else: nota = f'Os {c["passam_final"]} primeiros seguem para a fase final'
    html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,th["bg"],th["fg"])}</style><body>
<div style="position:absolute;left:0;right:0;top:0;height:14px;background:{T["cor"]}"></div>
{k.cabecalho(slug, top, rotulo or k.rotulo_datas(slug), claro=not dark).replace("left:64px;right:64px","left:56px;right:56px")}
<div id="c" style="position:absolute;left:56px;right:56px;top:{top+70}px">{k.chip(slug, invert=True, size=26)}
<div class="k" style="font-size:{92 if st else 86}px;line-height:.9;letter-spacing:-.03em;margin-top:14px">Classificação</div>
<div class="is" style="font-size:{fs*1.8}px;line-height:1.1;color:{th["num"]};margin:4px 0 {gap}px">{sub}</div>
<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:{gap}px">{"".join(tabela(t,r) for t,r in blocos)}</div>{baixo}
<div style="display:flex;justify-content:space-between;margin-top:{gap}px;font-size:{fs*.7}px;color:{th["mut"]};font-weight:600"><span><span style="display:inline-block;width:{fs*.7}px;height:{fs*.7}px;background:{T["cor"]};border-radius:3px;vertical-align:-2px;margin-right:8px"></span>{nota}</span><span>tomarpadel.pt/torneio/{k.cfg(slug)['slug']}</span></div></div></body>'''
    o = _out(slug, f'classificacao{"-final" if final else ""}-{tema}-{kind}.png')
    v = k.render(html, o, h=H, check="document.getElementById('c').getBoundingClientRect().bottom")
    if v and v > H - 20: print(f'AVISO: a classificação não cabe ({int(v)}px > {H}). Usa o story ou menos linhas do Barril.')
    return [o]


# ======================================================================
# 4. FINAIS / FASE FINAL (story): jogos de eliminação por hora e campo
# ======================================================================
def finais(slug, rotulo=None):
    T = k.tema(slug); k.refresh(slug)
    ms = k.jogos(slug, 'eliminatoria')
    if not ms: raise SystemExit('Ainda não há jogos de fase final no site.')
    def nomes(m):
        a, b = k.lado(slug, m, 1), k.lado(slug, m, 2)
        if a.lower().startswith(('1', '2')) or b.lower().startswith(('1', '2')):   # slots tipo "1.º lugar"
            fx = k.finalistas_certos(slug, m['category']) + ['A definir'] * 2
            a, b = fx[0], fx[1]
        return a, b
    horas = []
    for m in ms:
        if m.get('time') not in horas: horas.append(m.get('time'))
    def card(m):
        a, b = nomes(m); falta = 'A definir' in (a, b)
        fase = {'final': 'Final', 'meias': 'Meia-final', 'quartos': 'Quartos'}.get(m.get('stage'), m.get('round_label') or m.get('stage', '').capitalize())
        return (f'<div class="cd"><div class="top"><span class="cat" style="color:{k.cat_cor(slug,m["category"])}">{m["category"]}</span><span class="ct">{fase} · {(m.get("court") or "").replace("Campo ","")}</span></div>'
                f'<div class="mid"><div class="tm" style="font-size:{_fit(a,40,16)}px">{a}</div><div class="vs">vs</div><div class="tm" style="font-size:{_fit(b,40,16)}px">{b}</div>'
                + ('<div class="pend">Decide-se nos jogos de grupo</div>' if falta else '') + '</div></div>')
    blocos = ''.join(f'<div class="hr">{(h or "").replace("H",":")}</div><div class="row">' + ''.join(card(m) for m in ms if m.get('time') == h) + '</div>' for h in horas)
    css = f'''.hr{{font-weight:900;font-stretch:118%;font-size:64px;line-height:1;margin:44px 0 20px;display:flex;align-items:center;gap:20px}}.hr:after{{content:"";flex:1;height:3px;background:rgba(255,255,255,.35)}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}.cd{{background:{NAVY};border-radius:24px;padding:24px 26px 26px;min-height:390px;display:flex;flex-direction:column;box-shadow:0 14px 36px rgba(0,0,0,.3)}}
.top{{display:flex;flex-direction:column;gap:4px}}.cat{{font-weight:800;font-size:27px}}.ct{{font-weight:800;font-size:18px;letter-spacing:.12em;text-transform:uppercase;color:#a9bfd8}}
.mid{{margin:auto 0}}.tm{{font-weight:900;font-stretch:108%;line-height:1.08}}.vs{{font-family:IS;font-size:30px;color:#8fa3bd;margin:4px 0}}.pend{{margin-top:14px;font-size:19px;color:#ffb3bd;font-weight:600}}'''
    titulo = 'Finais' if all(m.get('stage') == 'final' for m in ms) else 'Fase final'
    dia = ms[0].get('day')
    html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1920,T["fundo"])}{css}</style><body>
{k.cabecalho(slug, 200, rotulo or k.rotulo_dia(slug, dia))}
<div id="c" style="position:absolute;left:64px;right:64px;top:280px">{k.chip(slug)}
<div style="display:flex;align-items:baseline;gap:22px;margin-top:16px"><span class="k" style="font-size:132px;line-height:.9;letter-spacing:-.03em">{titulo}</span><span class="is" style="font-size:72px">de hoje</span></div>{blocos}</div>
<div style="position:absolute;left:64px;right:64px;top:1560px;display:flex;align-items:center;justify-content:space-between">{k.patrocinador(slug, h=76)}
<div style="background:#fff;color:{NAVY};border-radius:40px;padding:16px 26px;font-weight:900;font-size:25px">Vem apoiar!</div></div></body>'''
    o = _out(slug, 'finais-story.png')
    k.render(html, o, h=1920, check="document.getElementById('c').getBoundingClientRect().bottom")
    return [o]


# ======================================================================
# 5. CAMPEÕES: capa clara (post+story) + 1 slide e 1 story por categoria com foto
#    fotos = {"Categoria": "/caminho/foto.jpg"} (opcional por categoria)
# ======================================================================
def _crop45(src, out, w=1080, h=1350):
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB'); W, Hh = im.size; r = w / h
    if W / Hh > r:
        nw = int(Hh * r); x = (W - nw) // 2; im = im.crop((x, 0, x + nw, Hh))
    else:
        nh = int(W / r); y = int((Hh - nh) * .6); im = im.crop((0, y, W, y + nh))   # corta mais em cima (teto), protege pés/troféus
    im.resize((w, h), Image.LANCZOS).save(out, quality=95)
    return out


def campeoes(slug, fotos=None):
    T = k.tema(slug); k.refresh(slug); fotos = fotos or {}
    W = k.campeoes(slug)
    if not W: raise SystemExit('Ainda não há finais terminadas no site.')
    outs = []
    for kind, H in (('post', 1350), ('story', 1920)):
        st = kind == 'story'; top = 200 if st else 64
        rows = ''.join(f'<div class="r"><div class="cat" style="color:{k.cat_cor(slug,c)}">{c}</div><div class="tm" style="font-size:{_fit(t, 60 if st else 54, 18)}px">{t}</div><div class="fx">venceu {o} por {s}</div></div>' for c, t, o, s in W)
        html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,"#f4f6f9",NAVY)}
.r{{background:#fff;border-radius:22px;padding:{30 if st else 26}px 32px;box-shadow:0 8px 24px rgba(21,64,110,.08);border-left:10px solid {T["cor"]}}}
.cat{{font-weight:800;font-size:22px;letter-spacing:.12em;text-transform:uppercase}}.tm{{font-weight:900;font-stretch:112%;line-height:1.05;margin-top:4px}}.fx{{font-size:22px;color:#7a8ca3;margin-top:4px}}</style><body>
<div style="position:absolute;left:0;right:0;top:0;height:14px;background:{T["cor"]}"></div>
{k.cabecalho(slug, top, k.rotulo_dia(slug, list(k.dias(slug))[-1]), claro=True)}
<div id="c" style="position:absolute;left:64px;right:64px;top:{top+70}px">{k.chip(slug, invert=True)}
<div class="k" style="font-size:{124 if st else 120}px;line-height:.86;letter-spacing:-.03em;margin-top:18px">Campeões</div>
<div class="is" style="font-size:{60 if st else 52}px;color:{T["cor"]};margin-top:6px">parabéns a todos!</div>
<div style="display:flex;flex-direction:column;gap:{24 if st else 22}px;margin-top:{48 if st else 40}px">{rows}</div></div>
<div style="position:absolute;left:64px;right:64px;{"top:1600px" if st else "bottom:50px"};display:flex;align-items:center;justify-content:space-between">{k.patrocinador(slug, claro=True, h=64)}
<div class="is" style="font-size:32px;color:#7a8ca3">Obrigado a todos os atletas</div></div></body>'''
        o = _out(slug, f'campeoes-capa-{kind}.' + ('jpg' if kind == 'post' else 'png'))
        k.render(html, o, h=H, check="document.getElementById('c').getBoundingClientRect().bottom"); outs.append(o)
    for i, (c, t, o_, s) in enumerate(W, 2):
        f = fotos.get(c)
        if not f: continue
        for kind, (w, H) in (('post', (1080, 1350)), ('story', (1080, 1920))):
            src = _crop45(f, _out(slug, f'_foto-{i}-{kind}.jpg'), w, H)
            st = kind == 'story'
            html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,"#000")}</style><body>
<img src="file://{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;left:0;right:0;bottom:0;height:{700 if st else 520}px;background:linear-gradient(to top,rgba(10,20,40,.94) 30%,rgba(10,20,40,.55) 65%,rgba(10,20,40,0))"></div>
<img src="{k.LOGOS}branco_simbolo20.png" style="position:absolute;right:44px;top:{200 if st else 40}px;height:{56 if st else 64}px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.4))">
<div style="position:absolute;left:64px;right:64px;bottom:{210 if st else 64}px">
<div style="display:inline-block;background:{T["cor"]};font-weight:900;font-stretch:115%;font-size:24px;letter-spacing:.06em;padding:7px 18px;text-transform:uppercase">Campeões · {c}</div>
<div class="k" style="font-size:{_fit(t, 92 if st else 96, 14)}px;line-height:.95;margin-top:16px;letter-spacing:-.02em">{t}</div>
<div class="is" style="font-size:40px;margin-top:10px;opacity:.9">{k.cfg(slug)["nome"]}</div></div></body>'''
            o = _out(slug, f'campeoes-{i:02d}-{kind}.jpg'); k.render(html, o, h=H); outs.append(o)
    return outs


# ======================================================================
# 6. VENCEDOR DO BARRIL (post + story, claro), foto opcional
# ======================================================================
def barril_vencedor(slug, foto=None):
    T = k.tema(slug); k.refresh(slug)
    if not k.cfg(slug)['barril'].get('ativo'): raise SystemExit('Este torneio não tem Barril.')
    r = k.barril(slug); w = r[0]; top5 = r[1:5]
    outs = []
    for kind, H in (('post', 1350), ('story', 1920)):
        st = kind == 'story'; y0 = 200 if st else 60
        ph = ''
        if foto:
            src = _crop45(foto, _out(slug, f'_barril-{kind}.jpg'), 952, 575 if st else 430)
            ph = f'<div style="height:{575 if st else 430}px;border-radius:26px;overflow:hidden;margin-top:24px;position:relative"><img src="file://{src}" style="width:100%;height:100%;object-fit:cover"><div style="position:absolute;left:24px;top:24px;background:{k.GOLD};color:#fff;font-weight:900;font-size:24px;letter-spacing:.1em;padding:8px 16px;text-transform:uppercase;border-radius:6px">Vencedor</div></div>'
        rows = ''.join(f'<div class="r"><span class="p">{i}</span><span class="n">{t}<small>{c}</small></span><span class="v">{v}<small> imperiais</small></span></div>' for i, (t, c, v) in enumerate(top5, 2))
        html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,"#f4f6f9",NAVY)}
.r{{display:flex;align-items:center;gap:22px;background:#fff;border-radius:16px;padding:{16 if st else 12}px 26px;box-shadow:0 6px 18px rgba(21,64,110,.06)}}
.p{{font-weight:900;font-size:30px;color:#9aa9bb;width:30px}}.n{{flex:1;font-weight:800;font-size:{32 if st else 28}px;line-height:1.1}}.n small{{display:block;font-weight:600;font-size:17px;letter-spacing:.1em;text-transform:uppercase;color:#7a8ca3;margin-top:2px}}
.v{{font-weight:900;font-size:{36 if st else 32}px;color:{T["cor"]}}}.v small{{font-size:18px;font-weight:600;color:#7a8ca3}}</style><body>
<div style="position:absolute;left:0;right:0;top:0;height:14px;background:linear-gradient(90deg,{T["cor"]},{k.GOLD})"></div>
{k.cabecalho(slug, y0, k.rotulo_datas(slug), claro=True)}
<div id="c" style="position:absolute;left:64px;right:64px;top:{y0+66}px">
<div style="display:flex;align-items:center;justify-content:space-between"><div style="background:{T["cor"]};color:#fff;font-weight:900;font-stretch:115%;font-size:28px;letter-spacing:.06em;padding:8px 20px;text-transform:uppercase">Torneio do Barril</div>{k.barril_marca(slug, True, 50 if st else 44)}</div>
{ph}<div class="is" style="margin-top:{28 if st else 22}px;font-size:{48 if st else 40}px;color:{k.GOLD}">Os reis da imperial são</div>
<div class="k" style="font-size:{_fit(w[0], 104 if st else 88, 16)}px;line-height:.92;letter-spacing:-.02em;margin-top:4px">{w[0]}</div>
<div style="font-weight:800;font-size:{40 if st else 34}px;color:{T["cor"]};margin-top:10px">{w[2]} imperiais <span style="font-weight:600;font-size:22px;color:#7a8ca3;letter-spacing:.08em;text-transform:uppercase">· {w[1]}</span></div>
<div style="display:flex;flex-direction:column;gap:{12 if st else 10}px;margin-top:{30 if st else 22}px">{rows}</div></div></body>'''
        o = _out(slug, f'barril-vencedor-{kind}.png')
        k.render(html, o, h=H, check="document.getElementById('c').getBoundingClientRect().bottom"); outs.append(o)
    return outs


# ======================================================================
# 7. GALERIA DE FOTOS: 4:5 + símbolo TP + capa com chip/título/data
#    fotos já escolhidas, por ordem; a primeira é a capa
# ======================================================================
def galeria(slug, fotos, titulo, data_txt, pasta='galeria'):
    T = k.tema(slug); outs = []
    for i, f in enumerate(fotos, 1):
        src = _crop45(f, _out(slug, f'{pasta}/_{i:02d}.jpg'))
        capa = i == 1
        over = (f'''<div style="position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(to top,rgba(10,20,40,.88),rgba(10,20,40,.5) 55%,rgba(10,20,40,0))"></div>
<div style="position:absolute;left:64px;right:64px;bottom:64px"><div style="display:inline-block;background:{T["cor"]};font-weight:900;font-stretch:115%;font-size:26px;letter-spacing:.06em;padding:7px 18px;text-transform:uppercase">{k.cfg(slug)["nome"]}</div>
<div class="k" style="font-size:150px;line-height:.9;letter-spacing:-.03em;margin-top:14px">{titulo}</div><div class="is" style="font-size:48px;margin-top:8px">{data_txt}</div></div>''') if capa else ''
        html = f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1350,"#000")}</style><body>
<img src="file://{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">{over}
<img src="{k.LOGOS}branco_simbolo20.png" style="position:absolute;right:44px;top:40px;height:46px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.35))"></body>'''
        o = _out(slug, f'{pasta}/{pasta}-{i:02d}.jpg'); k.render(html, o); outs.append(o)
    return outs
