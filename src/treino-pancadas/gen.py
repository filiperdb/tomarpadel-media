import random, sys, os
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.dirname(__file__)) + '/'
ROOT = os.path.abspath(R + '../../') + '/'
A = ROOT + 'kit-torneio/assets/'
OUT = ROOT + '2026-12/treino-pancadas/'
AZ = '#5fd0f5'

random.seed(7)
dots = ''.join(f'<circle cx="{random.gauss(560,170):.0f}" cy="{random.gauss(420,200):.0f}" r="{random.choice([1,1,1.5,2,2.5,3.5,5]) }" fill="{random.choice([AZ,AZ,"#8fdcf7","#ffffff","#1a6fb8"])}" opacity="{random.uniform(.25,.9):.2f}"/>' for _ in range(420))

ICON = {
 'raq': f'<svg viewBox="0 0 48 48" fill="none" stroke="{AZ}" stroke-width="2.6" stroke-linecap="round"><ellipse cx="27" cy="18" rx="12" ry="13"/><path d="M19 28 9 40"/><g fill="{AZ}" stroke="none"><circle cx="23" cy="13" r="1.4"/><circle cx="28" cy="12" r="1.4"/><circle cx="32" cy="16" r="1.4"/><circle cx="24" cy="19" r="1.4"/><circle cx="29" cy="20" r="1.4"/><circle cx="26" cy="25" r="1.4"/></g></svg>',
 'alvo': f'<svg viewBox="0 0 48 48" fill="none" stroke="{AZ}" stroke-width="2.6" stroke-linecap="round"><circle cx="24" cy="24" r="13"/><circle cx="24" cy="24" r="6.5"/><circle cx="24" cy="24" r="1.6" fill="{AZ}"/><path d="M24 4v7M24 37v7M4 24h7M37 24h7"/></svg>',
 'graf': f'<svg viewBox="0 0 48 48" fill="none" stroke="{AZ}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M10 40V31M19 40V25M28 40V20M37 40V13"/><path d="M9 24 19 15l7 5 12-11"/><path d="M32 9h6v6"/></svg>',
 'rel': f'<svg viewBox="0 0 48 48" fill="none" stroke="{AZ}" stroke-width="2.8" stroke-linecap="round"><circle cx="24" cy="24" r="17"/><path d="M24 13v11l7 5"/></svg>',
 'cal': f'<svg viewBox="0 0 48 48" fill="none" stroke="{AZ}" stroke-width="2.6" stroke-linecap="round"><rect x="7" y="10" width="34" height="31" rx="4"/><path d="M7 19h34M16 6v8M32 6v8"/><g fill="{AZ}" stroke="none"><circle cx="16" cy="27" r="1.6"/><circle cx="24" cy="27" r="1.6"/><circle cx="32" cy="27" r="1.6"/><circle cx="16" cy="34" r="1.6"/><circle cx="24" cy="34" r="1.6"/></g></svg>',
}

BASE = f"""
@font-face{{font-family:'Archivo';src:url('{A}fonts/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'IS';src:url('{A}fonts/instrument-italic.woff2')}}
@page{{size:297mm 210mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1123px;height:794px;overflow:hidden}}
body{{font-family:Archivo;color:#fff;background:radial-gradient(ellipse 70% 90% at 78% 45%,#1a5590 0%,#123a66 38%,#0b2645 72%,#081d36 100%);position:relative;-webkit-print-color-adjust:exact}}
.frame{{position:absolute;inset:22px;border:1.5px solid {AZ};border-radius:18px;opacity:.85}}
.splash{{position:absolute;left:560px;top:0;width:563px;height:794px}}
.player{{position:absolute;right:34px;bottom:118px;height:575px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.45))}}
.glow{{position:absolute;right:40px;top:120px;width:520px;height:560px;border-radius:50%;background:radial-gradient(circle,rgba(95,208,245,.28),rgba(95,208,245,0) 65%)}}
.k{{font-weight:800;letter-spacing:.32em;text-transform:uppercase;font-size:12px;color:{AZ}}}
.t{{font-weight:900;font-stretch:112%;text-transform:uppercase;line-height:.86;letter-spacing:-.01em}}
.hl{{color:{AZ}}}
.rule{{display:flex;align-items:center;gap:16px}}
.rule:before,.rule:after{{content:'';height:1.5px;background:{AZ};flex:1;opacity:.8}}
.box{{border:1.5px solid {AZ};border-radius:12px;background:rgba(8,29,54,.72);display:flex;align-items:center;gap:14px}}
.box svg{{flex:none}}
"""

