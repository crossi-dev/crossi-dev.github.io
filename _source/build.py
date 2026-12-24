"""Writes the static pages. Run: python3 _source/build.py [--game] [--out DIR]

All text lives here in both languages, side by side, so the two versions can't drift.
Figures come from numbers_site.py; nothing is typed by hand twice. Output has no scripts.
"""
import sys, importlib, html, json, pathlib, datetime as dt, argparse
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import numbers_site as numbers

ap = argparse.ArgumentParser()
ap.add_argument("--company", default="company", help="module with the texts of the two company projects")
ap.add_argument("--out", default=str(pathlib.Path(__file__).parent.parent))
A = ap.parse_args()
company = importlib.import_module(A.company)  # Mapp AI Autos and the document readers
ME = sys.modules[__name__]
import game
OUT = pathlib.Path(A.out)
N = numbers.load()
SITE = "https://cv.somosvelora.com/"
MAIL = "gestiones@somosvelora.com"
GH = "https://github.com/crossi-dev"
L = "en"

def t(en, es): return en if L == "en" else es
def n(v): return f"{v:,}" if L == "en" else f"{v:,}".replace(",", ".")
MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
MON = "January February March April May June July August September October November December".split()
def month(d): return f"{MON[d.month-1]} {d.year}" if L == "en" else f"{MES[d.month-1]} de {d.year}"
def day(d): return f"{MON[d.month-1]} {d.day}, {d.year}" if L == "en" else f"{d.day} de {MES[d.month-1]} de {d.year}"
def a(url, text): return f'<a href="{url}">{text}</a>'

NAMES = [("velora", "Velora"), ("mapp", "Mapp AI Autos"), ("lectores", None), ("juego", "Planet Escaper"), ("otros", None)]
CVAR = dict(velora="velora", mapp="mapp", lectores="readers", juego="game", otros="other")
def pname(k):
    return {"lectores": t("Document readers", "Lectores de documentos"), "otros": t("Other projects", "Otros proyectos")}.get(k) or dict(NAMES)[k]
HALF = dt.date(2026, 7, 26)  # on a phone the calendar is split in two

def calendar(start=None, end=None, cls=""):
    """One square per day, Monday on top."""
    s, g = 20, 5
    start = start or N["first"] - dt.timedelta(N["first"].weekday())
    cells, labels, seen = [], [], set()
    d = start
    end = end or N["last"]
    while d <= end:
        w, r = divmod((d - start).days, 7)
        x, y = w * (s + g), 26 + r * (s + g)
        c = N["top"].get(d)
        if d >= N["first"]:
            if c:
                top = c
                cells.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="var(--{CVAR[top]})"/>')
            else:
                cells.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="#fff" fill-opacity=".13"/>')
        if d.day <= 7 and d.weekday() == 0 and d.month not in seen:
            seen.add(d.month)
            labels.append(f'<text x="{x}" y="15">{(MON if L=="en" else MES)[d.month-1][:3]}</text>')
        d += dt.timedelta(1)
    width = ((end - start).days // 7 + 1) * (s + g) - g
    alt = t(f"Calendar from {day(N['first'])} to {day(N['last'])}. {N['days']} of {N['span']} days have commits.",
            f"Calendario del {day(N['first'])} al {day(N['last'])}. {N['days']} de {N['span']} días tienen commits.")
    return f'<svg class="{cls}" viewBox="0 0 {width} {26+7*(s+g)-g}" role="img" aria-label="{alt}">{"".join(labels)}{"".join(cells)}</svg>'

# ---------------------------------------------------------------- page shell
def page(path, title, desc, top, body, home=False):
    up = "../" * path.count("/")
    es = L == "es"
    base = path[3:] if es else path                       # same page without the language prefix
    root = up + ("es/" if es else "")                     # home of this language
    other = (up + base) if es else (up + "es/" + base)
    url = SITE + path
    nav = f'''<nav aria-label="{t('Main','Principal')}">
<a class="me" href="{root or './'}">Carlos Rossi</a>
<a href="{root}#featured">{t('Projects','Proyectos')}</a>
<a href="{root}#open-source">{t('Open source','Código abierto')}</a>
<a href="{root}#background">{t('Experience','Experiencia')}</a>
<a href="#contact">{t('Contact','Contacto')}</a>
<a href="{other or './'}" hreflang="{t('es','en')}" lang="{t('es','en')}">{t('Español','English')}</a>
</nav>'''
    ld = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": "Carlos Rossi", "url": SITE,
        "jobTitle": "AI Engineer and Full-Stack Developer", "email": "mailto:" + MAIL, "sameAs": [GH],
        "address": {"@type": "PostalAddress", "addressLocality": "Mendoza", "addressCountry": "AR"},
        "knowsLanguage": ["en", "es"], "knowsAbout": ["AI agents", "Multi-agent systems", "Model Context Protocol", "TypeScript", "Node.js", "React", "PostgreSQL", "Google Cloud"]}, ensure_ascii=False)
    doc = f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE+base}">
