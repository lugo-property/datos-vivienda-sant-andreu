# Años de alquiler que cuesta un piso usado, por barrio. Lee los CSV de datos/ y escribe datos/anos-de-alquiler-….csv e index.html.
# Uso: python generar_pagina.py <carpeta con los CSV> <carpeta de salida>
import csv, html, json, os, sys
E, S = sys.argv[1:3]
leer = lambda f: list(csv.DictReader(open(os.path.join(E, f), encoding='utf-8-sig')))
V, A = leer('compraventas-sant-andreu-por-barrio-2026.csv'), leer('alquiler-sant-andreu-por-barrio-2024-2026.csv')
PER, TRI = '2025-10/2026-09', ('2025-T3', '2025-T4', '2026-T1', '2026-T2')
F = []
for n in dict.fromkeys(x['nombre'] for x in V):
    v = next(x for x in V if x['nombre'] == n and x['vivienda'] == 'usada' and x['periodo'] == PER)
    a = [x for x in A if x['nombre'] == n and x['trimestre'] in TRI and x['alquiler_medio_eur_mes'] and x['contratos']]
    if not v['precio_medio_eur'] or len(a) != 4: continue
    c = sum(int(x['contratos']) for x in a); r = sum(float(x['alquiler_medio_eur_mes']) * int(x['contratos']) for x in a) / c
    F.append(dict(ambito=v['ambito'], codigo=v['codigo'], nombre=n, compraventas=int(v['compraventas']), precio=float(v['precio_medio_eur']), contratos=c, alquiler=r, anos=float(v['precio_medio_eur']) / (r * 12)))
