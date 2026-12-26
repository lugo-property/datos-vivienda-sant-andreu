# Genera los CSV, los gráficos y el informe a partir de los Excel oficiales de la Generalitat.
# Uso: python generar.py <carpeta con compravendes.xlsx, trimestral_bcn_lloguer.xlsx, trimestral_bcn_contractes.xlsx> <carpeta de salida>
# Con otro trimestre: descargar los tres Excel y cambiar PERIODOS, TRIM y ANUAL.
import csv, sys, textwrap
from pathlib import Path
import openpyxl
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
BARRIOS = {"57": "La Trinitat Vella", "58": "Baró de Viver", "59": "El Bon Pastor", "60": "Sant Andreu",
           "61": "La Sagrera", "62": "El Congrés i els Indians", "63": "Navas"}
PERIODOS = [("1t26", "2026-T1", "trimestre"), ("2t26", "2026-T2", "trimestre"), ("3t26", "2026-T3", "trimestre"),
            ("1t26acum_1any", "2025-04/2026-03", "12 meses"), ("2t26acum_1any", "2025-07/2026-06", "12 meses"),
            ("3t26acum_1any", "2025-10/2026-09", "12 meses")]
TRIM, ANUAL = "2026-T3", "2025-10/2026-09"

def num(x, dec):
    # 0 y «n.d.» en una columna de precio o superficie quieren decir «no hay dato publicado»
    return round(float(x), dec) if isinstance(x, (int, float)) and x else None

def ambito(r):
    cod, nom = r[0], str(r[1] or "").strip()
    if nom.startswith("Barcelona"): return ("ciudad", "", "Barcelona")
    if cod == 9 and nom == "Sant Andreu": return ("distrito", "9", "Distrito de Sant Andreu")
    if str(cod) in BARRIOS and cod is not None and int(cod) > 10: return ("barrio", str(cod), BARRIOS[str(cod)])
    return None

ventas = []
wb = openpyxl.load_workbook(src / "compravendes.xlsx", data_only=True)
for hoja, per, tipo in PERIODOS:
    for r in wb[hoja].iter_rows(min_row=10, values_only=True):
        a = ambito(r)
        if not a: continue
        # columnas: ventas C-F, superficie H-K, precio total M-O (miles), €/m² Q-S
        for viv, cv, cs, cp, cm in (("usada", 4, 9, 13, 17), ("nueva libre", 2, 7, 12, 16), ("total", 5, 10, 14, 18)):
            p = num(r[cp], 6)
            ventas.append(dict(ambito=a[0], codigo=a[1], nombre=a[2], periodo=per, tipo_periodo=tipo, vivienda=viv,
                compraventas=int(r[cv] or 0), superficie_media_m2_construidos=num(r[cs], 1),
                precio_medio_eur=round(p * 1000) if p else None, precio_medio_eur_m2_construido=num(r[cm], 2)))

alq = []
la = openpyxl.load_workbook(src / "trimestral_bcn_lloguer.xlsx", data_only=True)
lc = openpyxl.load_workbook(src / "trimestral_bcn_contractes.xlsx", data_only=True)
for an in ("2024", "2025", "2026"):
    con = {ambito(r): r for r in lc[an].iter_rows(values_only=True) if ambito(r)}
    for r in la[an].iter_rows(values_only=True):
        a = ambito(r)
        if not a: continue
        for t in range(4):
            c = con[a][2 + t]
            if not c: continue
            alq.append(dict(ambito=a[0], codigo=a[1], nombre=a[2], trimestre=f"{an}-T{t+1}", contratos=int(c), alquiler_medio_eur_mes=num(r[2 + t], 2)))

def guardar(nombre, filas):
    with open(out / nombre, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(filas[0])); w.writeheader(); w.writerows(filas)
    print(nombre, len(filas))
guardar("compraventas-sant-andreu-por-barrio-2026.csv", ventas)
guardar("alquiler-sant-andreu-por-barrio-2024-2026.csv", alq)

def v(nombre, per, viv="usada"):
    return next(x for x in ventas if x["nombre"] == nombre and x["periodo"] == per and x["vivienda"] == viv)
def al(nombre, t): return next(x for x in alq if x["nombre"] == nombre and x["trimestre"] == t)
def es(x, dec=0): return f"{x:,.{dec}f}".replace(",", "·").replace(".", ",").replace("·", ".")