def splash():
    return f'<div class="glow"></div><svg class="splash" viewBox="0 0 563 794">{dots}</svg>'

def html_cartaz():
    feats = [('raq','Foco total','Atenção exclusiva para evoluir todos os detalhes do teu jogo.'),
             ('alvo','Técnica apurada','Trabalha precisão, timing e consistência em cada tipo de pancada.'),
             ('graf','Progresso real','Treinos personalizados para alcançares os teus objetivos mais rapidamente.')]
    fh = ''.join(f'<div style="flex:1;text-align:center;padding:0 14px;{"border-left:1.5px solid rgba(95,208,245,.6)" if i else ""}">'
                 f'<div style="width:64px;height:64px;margin:0 auto 14px;border:2px solid {AZ};border-radius:50%;display:flex;align-items:center;justify-content:center">{ICON[ic]}</div>'
                 f'<div style="font-weight:800;font-size:15px;text-transform:uppercase;letter-spacing:.04em;color:{AZ};margin-bottom:8px">{t}</div>'
                 f'<div style="font-size:13.5px;line-height:1.45;color:#dbe6f0">{d}</div></div>' for i,(ic,t,d) in enumerate(feats))
    return f"""<html><head><style>{BASE}
.feat svg{{width:34px;height:34px}}</style></head><body>
{splash()}<img class="player" src="{R}jogador.png">
<div class="frame"></div>
<img src="{A}logos/branco_horizontal.png" style="position:absolute;left:62px;top:58px;height:46px">
<div style="position:absolute;left:62px;top:136px;width:600px">
  <div class="t" style="font-size:84px">Treino de</div>
  <div class="t hl" style="font-size:92px;margin-top:6px">Pancadas</div>
  <div class="rule" style="margin-top:26px;width:560px"><span style="font-weight:700;letter-spacing:.2em;font-size:15px;text-transform:uppercase">Treino específico e individual</span></div>
  <div style="display:flex;align-items:center;gap:22px;margin-top:22px;width:600px"><div style="font-size:18px;line-height:1.45;font-weight:500;flex:1">Sessões individuais focadas na <b class="hl">tua técnica, precisão e consistência</b> em cada pancada.</div>
  <div class="box" style="padding:12px 18px;flex:none">{ICON['rel'].replace('<svg','<svg width="44" height="44"')}
  <div><div style="font-weight:800;font-size:12px;letter-spacing:.14em">DURAÇÃO</div><div class="t hl" style="font-size:40px;line-height:1">1H30</div></div></div></div>
  <div class="feat" style="display:flex;margin-top:34px;width:600px;margin-left:-14px">{fh}</div>
</div>
</div>
<div class="rule" style="position:absolute;left:62px;width:620px;top:664px"><span class="k" style="font-size:15px;letter-spacing:.38em">Foco · Técnica · Progresso</span></div>
<div style="position:absolute;left:62px;bottom:44px;display:flex;align-items:center;gap:26px">
  <span style="font-family:IS;font-size:30px">A tua <span class="hl">evolução.</span> O nosso compromisso.</span></div>
<div class="box" style="position:absolute;right:62px;bottom:40px;padding:10px 18px">{ICON['cal'].replace('<svg','<svg width="38" height="38"')}
  <div><div style="font-weight:800;font-size:14px;letter-spacing:.06em">TREINOS TODO O ANO</div><div style="font-size:14px;color:#dbe6f0;margin-top:2px">Horários flexíveis</div></div></div>
</body></html>"""

