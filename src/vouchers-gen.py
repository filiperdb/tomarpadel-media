A='file:///home/claude/bk/'
FONT=f"""@font-face{{font-family:'Archivo';src:url('{A}assets/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'Instrument Serif';src:url('{A}assets/instrument-italic.woff2');font-style:italic}}"""
W,H=85,55
import json
ROWS=json.load(open('rows.json'))
def card(n):
    nm,tm,ct=ROWS[n-1]
    return f'''<div class="c">
<img src="{A}logos/branco_simbolo20.png" class="lg">
<div class="no">Nº {n:03d}</div>
<div class="sr">Oferta Torneio de Natal</div>
<div class="tt">Voucher <span>1h30</span></div>
<div class="nm">{nm}</div><div class="tm">{(tm+" · ") if tm!="TBD" else ""}{ct}</div>
<div class="sig"><span>Data</span><i style="flex:0 0 16mm"></i><span>Rubrica do funcionário</span><i style="flex:1"></i></div><div class="cond">Válido para 1 jogador num jogo de 1h30, ao fim de semana ou em horário off peak (2ª a 6ª, 09:00 às 18:00). Válido até 01/12/2027. Pessoal e intransmissível.</div></div>'''
CSS=f'''@page{{size:A4;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font-family:Archivo;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;position:relative;page-break-after:always;overflow:hidden}}
.grid{{position:absolute;left:{(210-2*W)/2}mm;top:{(297-5*H)/2}mm;display:grid;grid-template-columns:repeat(2,{W}mm);grid-auto-rows:{H}mm}}
.c{{position:relative;width:{W}mm;height:{H}mm;overflow:hidden;color:#fff;background:radial-gradient(120% 120% at 100% 0%,#1f5a96 0%,#15406e 50%,#0f3157 100%)}}
.band{{position:absolute;left:0;top:0;bottom:0;width:2.2mm;background:#e0213f}}
.lg{{position:absolute;left:6mm;top:5mm;height:7mm}}
.no{{position:absolute;right:5mm;top:5.6mm;font-weight:800;font-size:7pt;letter-spacing:.12em;color:#bfd84a}}
.sr{{position:absolute;left:6mm;top:13.4mm;font-family:'Instrument Serif';font-style:italic;font-size:11pt;color:#5fd0f5}}
.tt{{position:absolute;left:6mm;top:18.2mm;font-weight:900;font-stretch:112%;font-size:19pt;line-height:1;letter-spacing:-.02em;text-transform:uppercase}}
.tt span{{color:#ff4d63}}
.nm{{position:absolute;left:6mm;right:5mm;top:27.6mm;font-weight:800;font-size:8.5pt;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.tm{{position:absolute;left:6mm;right:5mm;top:31.8mm;font-size:6pt;color:#c9d7e6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.cond{{position:absolute;left:6mm;right:5mm;bottom:3.6mm;font-size:5pt;line-height:1.4;color:#c9d7e6;padding-top:0}}
.m{{position:absolute;background:#000}}.sig{{position:absolute;left:6mm;right:5mm;top:36.6mm;height:8mm;background:#fff;border-radius:1.2mm;padding:0 2.4mm 1.6mm;display:flex;align-items:flex-end;gap:1.6mm;font-size:5.4pt;font-weight:700;color:#15406e;letter-spacing:.04em}}.sig i{{display:block;height:0;border-bottom:.2mm solid #15406e;margin-bottom:.3mm}}.sig span+i+span{{margin-left:2mm}}'''
def marks():
    x0=(210-2*W)/2;y0=(297-5*H)/2;out=''
    for i in range(3):
        x=x0+i*W
        out+=f'<div class="m" style="left:{x-.1}mm;top:{y0-6}mm;width:.2mm;height:4mm"></div><div class="m" style="left:{x-.1}mm;top:{y0+5*H+2}mm;width:.2mm;height:4mm"></div>'
    for j in range(6):
        y=y0+j*H
        out+=f'<div class="m" style="top:{y-.1}mm;left:{x0-6}mm;height:.2mm;width:4mm"></div><div class="m" style="top:{y-.1}mm;left:{x0+2*W+2}mm;height:.2mm;width:4mm"></div>'
    return out
nums=list(range(1,85));pages=''
for k in range(0,84,10):
    pages+='<div class="pg">'+marks()+'<div class="grid">'+''.join(card(n) for n in nums[k:k+10])+'</div></div>'
html=f'<!doctype html><meta charset=utf-8><style>{FONT}{CSS}</style><body>{pages}</body>'
open('v.html','w').write(html)
single=f'<!doctype html><meta charset=utf-8><style>{FONT}{CSS}body{{width:{W}mm;height:{H}mm}}</style><body>{card(1)}</body>'
open('one.html','w').write(single)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    pg.goto('file:///home/claude/vouch/v.html');pg.wait_for_timeout(1000);pg.pdf(path='vouchers-torneio-natal-84.pdf',format='A4',print_background=True,prefer_css_page_size=True)
    pg2=b.new_page(viewport={'width':322,'height':208},device_scale_factor=4);pg2.goto('file:///home/claude/vouch/one.html');pg2.wait_for_timeout(800);pg2.screenshot(path='voucher-preview.png',clip={'x':0,'y':0,'width':321.26,'height':207.87})
    b.close()