<link rel="alternate" hreflang="es" href="{SITE}es/{base}">
<link rel="alternate" hreflang="x-default" href="{SITE+base}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Carlos Rossi">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og-image.png">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="{t('Carlos Rossi, AI engineer and full-stack developer','Carlos Rossi, ingeniero de IA y desarrollador full stack')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2036d6">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/favicon-180.png">
<link rel="preload" href="{up}assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}site.css">
{'<script type="application/ld+json">'+ld+'</script>' if home else ''}
</head>
<body>
<a class="skip" href="#main">{t('Skip to content','Ir al contenido')}</a>
{top.replace('@NAV@', nav)}
<main id="main">
{body}
</main>
<footer class="end" id="contact"><div class="wrap">
<h2>{t("Let's talk","Hablemos")}</h2>
<p class="lede">{t("I'm looking for a team that builds products with AI and wants someone who takes them all the way to production. I'm in Mendoza, Argentina (GMT-3), and I work US business hours, remotely.",
"Busco un equipo que haga productos con IA y quiera a alguien que los lleve hasta producción. Estoy en Mendoza, Argentina (GMT-3), y trabajo en horario de Estados Unidos, en remoto.")}</p>
<div class="actions"><a class="btn solid" href="mailto:{MAIL}">{MAIL}</a><a class="btn" href="{up}assets/Carlos-Rossi-CV.pdf">{t('Download my CV (PDF)','Descargar mi CV (PDF, en inglés)')}</a></div>
<div class="foot"><span>© 2026 Carlos Rossi</span><a href="{GH}">GitHub</a><a href="{root or './'}">{t('Home','Inicio')}</a></div>
</div></footer>
</body>
</html>
'''
    f = OUT / path / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")

# ---------------------------------------------------------------- illustrations
SAMPLE = lambda: t("Illustration with sample data.", "Ilustración con datos de ejemplo.")

def pic_velora():
    rows = t([("Catalog", "Finds the product, its price and the stock"), ("Sales", "Registers the sale and updates the stock"),
              ("Payments", "Creates a MercadoPago link"), ("Messages", "Sends it to Ana on WhatsApp"),
              ("Invoicing", "Prepares the ARCA electronic invoice"), ("Shipping", "Quotes and prepares the delivery")],
             [("Catálogo", "Encuentra el producto, el precio y el stock"), ("Ventas", "Registra la venta y actualiza el stock"),
              ("Pagos", "Crea un link de MercadoPago"), ("Mensajes", "Se lo manda a Ana por WhatsApp"),
              ("Facturación", "Prepara la factura electrónica de ARCA"), ("Envíos", "Cotiza y prepara la entrega")])
    return f'''<figure class="pic"><p class="bubble">{t("Sold two backpacks to Ana. Send her the payment link.","Le vendí dos mochilas a Ana. Mandale el link de pago.")}</p>
<ol class="flow">{"".join(f"<li><b>{x}</b><span>{y}</span></li>" for x, y in rows)}</ol>
<figcaption>{t("What one message sets in motion.","Lo que pone en marcha un solo mensaje.")} {SAMPLE()}</figcaption></figure>'''

# ---------------------------------------------------------------- shared facts
P = N["proj"]
def measures(k):
    """(figure, label) pairs for the size of a project; only what has been counted."""
    p = P[k]
    return [(n(p["app"] + p["testloc"]), t("lines of code", "líneas de código")), (n(p["testloc"]), t("of those lines are tests", "de esas líneas son pruebas")),
            (n(p["tests"]), t("test files", "archivos de prueba")), (n(p["prs"]), t("merged pull requests", "pull requests integrados")),
            (n(p["commits"]), t("commits", "commits")), (n(p["days"]), t("days with commits", "días con commits"))]
def effort(k):
    p = P[k]
    return t(f"{n(p['app'] + p['testloc'])} lines of code, tests included. {n(p['commits'])} commits on {p['days']} days since {month(p['first'])}.",
             f"{n(p['app'] + p['testloc'])} líneas de código, con sus pruebas. {n(p['commits'])} commits en {p['days']} días desde {month(p['first'])}.")
def size_block(items, note):
    return f'''<section class="sec"><div class="wrap"><h2>{t("Its size","Su tamaño")}</h2><ul class="nums plain">{"".join(f"<li><b>{x}</b> <span>{y}</span></li>" for x, y in items)}</ul>
<p class="how plain">{note}</p></div></section>'''
COUNTED = lambda: t("Lines leave out blanks, comments, generated files, dependencies, data and documents. Commits leave out merges, bots and other people's work. I write software with Claude Code, which is why the counts are high.",
                    "Las líneas no cuentan las vacías, los comentarios, los archivos generados, las dependencias, los datos ni los documentos. Los commits no cuentan merges, bots ni trabajo de otras personas. Escribo software con Claude Code, y por eso los números son altos.")
def size(k):
    team = t("The readers are a team project, and I wrote about 60% of their lines. ", "Los lectores son un trabajo en equipo, y escribí cerca del 60% de sus líneas. ") if k == "lectores" else ""
    return size_block(measures(k), team + COUNTED())
def video(slug, up, poster_alt, note):
    langs = [(L, True), ("es" if L == "en" else "en", False)]
    tracks = "".join(f'<track kind="{"subtitles" if l == "es" else "captions"}" srclang="{l}" label="{dict(en="English", es="Español")[l]}" src="{up}assets/video/{slug}.{l}.vtt"{" default" if d and l == "es" else ""}>' for l, d in langs)
    return f'''<section class="sec soft"><div class="wrap"><h2>{t("Watch it work","Miralo funcionando")}</h2>
<video class="film" controls playsinline preload="metadata" width="1920" height="1080" poster="{up}assets/video/{slug}.webp" aria-label="{poster_alt}"><source src="{up}assets/video/{slug}.mp4" type="video/mp4">{tracks}</video>
<p class="how plain">{note}</p></div></section>'''

def proj(id_, color, title, meta, body, points, eff, links, pic):
    return f'''<section class="proj" id="{id_}" style="--c:var(--{color})"><div class="wrap"><div class="text">
<h2>{title}</h2><p class="meta">{meta}</p><p>{body}</p>
<ul class="points">{"".join(f"<li>{x}</li>" for x in points)}</ul>
<p class="effort">{eff}</p><p class="links">{links}</p></div>
{pic}</div></section>'''

def sizes():
    """Lines of code per project as bars: app and tests, on one scale."""
    top = max(P[k]["app"] + P[k]["testloc"] for k in ("velora", "mapp", "lectores"))
    bar = lambda k: "".join(f'<i class="{c}" style="width:{P[k][x] / top * 100:.2f}%"></i>' for c, x in (("app", "app"), ("tst", "testloc")))
    li = "".join(f'''<li style="--c:var(--{CVAR[k]})"><div><h3>{pname(k)}</h3><b>{n(P[k]["app"] + P[k]["testloc"])}</b></div><div class="bar" aria-hidden="true">{bar(k)}</div>
<p>{t(f"{n(P[k]['app'])} of app and {n(P[k]['testloc'])} of tests", f"{n(P[k]['app'])} de aplicación y {n(P[k]['testloc'])} de pruebas")}{t(". A team project: I wrote about 60%.", ". Es un trabajo en equipo: escribí cerca del 60%.") if k == "lectores" else ""}</p></li>''' for k in ("velora", "mapp", "lectores"))
    return f'''<section class="sec soft" id="size"><div class="wrap"><h2>{t("Lines of code","Líneas de código")}</h2>
<p class="intro">{t("The solid part of each bar is the app, and the striped part is its tests.","La parte llena de cada barra es la aplicación, y la rayada son sus pruebas.")}</p><ul class="bars">{li}</ul></div></section>'''
def rows(items): return '<ul class="rows">' + "".join(f"<li><div>{x}</div><div>{y}</div></li>" for x, y in items) + "</ul>"

# ---------------------------------------------------------------- home
def home():
    path = "" if L == "en" else "es/"
    up = "../" * path.count("/")
    keys = [k for k, _ in NAMES if k in N["present"]]
    stats = [(n(N["days"]), t("days with commits since March 4", "días con commits desde el 4 de marzo")),
             (t(f"{N['weeks']} of {N['all_weeks']}", f"{N['weeks']} de {N['all_weeks']}"), t("weeks with commits", "semanas con commits")),
             (n(N["weekend"]), t("of those days were a Saturday or a Sunday", "de esos días fueron sábado o domingo")),
             (n(N["long_days"]), t("of them have ten hours or more between the first commit and the last", "tienen diez horas o más entre el primer commit y el último"))]
    top = f'''<header class="top" id="top"><div class="wrap">@NAV@
<div class="hero"><h1>Carlos Rossi</h1>
<p class="role">{t("AI engineer and full-stack developer. I build AI products end to end and keep them running in production.",
"Ingeniero de IA y desarrollador full stack. Construyo productos con IA de punta a punta y los mantengo en producción.")}</p>
<p class="lede">{t("That means the agents, the app people use, the database underneath and the servers it runs on. Three of my projects are live today: one runs commerce from a chat, one is built for the daily work of a car insurance brokerage, and one reads insurance paperwork.",
"Eso incluye los agentes, la aplicación que usa la gente, la base de datos y los servidores. Tres de mis proyectos están en producción hoy: uno maneja un comercio desde un chat, otro está hecho para el trabajo diario de un productor de seguros de autos y otro lee papeles de seguros.")}</p>
<div class="actions"><a class="btn solid" href="#featured">{t("See the projects","Ver los proyectos")}</a><a class="btn" href="{up}assets/Carlos-Rossi-CV.pdf">{t("Download my CV (PDF)","Descargar mi CV (PDF, en inglés)")}</a><a class="btn" href="{GH}">GitHub</a></div></div>
<div class="days">{calendar(cls="long")}{calendar(end=HALF, cls="half")}{calendar(start=HALF + dt.timedelta(1), cls="half")}
<ul class="key">{"".join(f'<li><i style="background:var(--{CVAR[k]})"></i>{pname(k)}</li>' for k in keys)}</ul>
<ul class="nums">{"".join(f"<li><b>{x}</b> <span>{y}</span></li>" for x, y in stats)}</ul>
<p class="how">{t(f"That is {n(N['commits'])} commits in all, and the longest run was {N['run'][0]} days in a row, from May 2 to 21. Each square is a day between {day(N['first'])} and {day(N['last'])}, in the color of the project with the most commits that day. I counted only my own commits on the main branch of my repositories, without merges, bots or duplicates. The code is written with Claude Code, and that explains the pace.",
f"Son {n(N['commits'])} commits en total, y la racha más larga fue de {N['run'][0]} días seguidos, del 2 al 21 de mayo. Cada cuadrado es un día entre el {day(N['first'])} y el {day(N['last'])}, con el color del proyecto que tuvo más commits ese día. Conté solo mis commits en la rama principal de mis repositorios, sin merges, bots ni duplicados. El código está escrito con Claude Code, y eso explica el ritmo.")}</p>
</div></div></header>'''
    case = lambda slug, txt: f'<a class="more" href="{slug}/">{txt}</a>'
    b = '<div id="featured">'
    b += proj("work", "velora", "Velora", t("Founder and sole developer. Live in production on Google Cloud.", "Fundador y único desarrollador. En producción en Google Cloud."),
      t("I built Velora on my own, to show what commerce run by agents can do from end to end. You write one message, and a team of agents takes it from the catalog to the sale, the payment link, the invoice and the shipment.",
        "Construí Velora yo solo, para mostrar qué puede hacer un comercio manejado por agentes, de punta a punta. Escribís un mensaje y un equipo de agentes lo lleva del catálogo a la venta, el link de pago, la factura y el envío."),
      t(["A supervisor coordinates eight specialist agents, and each one signs its messages.", "Claude, ChatGPT and Gemini can run the same shop through an MCP server with 61 live tools.", "Web app, database and integrations with MercadoPago, ARCA invoicing and WhatsApp.",
         f"Try it without an account: {a(GH+'/velora-mcp-demo','velora-mcp-demo')} is a public server with 50 of its tools over sample data.",
         f"Read the code: {a(GH+'/velora-track3','velora-track3')} is the agent layer as I entered it in the Google for Startups AI Agents Challenge, Track 3, in June 2026."],
        ["Un supervisor coordina ocho agentes especialistas, y cada uno firma sus mensajes.", "Claude, ChatGPT y Gemini pueden manejar el mismo comercio con un servidor MCP de 61 herramientas activas.", "Aplicación web, base de datos e integraciones con MercadoPago, facturación de ARCA y WhatsApp.",
         f"Para probar sin cuenta: {a(GH+'/velora-mcp-demo','velora-mcp-demo')} es un servidor público con 50 de sus herramientas sobre datos de ejemplo.",
         f"Para leer el código: {a(GH+'/velora-track3','velora-track3')} es la capa de agentes como la presenté en el Google for Startups AI Agents Challenge, Track 3, en junio de 2026."]),
      effort("velora"), case("velora", t("How Velora is built", "Cómo está hecho Velora")) + a("https://somosvelora.com", "somosvelora.com").replace("<a", '<a class="more"'), pic_velora())
    b += company.home(ME, up)
    b += game.section(ME, up)
    b += "</div>"
    b += sizes()
    pr = lambda r, k, txt: a(f"https://github.com/{r}/pull/{k}", txt)
    others = [("punkpeye/fastmcp",295,"FastMCP"),("elie222/inbox-zero",2841,"Inbox Zero"),("dgtlmoon/changedetection.io",4220,"changedetection.io"),("lukevella/rallly",2436,"Rallly"),("formkit/tempo",84,"Tempo"),("next-safe-action/next-safe-action",460,"next-safe-action"),("0xMassi/webclaw",59,"webclaw"),("orhun/halp",403,"halp"),("tconbeer/textual-fastdatatable",153,"textual-fastdatatable"),("velobase/velobase-harness",31,"velobase-harness"),("3-Common/sdk",98,"3-Common SDK"),("relaticle/relaticle",352,"Relaticle"),("relaticle/custom-fields",167,"custom-fields")]
    b += f'''<section class="sec" id="open-source"><div class="wrap"><h2>{t("Open source","Código abierto")}</h2>
<p class="intro">{t("16 pull requests merged into other people's projects in 2026, three of them in Mastra, the TypeScript agent framework.","16 pull requests integrados en proyectos de otros en 2026, tres de ellos en Mastra, el framework de agentes para TypeScript.")}</p>''' + rows([
      ("<h3>Mastra</h3>", t(f"Three fixes for crashes. Two limit how much error output the command line keeps in memory ({pr('mastra-ai/mastra',19604,'#19604')}, {pr('mastra-ai/mastra',19675,'#19675')}), and one stops the libSQL storage layer from failing on deeply nested data ({pr('mastra-ai/mastra',19610,'#19610')}).",
        f"Tres arreglos de caídas. Dos limitan cuánta salida de error guarda en memoria la línea de comandos ({pr('mastra-ai/mastra',19604,'#19604')}, {pr('mastra-ai/mastra',19675,'#19675')}), y uno evita que el almacenamiento libSQL falle con datos muy anidados ({pr('mastra-ai/mastra',19610,'#19610')}).")),
      (f"<h3>{t('13 more projects','Otros 13 proyectos')}</h3>", '<p class="prs" style="margin-top:0">' + "".join(pr(*o) for o in others) + "</p>")]) + "</div></section>"
    b += f'''<section class="sec soft" id="shipped"><div class="wrap"><h2>{t("Other projects","Otros proyectos")}</h2>''' + rows([
      (f"<h3>{a(GH+'/nanoclaw','nanoclaw')}</h3>", t("A Microsoft Teams bot that reads Outlook mail and calendar, and asks before it sends or books anything. TypeScript and Claude.", "Un bot de Microsoft Teams que lee el mail y el calendario de Outlook, y pregunta antes de mandar o agendar algo. TypeScript y Claude.")),
      (f"<h3>{a(GH+'/velora-mcp-demo','velora-mcp-demo')}</h3>", t("A public MCP server with an invented shop, to try Velora's tools from Claude, ChatGPT or Gemini. No sign-up and no API key.", "Un servidor MCP público con un comercio inventado, para probar las herramientas de Velora desde Claude, ChatGPT o Gemini. Sin registro ni clave.")),
      (f"<h3>{a(GH+'/latam-tools','latam-tools')}</h3>", t("Nine free MCP tools for Argentine tax IDs, bank accounts, VAT and invoices.", "Nueve herramientas MCP gratuitas para CUIT, CBU, IVA y facturas."))]) + "</div></section>"
    b += f'''<section class="sec" id="background"><div class="wrap"><h2>{t("Experience","Experiencia")}</h2>''' + rows([
      (t("<h3>Insursoft</h3><p>Forward Deployed Engineer<br>2025 to present, remote</p>", "<h3>Insursoft</h3><p>Forward Deployed Engineer<br>2025 a hoy, remoto</p>"),
       t("I build Mapp AI Autos side by side with a car insurance broker, and the document readers. I also run them in production on Google Cloud.", "Construyo Mapp AI Autos codo a codo con un productor de seguros de autos, y los lectores de documentos. También los mantengo en producción en Google Cloud.")),
      (t("<h3>Choreless</h3><p>Main Developer, full stack<br>2020 to 2025, remote</p>", "<h3>Choreless</h3><p>Desarrollador principal, full stack<br>2020 a 2025, remoto</p>"),
       t("I shipped and maintained REST APIs in TypeScript and Node.js in a live company codebase, and later added MCP servers and AI agent integrations to it.", "Hice y mantuve APIs REST en TypeScript y Node.js en el código en producción de la empresa, y después le sumé servidores MCP e integraciones con agentes de IA.")),
      (t("<h3>Open BSP</h3><p>Prompt Engineer<br>September 2023 to February 2025, alongside Choreless</p>", "<h3>Open BSP</h3><p>Prompt Engineer<br>Septiembre de 2023 a febrero de 2025, a la par de Choreless</p>"),
       t("AI agents over WhatsApp for a US company. The bot processed more than 2,000 prescriptions from live users, and I corrected its prompt from the failures it logged.", "Agentes de IA por WhatsApp para una empresa de Estados Unidos. El bot procesó más de 2.000 recetas de usuarios reales, y corregí su prompt a partir de las fallas registradas.")),
      (t("<h3>Education</h3>", "<h3>Formación</h3>"),
       t("Technical Degree in Programming, Universidad Tecnológica Nacional (UTN), 2020.<br>Sworn Certified Translator of English, Universidad del Aconcagua, 2007. Spanish is my first language.", "Tecnicatura en Programación, Universidad Tecnológica Nacional (UTN), 2020.<br>Traductor Público de Inglés, Universidad del Aconcagua, 2007. El español es mi lengua materna."))]) + "</div></section>"
    b += f'''<section class="sec soft" id="stack"><div class="wrap"><h2>{t("What I work with","Con qué trabajo")}</h2>''' + rows([
      (f"<h3>{t('Agents','Agentes')}</h3>", t("Claude, Gemini and OpenAI APIs, MCP, A2A, Google ADK, Vertex AI, evaluation against real models, Claude Code", "APIs de Claude, Gemini y OpenAI, MCP, A2A, Google ADK, Vertex AI, evaluación contra modelos reales, Claude Code")),
      (f"<h3>{t('Product','Producto')}</h3>", "TypeScript, Node.js, React 19, Next.js, Express, Tailwind CSS, PostgreSQL, Prisma, SQLite, Zod"),
      (f"<h3>{t('Running it','Operación')}</h3>", t("Google Cloud, Cloud Run, Docker, Linux, CI/CD, automated tests, Playwright, monitoring", "Google Cloud, Cloud Run, Docker, Linux, CI/CD, pruebas automáticas, Playwright, monitoreo"))]) + "</div></section>"
    page(path, t("Carlos Rossi: AI engineer and full-stack developer", "Carlos Rossi: ingeniero de IA y desarrollador full stack"),
         t(f"I build AI products end to end and keep them running in production. Velora, Mapp AI Autos and an engine that reads documents.",
           f"Construyo productos con IA de punta a punta y los mantengo en producción. Velora, Mapp AI Autos y un motor que lee documentos."), top, b, home=True)

# ---------------------------------------------------------------- case pages
def case(slug, key, color, title, one, facts, what, pic, arch, hard, tail, desc, nxt, actions="", film="", own_size=""):
    pre = "" if L == "en" else "es/"
    top = f'''<header class="case" style="--c:var(--{color})"><div class="wrap">@NAV@<div class="hero"><h1>{title}</h1><p class="role">{one}</p>{actions}
<dl class="facts">{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)}</dl></div></div></header>'''
    problems = f'''<section class="sec"><div class="wrap cols"><h2>{t("The hard problems","Los problemas difíciles")}</h2><div class="hard">{"".join(f"<div><h3>{k}</h3><p>{v}</p></div>" for k, v in hard)}</div></div></section>''' if hard else ""
    b = f'''<section class="proj" style="--c:var(--{color})"><div class="wrap"><div class="text"><h2>{t("What it does","Qué hace")}</h2>{"".join(f"<p>{x}</p>" for x in what)}</div>
{pic}</div></section>
{film}
{own_size or size(key)}
<section class="sec soft"><div class="wrap cols"><h2>{t("How it is built","Cómo está hecho") if hard else t("What it is built with","Con qué está hecho")}</h2><div class="pic" style="--c:var(--{color})"><ul class="arch">{"".join(f"<li><b>{k}</b><span>{v}</span></li>" for k, v in arch)}</ul></div></div></section>
{problems}
{tail}
<section class="sec{' soft' if hard else ''}"><div class="wrap"><p class="meta">{t("Next project","Próximo proyecto")}</p><h2><a href="../{nxt[0]}/">{nxt[1]}</a></h2></div></section>'''
    page(pre + slug + "/", f"{title}, {t('by','por')} Carlos Rossi", desc, top, b)

def velora():
    p = P["velora"]
    up = "../" if L == "en" else "../../"
    shots = f'''<section class="sec soft"><div class="wrap"><h2>{t("Velora from Claude and ChatGPT","Velora desde Claude y ChatGPT")}</h2>
