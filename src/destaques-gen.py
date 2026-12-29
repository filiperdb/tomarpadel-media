import os
I={
'reservas':'<rect x="3" y="4" width="18" height="17" rx="2.5"/><path d="M8 2v4M16 2v4M9 14.5l2 2 4-4.5"/>',
'precario':'<path d="M4 10h11M4 14h8M19 6a7.7 7.7 0 0 0-5.2-2A7.9 7.9 0 0 0 6 12c0 4.4 3.5 8 7.8 8 2 0 3.8-.8 5.2-2"/>',
'clube':'<rect x="6" y="2.5" width="12" height="19" rx="1.2"/><path d="M3.5 12h17M6 7.5h12M6 16.5h12M12 7.5v9"/>',
'trofeu':'<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
'bola':'<circle cx="12" cy="12" r="9.5"/><path d="M6.2 4.6c2.6 2 2.6 12.8 0 14.8M17.8 4.6c-2.6 2-2.6 12.8 0 14.8"/>',
'aulas':'<g transform="rotate(-35 12 12)"><rect x="6.2" y="1.6" width="11.6" height="13.4" rx="5.8"/><path d="M10.4 15v2.2M13.6 15v2.2"/><rect x="10.3" y="17" width="3.4" height="5.6" rx="1.2"/></g><g stroke="none" fill="currentColor"><circle cx="7.6" cy="8.6" r=".85"/><circle cx="9.9" cy="7.0" r=".85"/><circle cx="9.3" cy="10.3" r=".85"/><circle cx="11.6" cy="8.7" r=".85"/><circle cx="11.0" cy="12.0" r=".85"/><circle cx="13.3" cy="10.4" r=".85"/><circle cx="12.2" cy="5.5" r=".85"/></g>',
'bar':'<path d="M17 11h1a3 3 0 0 1 0 6h-1M9 12v6M13 12v6M14 7.5c-1 0-1.44.5-3 .5s-2-.5-3-.5-1.72.5-2.5.5a2.5 2.5 0 0 1 0-5c.78 0 1.57.5 2.5.5S9.44 2 11 2s2 1.5 3 1.5 1.72-.5 2.5-.5a2.5 2.5 0 0 1 0 5c-.78 0-1.5-.5-2.5-.5Z"/><path d="M5 8v12a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V8"/>',
'parceiros':'<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>'}
H=[('01-reservas','Reservas','reservas'),('02-precario','Preçário','precario'),('03-o-clube','O Clube','clube'),('04-natal-2026','Natal 2026','trofeu'),('05-mini-torneios','Mini-torneios','bola'),('06-aulas','Aulas','aulas'),('07-bar','Bar','bar'),('08-parceiros','Parceiros','parceiros'),('09-templarios','Templários','trofeu'),('10-open','Open','trofeu'),('11-aniversario','Aniversário','trofeu'),('12-interclub','Interclub','trofeu')]
BG='background:radial-gradient(circle at 50% 50%,#1f5c9a 0%,#15406e 62%,#11365e 100%)'
def svg(k,size,col='#fff'): return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" style="color:#fff">{I[k]}</svg>'
pages={}
RED='#e0213f'
for f,lab,k in H:
    pages['cover-'+f]=(1080,1920,f'<body style="margin:0;width:1080px;height:1920px;{BG};display:flex;align-items:center;justify-content:center">{svg(k,400,RED if f.startswith("04") else "#fff")}</body>')
pages['perfil']=(1080,1080,f'<body style="margin:0;width:1080px;height:1080px;{BG};display:flex;align-items:center;justify-content:center"><img src="file:///home/claude/print/logo-branco-vertical.svg" style="width:700px"></body>')
cells=''.join(f'<div style="text-align:center;width:200px"><div style="width:160px;height:160px;margin:0 auto;border-radius:50%;border:3px solid #555;padding:4px"><div style="width:100%;height:100%;border-radius:50%;{BG};display:flex;align-items:center;justify-content:center">{svg(k,64,RED if f.startswith("04") else "#fff")}</div></div><div style="color:#fff;font:500 22px system-ui;margin-top:12px">{lab}</div></div>' for f,lab,k in H)
pages['_sheet']=(1160,1180,f'<body style="margin:0;width:1160px;height:1180px;background:#0c0f16;padding:40px;box-sizing:border-box;font-family:system-ui"><div style="display:flex;align-items:center;gap:36px;margin-bottom:40px"><div style="width:230px;height:230px;border-radius:50%;overflow:hidden;{BG};display:flex;align-items:center;justify-content:center"><img src="file:///home/claude/print/logo-branco-vertical.svg" style="width:150px"></div><div style="color:#fff"><div style="font-weight:700;font-size:36px">TomarPadel 2.0</div><div style="opacity:.7;font-size:22px;margin-top:8px">Foto de perfil e destaques finais</div></div></div><div style="display:flex;flex-wrap:wrap;gap:20px 16px">{cells}</div></body>')
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h,body) in pages.items():
        open('t.html','w').write('<!doctype html><meta charset=utf-8>'+body)
        pg=b.new_page(viewport={'width':w,'height':h});pg.goto('file:///home/claude/dest/t.html');pg.wait_for_timeout(300);pg.screenshot(path=f'out/{n}.png');pg.close()
    b.close()
