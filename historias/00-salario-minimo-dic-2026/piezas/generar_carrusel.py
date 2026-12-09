import sys, json
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
BLUE="#257de0"; BLUE_L="#9cc3f0"; GRAY="#c9c9c9"; INK="#191919"; INK2="#5c5c5c"; BG="#ffffff"
W,H=1080,1350
css=f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Inter,sans-serif;color:{INK};background:#eee}}
.s{{width:{W}px;height:{H}px;background:{BG};padding:96px 88px 80px;position:relative;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}}
.k{{font-size:26px;font-weight:600;color:{BLUE};letter-spacing:.02em;text-transform:uppercase;margin-bottom:28px}}
h1{{font-size:68px;line-height:1.1;font-weight:700;letter-spacing:-.01em}}
h2{{font-size:52px;line-height:1.15;font-weight:700;letter-spacing:-.01em;margin-bottom:24px}}
p{{font-size:32px;line-height:1.4;color:{INK2};margin-top:20px}}
p b{{color:{INK}}}
.ft{{position:absolute;left:88px;right:88px;bottom:56px;display:flex;justify-content:space-between;font-size:22px;color:{INK2};border-top:2px solid #e6e6e6;padding-top:22px}}
.big{{font-size:220px;font-weight:800;color:{BLUE};line-height:1;letter-spacing:-.03em}}
svg text{{font-family:Inter,sans-serif}}
"""
def foot(n,tot): return f'<div class="ft"><span>Factfulness Colombia</span><span>{n} / {tot}</span></div>'
T=6
slides=[]
# 1 portada
slides.append(f"""<div class="s"><div class="k">Respuesta a la pregunta del lunes</div>
<div class="big" style="margin-top:40px">6 de 10</div>
<h1 style="margin-top:36px">personas que trabajan en Colombia ganan un salario mínimo o menos al mes.</h1>
<p style="margin-top:44px">Cuenta a todos: con contrato o por su cuenta, formales e informales. Datos del DANE, enero a octubre de 2025.</p>{foot(1,T)}</div>""")
# 2 barras
rows=[("Menos de 1 mínimo",48.9,BLUE),("Exactamente 1 mínimo",10.3,BLUE),("Más de 1 a 2 mínimos",26.1,GRAY),("Más de 2 a 3 mínimos",6.8,GRAY),("Más de 3 mínimos",6.7,GRAY)]
x0,maxw,bh,gap,y0=0,470,92,40,20
svg=[f'<svg width="904" height="{y0+len(rows)*(bh+gap)+10}" viewBox="0 0 904 {y0+len(rows)*(bh+gap)+10}">']
for i,(lab,v,c) in enumerate(rows):
    y=y0+i*(bh+gap); w=v/48.9*maxw
    svg.append(f'<text x="0" y="{y+bh/2+10}" font-size="28" fill="{INK}">{lab}</text>')
    svg.append(f'<rect x="340" y="{y}" width="{w:.1f}" height="{bh}" rx="4" fill="{c}"/>')
    svg.append(f'<text x="{340+w+14:.1f}" y="{y+bh/2+12}" font-size="34" font-weight="700" fill="{INK}">{str(v).replace(".",",")}</text>')
svg.append("</svg>")
slides.append(f"""<div class="s"><div class="k">Cómo se reparte el ingreso</div>
<h2>De cada 100 personas que trabajan, 59 ganan un mínimo o menos</h2>
<div style="margin-top:36px">{''.join(svg)}</div>
<p style="font-size:26px">Personas de cada 100 según su ingreso por el trabajo principal, enero-octubre de 2025. Solo 13 de cada 100 ganan más de dos mínimos. Un 1,1&nbsp;% no informó su ingreso.</p>{foot(2,T)}</div>""")
# 3 quiénes: barra partida
ind=7230/11387*100; asa=100-ind
bw=904
svg3=f'''<svg width="{bw}" height="300" viewBox="0 0 {bw} 300">
<rect x="0" y="40" width="{bw*ind/100-2:.1f}" height="120" rx="4" fill="{BLUE}"/>
<rect x="{bw*ind/100+2:.1f}" y="40" width="{bw*asa/100-2:.1f}" height="120" rx="4" fill="{GRAY}"/>
<text x="0" y="220" font-size="64" font-weight="800" fill="{BLUE}">{round(ind)}</text>
<text x="0" y="262" font-size="28" fill="{INK}">trabajan por su cuenta</text>
<text x="{bw}" y="220" font-size="64" font-weight="800" fill="{INK2}" text-anchor="end">{round(asa)}</text>
<text x="{bw}" y="262" font-size="28" fill="{INK}" text-anchor="end">son asalariados</text></svg>'''
slides.append(f"""<div class="s"><div class="k">Quiénes ganan menos del mínimo</div>
<h2>6 de cada 10 trabajan por su cuenta</h2>
<p style="margin-top:0">De cada 100 personas que ganan menos de un mínimo:</p>
<div style="margin-top:56px">{svg3}</div>
<p style="margin-top:56px">Quien trabaja por su cuenta no recibe un salario fijado por decreto: su ingreso depende de lo que venda o cobre.</p>{foot(3,T)}</div>""")
# 4 2025 vs 2026 stacked
def bar(y,a,b,lab):
    sc=904/82
    return f'''<text x="0" y="{y-16}" font-size="30" font-weight="700" fill="{INK}">{lab}</text>
<rect x="0" y="{y}" width="{a*sc-2:.1f}" height="96" rx="4" fill="{BLUE}"/>
<rect x="{a*sc+2:.1f}" y="{y}" width="{b*sc-2:.1f}" height="96" rx="4" fill="{BLUE_L}"/>
<text x="{a*sc/2:.1f}" y="{y+60}" font-size="32" font-weight="700" fill="#fff" text-anchor="middle">{str(a).replace(".",",")}</text>
<text x="{a*sc+b*sc+16:.1f}" y="{y+60}" font-size="32" font-weight="700" fill="{INK}">+ {str(b).replace(".",",")} = {str(round(a+b,1)).replace(".",",")}</text>'''
svg4=f'''<svg width="904" height="400" viewBox="0 0 904 400">
{bar(60,48.9,10.3,"Enero-octubre 2025")}{bar(250,53.4,4.8,"Enero-septiembre 2026")}</svg>'''
slides.append(f"""<div class="s"><div class="k">Ojo con las cifras de 2026</div>
<h2>La cifra de 2026 está en debate, pero la suma casi no cambia</h2>
<div style="display:flex;gap:36px;font-size:26px;color:{INK};margin-top:8px"><span><span style="display:inline-block;width:22px;height:22px;background:{BLUE};border-radius:4px;vertical-align:-3px"></span> Menos de 1 mínimo</span><span><span style="display:inline-block;width:22px;height:22px;background:{BLUE_L};border-radius:4px;vertical-align:-3px"></span> Exactamente 1 mínimo</span></div>
<div style="margin-top:40px">{svg4}</div>
<p style="font-size:28px">En 2026 el DANE registró menos personas con exactamente un mínimo y más por debajo. Expertos discuten si es un cambio real o un efecto de que la gente redondea su ingreso al responder. Por eso preguntamos por "un mínimo o menos".</p>{foot(4,T)}</div>""")
# 5 lecturas
slides.append(f"""<div class="s"><div class="k">Qué dice el dato y qué no</div>
<h2>El dato no dice cuánto debe subir el mínimo</h2>
<p><b>Una lectura:</b> si 6 de cada 10 ganan eso o menos, el mínimo está alto frente a lo que produce el trabajador típico, y eso empuja a la informalidad.</p>
<p><b>Otra lectura:</b> el trabajo en Colombia paga poco, y el aumento protege a quienes tienen contrato.</p>
<p>El dato es compatible con las dos. Lo que sí muestra es a cuántas personas les queda cerca, o por debajo, la cifra que se está negociando.</p>{foot(5,T)}</div>""")
# 6 fuente
slides.append(f"""<div class="s"><div class="k">Fuente y método</div>
<h2>De dónde sale cada cifra</h2>
<p><b>DANE, Gran Encuesta Integrada de Hogares.</b> Ocupados según el ingreso de su trabajo principal frente al salario mínimo, total nacional, enero a octubre de 2025.</p>
<p>Cifras de 2026: DANE, citadas por prensa y por confirmar en el cuadro oficial.</p>
<p>Datos en CSV, notas y correcciones:<br><b>github.com/zirano-admin/factfulness-colombia</b></p>
<p>¿Ve un error? Escríbanos y lo corregimos a la vista.</p>{foot(6,T)}</div>""")
html=f"<!DOCTYPE html><html lang=es><meta charset=utf-8><style>{css}</style><body>{''.join(slides)}</body></html>"
(out/"carrusel.html").write_text(html,encoding="utf-8")