<p class="intro">{t("Two real conversations with the same shop, over the open MCP standard. The product speaks Spanish.","Dos conversaciones reales con el mismo comercio, por el estándar abierto MCP.")}</p>
<div class="shots"><figure><img src="{up}assets/velora-claude.webp" width="720" height="947" loading="lazy" alt="{t("Claude is asked to load 15 units of mate at 150 pesos. It answers that the product does not exist yet and asks which supplier it comes from before creating it.","Le piden a Claude cargar 15 unidades de mate a 150 pesos. Contesta que el producto todavía no existe y pregunta de qué proveedor viene antes de crearlo.")}"><figcaption>{t("Claude is asked to load stock of a product that isn't in the catalog. It says so and asks for the supplier instead of inventing one.","Le piden a Claude cargar stock de un producto que no está en el catálogo. Lo dice y pregunta el proveedor en vez de inventarlo.")}</figcaption></figure>
<figure><img src="{up}assets/velora-chatgpt.webp" width="720" height="492" loading="lazy" alt="{t("Table that ChatGPT shows with five products, their prices and their stock.","Tabla que muestra ChatGPT con cinco productos, sus precios y su stock.")}"><figcaption>{t("ChatGPT reads the catalog, with prices and stock.","ChatGPT lee el catálogo, con precios y stock.")}</figcaption></figure></div></div></section>
<section class="sec"><div class="wrap"><h2>{t("The public parts","Las partes públicas")}</h2>''' + rows([
      (f"<h3>{a(GH+'/velora-mcp-demo','velora-mcp-demo')}</h3>", t("A public server with 50 of Velora's tools over sample data, open without an account. Connect any MCP client to <b>tools.somosvelora.com/api/mcp</b>.", "Un servidor público con 50 herramientas de Velora sobre datos de ejemplo, abierto sin cuenta. Conectá cualquier cliente MCP a <b>tools.somosvelora.com/api/mcp</b>.")),
      (f"<h3>{a(GH+'/velora-track3','velora-track3')}</h3>", t("The code of the agent layer as I entered it in the Google for Startups AI Agents Challenge, Track 3, in June 2026. The product has moved on since then.", "El código de la capa de agentes como la presenté en el Google for Startups AI Agents Challenge, Track 3, en junio de 2026. El producto siguió avanzando desde entonces.")),
      (f"<h3>{a(GH+'/velora-mcp','velora-mcp')}</h3>", t("Documentation for the production MCP server and its tools.", "Documentación del servidor MCP de producción y de sus herramientas."))]) + "</div></section>"
    case("velora", "velora", "velora", "Velora", t("Commerce run by agents, from the first message to the shipment.", "Un comercio manejado por agentes, del primer mensaje al envío."),
      [(t("My role","Mi rol"), t("Founder and sole developer","Fundador y único desarrollador")), (t("Status","Estado"), t("Live in production since 2026","En producción desde 2026")),
       (t("Code","Código"), t("Private, with public parts","Privado, con partes públicas")), (t("Since","Desde"), month(p['first']))],
      t(["I built Velora to show, end to end, what a shop run by agents can do. The owner writes in a chat, the way you'd text an employee. The agents look up the catalog, register the sale, charge, invoice and prepare the delivery.",
         "A customer can also write to the shop on WhatsApp, and an agent takes the order. The owner sees sales, stock and cash in the same place.",
         "MercadoPago links are real and can be paid. The connection with the shipping company (Andreani) runs in its test mode."],
        ["Construí Velora para mostrar, de punta a punta, qué puede hacer un comercio manejado por agentes. El dueño escribe en un chat, como le escribiría a un empleado. Los agentes buscan en el catálogo, registran la venta, cobran, facturan y preparan la entrega.",
         "Un cliente también le puede escribir al comercio por WhatsApp, y un agente toma el pedido. El dueño ve ventas, stock y caja en el mismo lugar.",
         "Los links de MercadoPago son reales y se pueden pagar. La conexión con la empresa de envíos (Andreani) corre en modo de prueba."]),
      pic_velora(),
      [(t("Agents","Agentes"), t("A supervisor and eight specialists: payments, invoicing, shipping, sales, cash, stock, messages and customers. They talk over the A2A protocol. Google ADK.", "Un supervisor y ocho especialistas: pagos, facturación, envíos, ventas, caja, stock, mensajes y clientes. Se hablan por el protocolo A2A. Google ADK.")),
       (t("Models","Modelos"), t("The supervisor answers with Claude Haiku and moves to Gemini if Claude fails. The other agents run on Gemini, on Vertex AI.", "El supervisor contesta con Claude Haiku y pasa a Gemini si Claude falla. Los demás agentes corren en Gemini, en Vertex AI.")),
       (t("Tools","Herramientas"), t("An MCP server with 61 live tools and authentication, open to Claude, ChatGPT and Gemini.", "Un servidor MCP con 61 herramientas activas y autenticación, abierto a Claude, ChatGPT y Gemini.")),
       (t("App and data","Aplicación y datos"), "Next.js 16, React 19, TypeScript, PostgreSQL, Prisma."),
       (t("Outside systems","Sistemas externos"), t("MercadoPago, ARCA electronic invoicing, WhatsApp Cloud API, Andreani.", "MercadoPago, factura electrónica de ARCA, WhatsApp Cloud API, Andreani.")),
       (t("Running it","Operación"), t("Cloud Run, Cloud Build, monitoring, 11 incident guides.", "Cloud Run, Cloud Build, monitoreo, 11 guías de incidentes."))],
      t([("Agents that prove who they are","The agents call each other over plain web requests, so each one has to know who is asking. Every agent signs its messages with its own Ed25519 key and publishes the public half. The keys that let an outside client in are derived per shop, so a key for one shop is no use in another."),
         ("A payment is confirmed only once","MercadoPago can report the same payment more than once, and a second job checks for payments that were never reported. Both use the same key for each payment, so whichever arrives first confirms it and the other does nothing."),
         ("Finding what people mean","Someone asks for “a bag for my back” and the catalog says “backpack”. Each shop has its own semantic index in Vertex AI Search, and the search falls back to plain words if that service fails."),
         ("Not every message needs a model","A stock question or a price change follows fixed rules first. Only what the rules can't settle reaches a model, which keeps the common cases fast and predictable."),
         ("A public copy that never pretends","Anyone can connect to the public demo server. Reading tools answer with sample data. Tools that would charge, invoice or send a message refuse and explain why, instead of returning a made-up success.")],
        [("Agentes que prueban quiénes son","Los agentes se llaman entre sí por pedidos web comunes, así que cada uno tiene que saber quién le pregunta. Cada agente firma sus mensajes con su propia clave Ed25519 y publica la mitad pública. Las claves que dejan entrar a un cliente externo se derivan por comercio, así que la de un comercio no sirve en otro."),
         ("Un pago se confirma una sola vez","MercadoPago puede avisar el mismo pago más de una vez, y otro proceso busca los pagos que nunca se avisaron. Los dos usan la misma clave por pago: el que llega primero lo confirma y el otro no hace nada."),
         ("Encontrar lo que la gente quiere decir","Alguien pide “un bolso para la espalda” y en el catálogo dice “mochila”. Cada comercio tiene su propio índice semántico en Vertex AI Search, y si ese servicio falla la búsqueda sigue por palabras."),
         ("No todo mensaje necesita un modelo","Una consulta de stock o un cambio de precio pasa primero por reglas fijas. Al modelo llega solo lo que las reglas no resuelven, y así los casos comunes son rápidos y previsibles."),
         ("Una copia pública que nunca finge","Cualquiera puede conectarse al servidor de demostración. Las herramientas de lectura contestan con datos de ejemplo. Las que cobrarían, facturarían o mandarían un mensaje se niegan y explican por qué, en vez de inventar un éxito.")]),
      shots, t("How I built Velora on my own: a supervisor, eight specialist agents, an MCP server with 61 live tools and integrations with payments, invoicing and WhatsApp.", "Cómo construí Velora yo solo: un supervisor, ocho agentes especialistas, un servidor MCP con 61 herramientas activas e integraciones con pagos, facturación y WhatsApp."),
      ("mapp-ai-autos", "Mapp AI Autos"),
      f'<div class="actions"><a class="btn solid" href="https://somosvelora.com">{t("Open Velora","Abrir Velora")}</a><a class="btn" href="{GH}/velora-mcp-demo">{t("Try its tools","Probar sus herramientas")}</a></div>',
      film=video("velora", up, t("Velora in one minute and 39 seconds, without sound","Velora en un minuto y 39 segundos, sin sonido"),
        t("1:39, no sound, captions on screen. Recorded on a local copy with an invented shop. The payment, the invoice and the shipment are simulated, and the chat sale runs on Velora's built-in rules, without the AI model.",
          "1:39, sin sonido, con textos en pantalla. Grabado en una copia local con un comercio inventado. El pago, la factura y el envío son simulados, y la venta por chat usa las reglas propias de Velora, sin el modelo de IA.")))

for L in ("en", "es"):
    home(); velora(); company.mapp(ME); company.readers(ME); game.page(ME)

pages = ["", "velora/", "mapp-ai-autos/", "document-readers/", "planet-escaper/"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{SITE}{x}{p}</loc></url>\n" for x in ("", "es/") for p in pages) + "</urlset>\n")