TEAL, OCRE, GRIS, TINTA, TENUE = "#1F5F5B", "#C68A3A", "#6E7A77", "#1C2B2A", "#566260"
GRIS_BARRA = GRIS
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TINTA, "axes.edgecolor": "#D5DAD8"})
F_REG = "Fuente: Generalitat de Catalunya, Secretaria d'Habitatge, con datos del Col·legi de Registradors"
F_ALQ = "Fuente: Generalitat de Catalunya, Secretaria d'Habitatge, fianzas depositadas en el Incasòl"
PIE = "Gráfico: Lugo Property · lugoproperty.com · CC BY 4.0"

def barras(fichero, titulo, sub, filas, color, fuente, ref=None, vertical=False):
    """filas: (etiqueta, valor, texto dentro, nota). ref: (valor, texto)."""
    W, H = (10.8, 13.5) if vertical else (16, 9)
    k = 1.25 if vertical else 1.0
    fig = plt.figure(figsize=(W, H), dpi=100, facecolor="white")
    y0 = 0.955 if vertical else 0.94
    tit = textwrap.fill(titulo, 30 if vertical else 62)
    fig.text(0.055, y0, tit, fontsize=25 * k, fontweight="bold", va="top", linespacing=1.15)
    n = tit.count("\n") + 1
    alto_l = 25 * k * 1.35 / 72 / H
    subw = textwrap.fill(sub, 58 if vertical else 120)
    y1 = y0 - n * alto_l - 0.012
    fig.text(0.055, y1, subw, fontsize=13.5 * k, color=TENUE, va="top", linespacing=1.35)
    top = y1 - (subw.count("\n") + 1) * 13.5 * k * 1.4 / 72 / H - (0.05 if ref else 0.02)
    ax = fig.add_axes([0.25 if vertical else 0.19, 0.115, 0.70 if vertical else 0.75, top - 0.115])
    m = max(max(f[1] for f in filas), ref[0] if ref else 0) * (1.22 if vertical else 1.16)
    ax.set_xlim(0, m); ax.set_ylim(len(filas) - 0.45, -0.55)
    for i, (et, val, tx, nota) in enumerate(filas):
        h = 0.56
        ax.barh(i, val, height=h, color=GRIS_BARRA if et == "Barcelona" else color, zorder=2)
        ax.text(m * 0.012, i, tx, va="center", fontsize=16 * k, fontweight="bold", color="white", zorder=4)
        if nota: ax.text(val + m * 0.012, i, nota, va="center", fontsize=12.5 * k, color=TENUE, zorder=5,
                         bbox=dict(facecolor="white", edgecolor="none", pad=2.5))
        ax.text(-m * 0.015, i, textwrap.fill(et, 14 if vertical else 24), va="center", ha="right", fontsize=15 * k)
    if ref:
        ax.plot([ref[0]] * 2, [-0.55, len(filas) - 0.45], color=TINTA, lw=1.6, ls=(0, (4, 3)), zorder=3)
        ax.text(ref[0], -0.62, ref[1], fontsize=12.5 * k, color=TINTA, ha="center", va="bottom")
    ax.axis("off"); ax.plot([0, 0], [-0.55, len(filas) - 0.45], color="#D5DAD8", lw=1.5, zorder=1)
    fig.text(0.055, 0.058, textwrap.fill(fuente, 72 if vertical else 160), fontsize=11 * k, color=TENUE, va="bottom", linespacing=1.3)
    fig.text(0.055, 0.03, PIE, fontsize=11.5 * k, color=TEAL, fontweight="bold", va="bottom")
    fig.savefig(out / fichero); plt.close(fig); print(fichero)

NB = [b for b in BARRIOS.values()]
con = sorted((v(b, ANUAL) for b in NB if v(b, ANUAL)["precio_medio_eur_m2_construido"]), key=lambda x: -x["precio_medio_eur_m2_construido"])
d, bcn = v("Distrito de Sant Andreu", ANUAL), v("Barcelona", ANUAL)
f1 = [(x["nombre"], x["precio_medio_eur_m2_construido"], es(int(x["precio_medio_eur_m2_construido"] + .5)) + " €/m²", f'{x["compraventas"]} ventas') for x in con]
sub1 = "Precio medio por metro cuadrado construido de las ventas inscritas entre octubre de 2025 y septiembre de 2026. Baró de Viver (33 ventas) no tiene precio publicado"
r1 = (d["precio_medio_eur_m2_construido"], f'Media del distrito: {es(d["precio_medio_eur_m2_construido"])} €/m²')
for vert in (False, True):
    barras("precio-piso-usado-por-barrio-sant-andreu-2026-t3" + ("-vertical" if vert else "") + ".png", "Lo que cuesta el piso usado en cada barrio de Sant Andreu", sub1, f1, TEAL, F_REG, r1, vert)
