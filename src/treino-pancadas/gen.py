import os, sys
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.dirname(__file__)) + '/'
ROOT = os.path.abspath(R + '../../') + '/'
A = ROOT + 'kit-torneio/assets/'
OUT = ROOT + '2026-12/treino-pancadas/'
N, ND, LB, BL = '#15406e', '#0d2c4f', '#5fd0f5', '#1a6fb8'

BASE = f"""
@font-face{{font-family:'Archivo';src:url('{A}fonts/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'IS';src:url('{A}fonts/instrument-italic.woff2')}}
@page{{size:297mm 210mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1123px;height:794px;overflow:hidden}}
body{{font-family:Archivo;color:#fff;position:relative;-webkit-print-color-adjust:exact;
 background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)}}
.is{{font-family:IS;color:{LB}}}
.h{{font-weight:900;font-stretch:112%;line-height:.92;letter-spacing:-.035em}}
.player{{position:absolute;right:40px;bottom:34px;height:620px}}
.card{{background:#fff;color:{N};border-radius:18px}}
.l{{font-weight:800;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:{BL}}}
.v{{white-space:nowrap;font-weight:900;font-stretch:90%;font-size:34px;line-height:1;margin-top:6px}}
.n{{font-weight:600;font-size:13px;opacity:.65;margin-top:5px}}
.logo{{position:absolute;left:64px;top:56px;height:34px}}
.foot{{position:absolute;left:64px;bottom:44px;font-family:IS;font-size:24px;opacity:.9}}
"""

def card(cols, w=610):
    return (f'<div class="card" style="display:flex;padding:22px 0;width:{w}px">' +
            ''.join(f'<div style="flex:1;padding:0 22px;{"border-left:1.5px solid rgba(21,64,110,.13)" if i else ""}">'
                    f'<div class="l">{l}</div><div class="v">{v}</div><div class="n">{n}</div></div>' for i,(l,v,n) in enumerate(cols)) + '</div>')

def html_cartaz():
    items = [('Foco total','Atenção exclusiva para evoluir todos os detalhes do teu jogo.'),
             ('Técnica apurada','Trabalha precisão, timing e consistência em cada tipo de pancada.'),
             ('Progresso real','Treinos personalizados para alcançares os teus objetivos mais rapidamente.')]
    li = ''.join(f'<div style="display:flex;gap:12px;margin-top:14px"><div style="width:8px;height:8px;border-radius:50%;background:{LB};margin-top:7px;flex:none"></div>'
                 f'<div style="font-size:16px;line-height:1.4"><b>{t}.</b> <span style="opacity:.8">{d}</span></div></div>' for t,d in items)
    return f"""<html><head><style>{BASE}</style></head><body>
<img class="player" src="{R}jogador.png">
<img class="logo" src="{A}logos/branco_horizontal.png">
<div style="position:absolute;left:64px;top:118px;width:640px">
  <div class="h" style="font-size:84px">Treino de<br>pancadas.</div>
  <div class="is" style="font-size:52px;line-height:1.05;margin-top:6px">Específico e individual.</div>
  <div style="font-size:18px;line-height:1.45;margin-top:16px;width:540px;opacity:.9">Sessões individuais focadas na tua técnica, precisão e consistência em cada pancada.</div>
  <div style="width:560px;margin-top:6px">{li}</div>
  <div style="margin-top:22px">{card([('Duração','1h30','Por sessão'),('Treinos','Todo o ano','Horários flexíveis')])}</div>
</div>
<div class="foot">A tua evolução. O nosso compromisso.</div>
</body></html>"""