F.sort(key=lambda x: -x['anos'])
os.makedirs(os.path.join(S, 'datos'), exist_ok=True)
CSV = 'anos-de-alquiler-por-barrio-sant-andreu-2026-t3.csv'
with open(os.path.join(S, 'datos', CSV), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow('ambito codigo nombre periodo_ventas compraventas precio_medio_eur periodo_alquiler contratos alquiler_medio_ponderado_eur_mes anos_de_alquiler'.split())
    for x in F: w.writerow([x['ambito'], x['codigo'], x['nombre'], PER, x['compraventas'], f"{x['precio']:.0f}", '2025-07/2026-06', x['contratos'], f"{x['alquiler']:.2f}", f"{x['anos']:.1f}"])
mil = lambda n: f'{n:,.0f}'.replace(',', '.'); dec = lambda n: f'{n:.1f}'.replace('.', ',')
b = {x['nombre']: x for x in F}; barrios = [x for x in F if x['ambito'] == 'barrio']; mx, mn = barrios[0], barrios[-1]; bcn = b['Barcelona']
assert mx['nombre'] == 'Sant Andreu' and mn['nombre'] == 'La Trinitat Vella' and 29.5 < bcn['anos'] < 30, 'revisar los textos: han cambiado los extremos'
tope = mx['anos']
barra = ''.join(f'''<li class="{'media' if x['ambito'] != 'barrio' else 'barrio'}" data-n="{html.escape(x['nombre'])}" tabindex="0"><span class="n">{html.escape(x['nombre'])}</span><span class="p"><i style="--r:{x['anos'] / tope:.4f}"></i><b>{dec(x['anos'])}</b></span><span class="t" role="tooltip">{mil(x['precio'])} € de precio medio · {mil(x['alquiler'])} € de alquiler al mes</span></li>''' for x in F)
fila = ''.join(f"<tr><th scope=\"row\">{html.escape(x['nombre'])}</th><td>{dec(x['anos'])}</td><td>{mil(x['precio'])} €</td><td>{mil(x['alquiler'])} €</td><td>{mil(x['compraventas'])}</td><td>{mil(x['contratos'])}</td></tr>" for x in F)
opc = ''.join(f"<option value=\"{x['anos']:.2f}\">{html.escape(x['nombre'])}</option>" for x in barrios)
URL, WEB, GUIA = 'https://lugo-property.github.io/datos-vivienda-sant-andreu/', 'https://www.lugoproperty.com/', 'https://www.lugoproperty.com/guias/precio-vivienda-sant-andreu-de-palomar'
REPO = 'https://github.com/lugo-property/datos-vivienda-sant-andreu'
TIT = 'Cuántos años de alquiler cuesta un piso en Sant Andreu, por barrio'
DES = f"Un piso usado cuesta {mx['anos']:.0f} años de alquiler medio en el barrio de Sant Andreu y {mn['anos']:.0f} en la Trinitat Vella. Datos oficiales de la Generalitat, tabla y CSV."
LD = {'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Años de alquiler que cuesta un piso usado en los barrios de Sant Andreu (Barcelona)', 'description': DES, 'url': URL, 'inLanguage': 'es', 'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True, 'temporalCoverage': '2025-07/2026-09', 'spatialCoverage': 'Distrito de Sant Andreu, Barcelona', 'creator': {'@type': 'Organization', 'name': 'Lugo Property', 'url': WEB}, 'isBasedOn': ['https://habitatge.gencat.cat/ca/dades/'], 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': URL + 'datos/' + CSV}]}
P = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TIT}</title>
<meta name="description" content="{DES}">
<link rel="canonical" href="{URL}">
<meta property="og:title" content="{TIT}"><meta property="og:description" content="{DES}"><meta property="og:type" content="article"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}graficos/precio-piso-usado-por-barrio-sant-andreu-2026-t3.png"><meta property="og:locale" content="es_ES">
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>
<style>
:root{{color-scheme:light dark;--f:#fff;--t:#191919;--t2:#595959;--l:#e3e6e6;--c:#0b6c74;--g:#b3babb;--b:#7f8788;--s:#f3f7f7}}
@media(prefers-color-scheme:dark){{:root{{--f:#191919;--t:#efefef;--t2:#a8a8a8;--l:#343737;--c:#3bbcc6;--g:#596163;--b:#7d8587;--s:#222626}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--f);color:var(--t);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
main,footer{{max-width:760px;margin:0 auto;padding:0 20px}}main{{padding-top:44px}}
h1{{font-size:clamp(1.75rem,5.4vw,2.6rem);line-height:1.15;letter-spacing:-.02em;margin:0 0 16px;text-wrap:balance}}h2{{font-size:1.35rem;line-height:1.25;margin:48px 0 10px;letter-spacing:-.01em}}
p{{margin:0 0 14px}}a{{color:var(--c);text-underline-offset:3px}}.e{{font-size:1.12rem}}.m{{color:var(--t2);font-size:.92rem}}
.g{{list-style:none;margin:22px 0 8px;padding:0}}.g li{{position:relative;display:grid;grid-template-columns:minmax(118px,190px) 1fr;gap:12px;align-items:center;padding:7px 0;border-radius:6px;outline-offset:2px}}
.p{{display:flex;align-items:center;gap:8px;min-width:0}}.p i{{display:block;flex:none;width:calc((100% - 48px)*var(--r));height:18px;background:var(--c);border-radius:0 4px 4px 0;min-width:2px}}.media .p i{{background:var(--g)}}.media .n{{color:var(--t2)}}.p b{{font-variant-numeric:tabular-nums}}
.t{{display:none;position:absolute;right:0;bottom:100%;background:var(--t);color:var(--f);font-size:.85rem;padding:5px 9px;border-radius:6px;z-index:2}}.g li:hover .t,.g li:focus .t{{display:block}}.g li.sel .n{{font-weight:700}}
form{{background:var(--s);border-radius:12px;padding:20px;display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}}label{{display:block;font-size:.92rem;color:var(--t2)}}input,select{{width:100%;margin-top:4px;font:inherit;padding:10px 12px;border:1px solid var(--b);border-radius:8px;background:var(--f);color:var(--t)}}output{{grid-column:1/-1;font-size:1.08rem;min-height:3.2em}}
.w{{overflow-x:auto;margin-bottom:16px}}@media(max-width:560px){{.g li{{grid-template-columns:1fr;gap:3px}}}}table{{border-collapse:collapse;width:100%;font-size:.95rem;font-variant-numeric:tabular-nums}}th,td{{padding:9px 10px;text-align:right;border-bottom:1px solid var(--l);white-space:nowrap}}th:first-child{{text-align:left;font-weight:500}}thead th{{color:var(--t2);font-weight:500;font-size:.86rem;white-space:normal}}
footer{{margin-top:56px;padding-top:20px;padding-bottom:48px;border-top:1px solid var(--l)}}li{{margin-bottom:4px}}
</style>
</head>
<body>
<main>
<h1>{TIT}</h1>
<p class="e">Con lo que cuesta un piso usado en el barrio de Sant Andreu se pagan {mx['anos']:.0f} años de alquiler medio. En la Trinitat Vella, dentro del mismo distrito, {mn['anos']:.0f}. En toda Barcelona salen casi {bcn['anos'] + .1:.0f}.</p>
<h2>Años de alquiler por barrio</h2>
<ul class="g" aria-label="Años de alquiler que cuesta un piso usado">{barra}</ul>
<p class="m">En gris, las medias del distrito y de la ciudad. Baró de Viver no aparece: hubo pocas ventas y muy pocos contratos, y la Generalitat no publica sus medias de este periodo.</p>
<h2>Prueba con tu piso</h2>
<form onsubmit="return false">
<label>Precio del piso (€)<input id="pr" type="number" inputmode="numeric" min="1" step="1000" placeholder="{mx['precio']:.0f}"></label>
<label>Alquiler al mes (€)<input id="al" type="number" inputmode="numeric" min="1" step="10" placeholder="{mx['alquiler']:.0f}"></label>
<label>Barrio con el que comparar<select id="ba">{opc}</select></label>
<output id="re" for="pr al ba">Escribe un precio y un alquiler. La cuenta se hace en tu navegador y no se guarda nada.</output>
</form>
<h2>Las cifras</h2>
<div class="w" tabindex="0" role="region" aria-label="Tabla de cifras por zona"><table><thead><tr><th scope="col">Zona</th><th scope="col">Años de alquiler</th><th scope="col">Precio medio</th><th scope="col">Alquiler medio al mes</th><th scope="col">Ventas</th><th scope="col">Contratos</th></tr></thead><tbody>{fila}</tbody></table></div>
<p><a href="datos/{CSV}" download>Descargar esta tabla en CSV</a>. También están los datos de partida: <a href="datos/compraventas-sant-andreu-por-barrio-2026.csv" download>ventas</a> y <a href="datos/alquiler-sant-andreu-por-barrio-2024-2026.csv" download>alquileres</a> por barrio.</p>
<h2>Cómo se calcula</h2>
<p>El precio medio del piso usado vendido entre octubre de 2025 y septiembre de 2026 se divide entre doce meses de alquiler medio. El alquiler sale de los contratos registrados entre julio de 2025 y junio de 2026, y cada trimestre pesa según los contratos que tuvo.</p>
<p>Los pisos que se venden y los que se alquilan son distintos, también en tamaño, así que la cifra sirve para comparar barrios. No incluye hipoteca, impuestos ni gastos. En la Trinitat Vella solo hubo {mn['contratos']} contratos en un año y en el Bon Pastor {b['El Bon Pastor']['contratos']}: ahí la media cambia con pocas firmas.</p>
<h2>Fuentes y uso</h2>
<p>Generalitat de Catalunya, Secretaria d'Habitatge: <a href="https://habitatge.gencat.cat/ca/dades/indicadors_estadistiques/estadistiques_de_construccio_i_mercat_immobiliari/estadistica-de-les-compravendes/compravendes-habitatges-Barcelona/">compraventas inscritas en el Registro</a> y <a href="https://habitatge.gencat.cat/ca/dades/indicadors_estadistiques/estadistiques_de_construccio_i_mercat_immobiliari/mercat_de_lloguer/lloguers-barcelona-per-districtes-i-barris/">alquileres con fianza depositada</a>. Descargadas el 22 de diciembre de 2026. El cálculo es de Lugo Property.</p>
<p>Puedes reutilizar la tabla y los gráficos con licencia <a href="https://creativecommons.org/licenses/by/4.0/deed.es">CC BY 4.0</a>, citando a Lugo Property y la fuente de los datos. El método y los archivos están en el <a href="{REPO}">repositorio de GitHub</a>.</p>
</main>
<footer class="m"><p>Lo prepara <a href="{WEB}">Lugo Property</a>, una inmobiliaria familiar de Sant Andreu de Palomar, en Barcelona. En la <a href="{GUIA}">guía de precios del distrito</a> tienes el precio por metro de cada barrio y su evolución desde 2017.</p></footer>
<script>
(function(){{var p=document.getElementById('pr'),a=document.getElementById('al'),b=document.getElementById('ba'),r=document.getElementById('re'),t0=r.textContent;
function f(n){{return n.toFixed(1).replace('.',',')}}
function c(){{var n=b.options[b.selectedIndex].text;document.querySelectorAll('.g li').forEach(function(l){{l.classList.toggle('sel',l.dataset.n===n)}});
var P=+p.value,A=+a.value;if(!(P>0&&A>0)){{r.textContent=t0;return}}var y=P/(A*12),m=+b.value,d=y-m;
r.textContent='Ese piso cuesta '+f(y)+' años de su alquiler. La media de '+n+' es de '+f(m)+' años'+(Math.abs(d)<.05?', la misma.':': '+f(Math.abs(d))+(d>0?' menos.':' más.'))}}
[p,a,b].forEach(function(e){{e.addEventListener('input',c)}});c()}})();
</script>
</body>
</html>
'''
open(os.path.join(S, 'index.html'), 'w', encoding='utf-8', newline='\n').write(P)
for x in F: print(x['nombre'], dec(x['anos']), mil(x['precio']), mil(x['alquiler']), x['contratos'])