f2 = [(x["nombre"], x["compraventas"], str(x["compraventas"]), "") for x in sorted((v(b, ANUAL) for b in NB), key=lambda x: -x["compraventas"])]
barras("compraventas-por-barrio-sant-andreu-2026-t3.png", "Dónde se venden más pisos usados en el distrito de Sant Andreu",
       f'Ventas de vivienda usada inscritas entre octubre de 2025 y septiembre de 2026: {es(d["compraventas"])} en todo el distrito', f2, TEAL, F_REG)
qa = sorted((al(b, "2026-T2") for b in NB if al(b, "2026-T2")["alquiler_medio_eur_mes"]), key=lambda x: -x["alquiler_medio_eur_mes"])
f3 = [(x["nombre"], x["alquiler_medio_eur_mes"], es(x["alquiler_medio_eur_mes"]) + " €/mes", f'{x["contratos"]} contratos') for x in qa]
ab = al("Barcelona", "2026-T2")["alquiler_medio_eur_mes"]
for vert in (False, True):
    barras("alquiler-medio-por-barrio-sant-andreu-2026-t2" + ("-vertical" if vert else "") + ".png", "Lo que cuesta alquilar en cada barrio de Sant Andreu",
       "Alquiler medio de los contratos firmados en el segundo trimestre de 2026. Baró de Viver no se publica por tener pocos contratos", f3, "#9A6420", F_ALQ, (ab, f"Barcelona: {es(ab)} €/mes"), vert)
f4 = [("Barcelona", bcn["precio_medio_eur_m2_construido"], es(bcn["precio_medio_eur_m2_construido"]) + " €/m²", f'{es(bcn["compraventas"])} ventas'),
      ("Distrito de Sant Andreu", d["precio_medio_eur_m2_construido"], es(d["precio_medio_eur_m2_construido"]) + " €/m²", f'{es(d["compraventas"])} ventas')]
dif = round((1 - d["precio_medio_eur_m2_construido"] / bcn["precio_medio_eur_m2_construido"]) * 100)
barras("sant-andreu-frente-a-barcelona-2026-t3.png", f"El piso usado se vende un {dif} % más barato en Sant Andreu que en la media de Barcelona",
       "Precio medio por metro cuadrado construido, ventas inscritas entre octubre de 2025 y septiembre de 2026", f4, TEAL, F_REG)

# ---------------------------------------------------------------- informe PDF
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
ft = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
pdfmetrics.registerFont(TTFont("DV", str(ft / "DejaVuSans.ttf"))); pdfmetrics.registerFont(TTFont("DVB", str(ft / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
GUIA = "https://www.lugoproperty.com/guias/precio-vivienda-sant-andreu-de-palomar"
REG = "https://habitatge.gencat.cat/ca/dades/indicadors_estadistiques/estadistiques_de_construccio_i_mercat_immobiliari/estadistica-de-les-compravendes/compravendes-habitatges-Barcelona/"
ALQ = "https://habitatge.gencat.cat/ca/dades/indicadors_estadistiques/estadistiques_de_construccio_i_mercat_immobiliari/mercat_de_lloguer/lloguers-barcelona-per-districtes-i-barris/"
P = ParagraphStyle("p", fontName="DV", fontSize=10, leading=15.5, textColor=colors.HexColor(TINTA), spaceAfter=7)
H = ParagraphStyle("h", parent=P, fontName="DVB", fontSize=15, leading=20, textColor=colors.HexColor(TEAL), spaceBefore=6, spaceAfter=7)
T = ParagraphStyle("t", parent=P, fontName="DVB", fontSize=25, leading=32, spaceAfter=12)
S = ParagraphStyle("s", parent=P, fontSize=13, leading=19, textColor=colors.HexColor(TENUE), spaceAfter=16)
C = ParagraphStyle("c", parent=P, fontSize=8, leading=12, textColor=colors.HexColor(TENUE))
def a(u, t): return f'<link href="{u}" color="{TEAL}">{t}</link>'
def img(f, w=170): return Image(str(out / f), width=w * mm, height=w * mm * 9 / 16)
def tabla(filas, anchos):
    t = Table(filas, colWidths=[x * mm for x in anchos], hAlign="LEFT")
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 9), ("FONT", (0, 0), (-1, 0), "DVB", 8.5), ("FONT", (0, -2), (-1, -1), "DVB", 9),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E6EEEC")), ("ALIGN", (1, 0), (-1, -1), "RIGHT"), ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor(TINTA)),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#D5DAD8")), ("TOPPADDING", (0, 0), (-1, -1), 4.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5)]))
    return t