def html_voucher(nome, prof, tel):
    return f"""<html><head><style>{BASE}</style></head><body>
<div style="position:absolute;left:560px;top:120px;width:563px;height:674px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 60px,#000 75%,transparent 98%)">
<svg width="563" height="674" viewBox="0 0 1080 1293" preserveAspectRatio="none" style="position:absolute;inset:0;mix-blend-mode:screen;opacity:.42"><defs><filter id="g"><feGaussianBlur stdDeviation="3"/></filter></defs>
<g stroke="#bfefff" stroke-width="3" filter="url(#g)"><line x1="60" y1="40" x2="1537" y2="300"/><line x1="60" y1="40" x2="1470" y2="553"/><line x1="60" y1="40" x2="1359" y2="790"/><line x1="60" y1="40" x2="1209" y2="1004"/><line x1="60" y1="40" x2="1024" y2="1189"/><line x1="60" y1="40" x2="810" y2="1339"/><line x1="60" y1="40" x2="573" y2="1450"/><line x1="60" y1="40" x2="320" y2="1517"/><line x1="1020" y1="40" x2="760" y2="1517"/><line x1="1020" y1="40" x2="507" y2="1450"/><line x1="1020" y1="40" x2="270" y2="1339"/><line x1="1020" y1="40" x2="56" y2="1189"/><line x1="1020" y1="40" x2="-129" y2="1004"/><line x1="1020" y1="40" x2="-279" y2="790"/><line x1="1020" y1="40" x2="-390" y2="553"/><line x1="1020" y1="40" x2="-457" y2="300"/></g><g stroke="#ffffff" stroke-width="1.4"><line x1="60" y1="40" x2="1537" y2="300"/><line x1="60" y1="40" x2="1470" y2="553"/><line x1="60" y1="40" x2="1359" y2="790"/><line x1="60" y1="40" x2="1209" y2="1004"/><line x1="60" y1="40" x2="1024" y2="1189"/><line x1="60" y1="40" x2="810" y2="1339"/><line x1="60" y1="40" x2="573" y2="1450"/><line x1="60" y1="40" x2="320" y2="1517"/><line x1="1020" y1="40" x2="760" y2="1517"/><line x1="1020" y1="40" x2="507" y2="1450"/><line x1="1020" y1="40" x2="270" y2="1339"/><line x1="1020" y1="40" x2="56" y2="1189"/><line x1="1020" y1="40" x2="-129" y2="1004"/><line x1="1020" y1="40" x2="-279" y2="790"/><line x1="1020" y1="40" x2="-390" y2="553"/><line x1="1020" y1="40" x2="-457" y2="300"/></g></svg></div>
<img src="{R}jogadora-duo.png" style="position:absolute;right:26px;bottom:40px;height:540px">
<img class="logo" src="{A}logos/branco_horizontal.png">
<div style="position:absolute;left:64px;top:132px;width:640px">
  <div class="h" style="font-size:96px">Voucher<br>oferta.</div>
  <div class="is" style="font-size:52px;line-height:1.05;margin-top:6px">Para {nome}.</div>
  <div style="font-size:18px;line-height:1.45;margin-top:22px;width:520px;opacity:.9">Aperfeiçoa as tuas pancadas, ganha consistência e eleva o teu jogo ao próximo nível.</div>
  <div style="margin-top:28px">{card([('Treino','Pancadas','Individual'),('Duração','1h30','Uma sessão'),('Válido','3 meses','A partir da emissão')], 566)}</div>
  <div style="display:flex;gap:34px;margin-top:22px;font-size:16px;line-height:1.35">
    <div><div style="opacity:.7">Professor</div><div style="font-weight:800;font-size:20px">{prof}</div></div>
    <div><div style="opacity:.7">Para agendar</div><div style="font-weight:800;font-size:20px;color:#5fd0f5">{tel}</div></div></div>
</div>
<div class="foot">A tua evolução. O nosso compromisso.</div>
</body></html>"""

def render(html, name):
    p = R + name + '.html'; open(p, 'w').write(html)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width':1123,'height':794}, device_scale_factor=3.125)
        pg.goto('file://' + p); pg.wait_for_timeout(500)
        pg.screenshot(path=OUT + name + '.png'); pg.pdf(path=OUT + name + '.pdf', width='297mm', height='210mm', print_background=True)
        b.close()
    os.remove(p)
    from PIL import Image
    Image.open(OUT + name + '.png').convert('RGB').save(OUT + name + '.jpg', quality=93); os.remove(OUT + name + '.png')

if 'cartaz' in sys.argv: render(html_cartaz(), 'TomarPadel-Treino-Pancadas-A4')
render(html_voucher('Inês Rodrigues','Ricardo Santos','918 999 240'), 'TomarPadel-Voucher-Treino-Pancadas-Ines-Rodrigues-A4')