def html_voucher(nome):
    return f"""<html><head><style>{BASE}</style></head><body>
{splash()}<img class="player" src="{R}jogador.png">
<div class="frame"></div>
<img src="{A}logos/branco_horizontal.png" style="position:absolute;left:62px;top:58px;height:46px">
<div style="position:absolute;left:62px;top:130px;width:600px">
  <div class="t" style="font-size:88px">Voucher</div>
  <div class="t hl" style="font-size:104px;margin-top:4px">Oferta</div>
  <div class="rule" style="margin-top:22px;width:420px"><span style="font-weight:700;letter-spacing:.24em;font-size:14px">OFERTA PARA</span></div>
  <div style="font-family:IS;font-size:62px;line-height:1.05;margin-top:4px">{nome}</div>
  <div style="height:1.5px;background:{AZ};width:560px;margin-top:16px;opacity:.8"></div>
  <div style="display:flex;align-items:center;margin-top:16px;width:560px">
    <div style="display:flex;align-items:center;gap:14px;flex:1.4">{ICON['raq'].replace('<svg','<svg width="50" height="50"')}
      <div><div style="font-weight:800;font-size:19px;letter-spacing:.02em">TREINO DE PANCADAS</div><div class="hl" style="font-weight:800;font-size:19px">INDIVIDUAL</div></div></div>
    <div style="width:1.5px;height:56px;background:{AZ};opacity:.7;margin:0 22px"></div>
    <div style="display:flex;align-items:center;gap:14px;flex:1">{ICON['rel'].replace('<svg','<svg width="50" height="50"')}
      <div><div style="font-weight:800;font-size:14px;letter-spacing:.14em">DURAÇÃO</div><div class="t hl" style="font-size:40px;line-height:1">1H30</div></div></div>
  </div>
  <div style="margin-top:16px;font-size:17px;line-height:1.45;width:540px;color:#e6eef6">Aperfeiçoa as tuas pancadas, ganha consistência e eleva o teu jogo ao próximo nível.</div>
</div>
<div class="rule" style="position:absolute;left:62px;width:600px;top:600px"><span class="k" style="font-size:14px;letter-spacing:.36em">Foco · Técnica · Progresso</span></div>
<div class="box" style="position:absolute;left:62px;bottom:40px;padding:10px 18px">{ICON['cal'].replace('<svg','<svg width="38" height="38"')}
  <div><div style="font-weight:800;font-size:14px;letter-spacing:.06em">VÁLIDO POR 3 MESES</div><div style="font-size:14px;color:#dbe6f0;margin-top:2px">A partir da data de emissão</div></div></div>
<div style="position:absolute;right:62px;bottom:52px;text-align:right">
  <div style="font-family:IS;font-size:30px">A tua <span class="hl">evolução.</span> O nosso compromisso.</div></div>
</body></html>"""

def render(html, name):
    p = R + name + '.html'; open(p, 'w').write(html)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width':1123,'height':794}, device_scale_factor=3.125)
        pg.goto('file://' + p); pg.wait_for_timeout(500)
        pg.screenshot(path=OUT + name + '.png'); pg.pdf(path=OUT + name + '.pdf', width='297mm', height='210mm', print_background=True)
        b.close()
    from PIL import Image
    Image.open(OUT + name + '.png').convert('RGB').save(OUT + name + '.jpg', quality=93); os.remove(OUT + name + '.png')

render(html_cartaz(), 'TomarPadel-Treino-Pancadas-A4')
render(html_voucher('André Castro'), 'TomarPadel-Voucher-Treino-Pancadas-Andre-Castro-A4')