def pie(cv, doc):
    cv.setFont("DV", 7.5); cv.setFillColor(colors.HexColor(TENUE))
    cv.drawString(20 * mm, 11 * mm, "Lugo Property · Calle Segre, 55, 08030 Barcelona · 932 71 40 36")
    cv.drawRightString(190 * mm, 11 * mm, f"www.lugoproperty.com · {doc.page}")
sd = lambda x, dec=0, u="": es(x, dec) + u if x else "sin dato"
def fila(n):
    x, q = v(n, ANUAL), v(n, TRIM)
    return [n, es(x["compraventas"]), es(x["superficie_media_m2_construidos"], 1), sd(x["precio_medio_eur"], 0, " €"), sd(x["precio_medio_eur_m2_construido"]), sd(q["precio_medio_eur_m2_construido"])]
orden = [x["nombre"] for x in con] + ["Baró de Viver", "Distrito de Sant Andreu", "Barcelona"]
hi, lo = con[0], con[-1]
dist70 = round((round(hi["precio_medio_eur_m2_construido"]) - round(lo["precio_medio_eur_m2_construido"])) * 70 / 1000) * 1000
qd, q2 = v("Distrito de Sant Andreu", TRIM), v("Distrito de Sant Andreu", "2026-T2")
tot, nue = v("Distrito de Sant Andreu", TRIM, "total"), v("Distrito de Sant Andreu", TRIM, "nueva libre")
qb = v("Barcelona", TRIM)
fa = lambda n: [n, es(al(n, "2026-T2")["contratos"]), sd(al(n, "2025-T2")["alquiler_medio_eur_mes"], 0, " €"), sd(al(n, "2026-T1")["alquiler_medio_eur_mes"], 0, " €"), sd(al(n, "2026-T2")["alquiler_medio_eur_mes"], 0, " €")]
E = [Spacer(1, 38 * mm), Paragraph("Precio de la vivienda en Sant Andreu, barrio a barrio", T),
  Paragraph("Compraventas hasta septiembre de 2026 y alquileres hasta junio de 2026, con datos oficiales de la Generalitat de Catalunya", S),
  Paragraph(f'Un piso usado de 70 m² construidos cuesta de media unos {es(dist70)} € más en La Sagrera que en la Trinitat Vella. Los dos barrios están en el mismo distrito de Barcelona.', ParagraphStyle("d", parent=P, fontSize=13, leading=20, spaceAfter=16)),
  Paragraph("Edición del 3.er trimestre de 2026, publicada en diciembre de 2026.", P),
  Paragraph("Elaborado por Lugo Property, inmobiliaria con oficina en la calle Segre, 55, en Sant Andreu de Palomar. " + a("https://www.lugoproperty.com/", "www.lugoproperty.com"), P),
  Paragraph("Las mismas cifras, explicadas para quien vende o compra: " + a(GUIA, "guía de precios de Sant Andreu"), P),
  Spacer(1, 10 * mm), Paragraph("Puedes reutilizar el informe, los gráficos y los CSV con licencia CC BY 4.0, citando a Lugo Property y la fuente de los datos.", C), PageBreak(),
  Paragraph("Cuánto cuesta el piso usado en cada barrio", H),
  Paragraph(f'Entre octubre de 2025 y septiembre de 2026 se inscribieron en el Registro {es(d["compraventas"])} ventas de vivienda usada en el distrito, a {es(d["precio_medio_eur_m2_construido"])} €/m² construido de media. En el conjunto de Barcelona fueron {es(bcn["precio_medio_eur_m2_construido"])} €/m², así que el distrito queda un {dif} % por debajo.', P),
  img("precio-piso-usado-por-barrio-sant-andreu-2026-t3.png"), Spacer(1, 4 * mm),
  tabla([["Barrio", "Ventas", "m² constr.", "Precio medio", "€/m²\n12 meses", "€/m²\n3.er trim."]] + [fila(n) for n in orden], [50, 18, 22, 28, 28, 28]),
  Spacer(1, 3 * mm), Paragraph("La estadística no publica el precio de Baró de Viver. Las cifras de un solo trimestre salen de entre 26 y 92 ventas por barrio y se mueven mucho.", C), PageBreak(),
  Paragraph("El tercer trimestre de 2026", H),
  Paragraph(f'De julio a septiembre se inscribieron {tot["compraventas"]} compraventas en el distrito: {qd["compraventas"]} de vivienda usada y {nue["compraventas"]} de obra nueva libre. El usado se vendió a {es(qd["precio_medio_eur_m2_construido"])} €/m², frente a los {es(q2["precio_medio_eur_m2_construido"])} €/m² del trimestre anterior. La media de Barcelona fue de {es(qb["precio_medio_eur_m2_construido"])} €/m².', P),
  img("sant-andreu-frente-a-barcelona-2026-t3.png", 150), Spacer(1, 5 * mm), Paragraph("Dónde se vende más", H),
  Paragraph(f'El barrio de Sant Andreu suma {v("Sant Andreu", ANUAL)["compraventas"]} de las {es(d["compraventas"])} ventas de usado del distrito en doce meses, casi una de cada tres. La Sagrera es el segundo, con {v("La Sagrera", ANUAL)["compraventas"]}.', P),
  img("compraventas-por-barrio-sant-andreu-2026-t3.png", 150), PageBreak(),
  Paragraph("Cuánto cuesta alquilar", H),
  Paragraph(f'La fuente del alquiler es otra: las fianzas que se depositan en el Incasòl. En el segundo trimestre de 2026, el último publicado, el alquiler medio del distrito fue de {es(al("Distrito de Sant Andreu", "2026-T2")["alquiler_medio_eur_mes"])} € al mes, frente a {es(ab)} € en Barcelona.', P),
  img("alquiler-medio-por-barrio-sant-andreu-2026-t2.png"), Spacer(1, 4 * mm),
  tabla([["Barrio", "Contratos 2T 2026", "2T 2025", "1T 2026", "2T 2026"]] + [fa(n) for n in [x["nombre"] for x in qa] + ["Baró de Viver", "Distrito de Sant Andreu", "Barcelona"]], [54, 36, 27, 27, 27]),
  Spacer(1, 3 * mm), Paragraph("La Generalitat no publica el alquiler medio de los barrios con menos de seis contratos en el trimestre.", C), PageBreak(),
  Paragraph("De dónde salen los datos", H),
  Paragraph("Compraventas: Generalitat de Catalunya, Secretaria d'Habitatge, con datos del Col·legi de Registradors. Archivo Trimestrals_Barcelona_2026.xlsx, hojas 3t26 y 3t26acum_1any. " + a(REG, "Ver la estadística de compraventas"), P),
  Paragraph("Alquileres: Generalitat de Catalunya, Secretaria d'Habitatge, a partir de las fianzas depositadas en el Incasòl. Archivos trimestral_bcn_lloguer.xlsx y trimestral_bcn_contractes.xlsx. " + a(ALQ, "Ver la estadística de alquileres"), P),
  Paragraph("Consultados el 22 de diciembre de 2026.", P),
  Paragraph("Cómo leerlos", H),
  Paragraph("Son medias de operaciones cerradas, medidas en metros construidos. Los anuncios y las tasaciones van por otro lado y no se pueden comparar directamente con estas cifras.", P),
  Paragraph("La suma de los barrios no cuadra con el total de la ciudad porque la Generalitat no pudo situar en el mapa algunas viviendas. En la obra nueva solo se cuenta la libre.", P),
  Paragraph("El precio de un piso concreto depende de la planta, el ascensor, la reforma y la calle. Estas medias sirven para comparar barrios.", P),
  Paragraph("Condiciones de uso", H),
  Paragraph("Puedes reutilizar este material citando a Lugo Property y la fuente de los datos (licencia CC BY 4.0 para el informe, los gráficos y la ordenación de las tablas). Los datos originales son de la Generalitat de Catalunya y conservan sus propias condiciones. Si nos enlazas, te lo agradecemos.", P),
  Paragraph("Quién lo hace", H),
  Paragraph("Lugo Property es una inmobiliaria familiar con oficina en la calle Segre, 55, en Sant Andreu de Palomar. Teléfono 932 71 40 36. " + a("https://www.lugoproperty.com/", "www.lugoproperty.com"), P)]
f = "informe-precio-vivienda-sant-andreu-2026-t3.pdf"
SimpleDocTemplate(str(out / f), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=20 * mm, bottomMargin=22 * mm,
  title="Precio de la vivienda en Sant Andreu, barrio a barrio (3.er trimestre de 2026)", author="Lugo Property", subject="Compraventas y alquileres por barrio en el distrito de Sant Andreu, Barcelona",
  keywords="Sant Andreu, Barcelona, vivienda, compraventas, alquiler, datos abiertos").build(E, onFirstPage=pie, onLaterPages=pie)
print(f, "diferencia 70 m²:", dist70)
