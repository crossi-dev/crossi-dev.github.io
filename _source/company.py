"""The two projects built at Insursoft: what each does, the role, the stack in general terms and the counted work. Their code is private."""

def pic_mapp(m):
    t = m.t
    return f'''<figure class="pic"><p class="bubble">{t("Renew the policy on Laura's Corolla.","Renovale la póliza del Corolla a Laura.")}</p>
<div class="card ask"><b>{t("Policy renewal","Renovación de póliza")}</b>
<dl><dt>{t("Vehicle","Vehículo")}</dt><dd>Toyota Corolla 2020</dd><dt>{t("Coverage","Cobertura")}</dt><dd>{t("Comprehensive","Todo riesgo")}</dd><dt>{t("Starts","Desde")}</dt><dd>{t("January 15, 2027","15 de enero de 2027")}</dd></dl></div>
<figcaption>{t("A request in plain words becomes a policy task.","Un pedido en palabras comunes se vuelve una gestión.")} {m.SAMPLE()}</figcaption></figure>'''

def pic_readers(m):
    t = m.t
    bars = [62, 88, 48, 80, 70, 92, 56, 84, 66, 78, 40, 90, 72, 84, 54]
    out = [(t("Policy number","Número de póliza"), "0004-118203"), (t("Valid from","Vigencia desde"), "2026-08-01"), (t("Valid until","Vigencia hasta"), "2027-08-01"), (t("Tax ID of the insured","CUIL del asegurado"), "20-11111111-2")]
    return f'''<figure class="pic"><div class="read"><div class="sheet" aria-hidden="true">{"".join(f'<i{" class=hit" if i in (2, 4, 6) else ""} style="width:{w}%"></i>' for i, w in enumerate(bars))}</div>
<ul class="out">{"".join(f'<li><span>{k}</span><b>{v}</b></li>' for k, v in out)}</ul></div>
<figcaption>{t("A PDF goes in, data comes out.","Entra un PDF, salen datos.")} {m.SAMPLE()}</figcaption></figure>'''

def home(m, up):
    t, effort, proj = m.t, m.effort, m.proj
    more = lambda slug, txt: f'<a class="more" href="{slug}/">{txt}</a>'
    b = proj("mapp", "mapp", "Mapp AI Autos", t("At Insursoft. Live in production. Private code.", "En Insursoft. En producción. Código privado."),
      t("Mapp is a team of Claude agents built for the daily work of a car insurance brokerage. The broker asks for a task in a chat, in plain words.",
        "Mapp es un equipo de agentes de Claude hecho para el trabajo diario de un productor de seguros de autos. El productor pide una gestión por chat, en palabras comunes."),
      t(["Quotes, policies, renewals, collections and claims.", "By web chat and by WhatsApp.", "Every write an agent makes waits for a person to confirm it.", "I build it side by side with a broker."],
        ["Cotizaciones, pólizas, renovaciones, cobranzas y siniestros.", "Por chat web y por WhatsApp.", "Todo lo que un agente quiere guardar espera que una persona lo confirme.", "Lo construyo codo a codo con un productor."]),
      effort("mapp"), more("mapp-ai-autos", t("More about Mapp", "Más sobre Mapp")), pic_mapp(m))
    b += proj("readers", "readers", t("Document readers", "Lectores de documentos"), t("Main developer, at Insursoft. Live in production. Private code.", "Desarrollador principal, en Insursoft. En producción. Código privado."),
      t("One engine that reads insurance and criminal-record certificates. A PDF goes in, and data comes out for another system to use.",
        "Un motor que lee certificados de seguro y de antecedentes penales. Entra un PDF y salen datos para que los use otro sistema."),
      t(["Insurance certificates and policies.", "Criminal-record certificates."],
        ["Certificados y pólizas de seguro.", "Certificados de antecedentes penales."]),
      effort("lectores"), more("document-readers", t("More about the readers", "Más sobre los lectores")), pic_readers(m))
    return b

def mapp(m):
    t, n, day, p = m.t, m.n, m.day, m.P["mapp"]
    up = "../" if m.L == "en" else "../../"
    m.case("mapp-ai-autos", "mapp", "mapp", "Mapp AI Autos", t("A team of agents built for the daily work of a car insurance brokerage.", "Un equipo de agentes hecho para el trabajo diario de un productor de seguros de autos."),
      [(t("My role","Mi rol"), t("Forward Deployed Engineer at Insursoft","Forward Deployed Engineer en Insursoft")), (t("Status","Estado"), t("Live in production","En producción")),
       (t("Code","Código"), t("Private","Privado")), (t("Since","Desde"), m.month(p['first']))],
      t(["The broker writes in a web chat or on WhatsApp, and an agent takes the task: a quote, a policy, a renewal, a payment or a claim. Every write an agent makes waits for a person to confirm it.",
         "I work side by side with a broker. They bring the need and decide how the business works, and I design, build and run the product."],
        ["El productor escribe en un chat web o por WhatsApp, y un agente toma la gestión: una cotización, una póliza, una renovación, un pago o un siniestro. Todo lo que un agente quiere guardar espera que una persona lo confirme.",
         "Trabajo codo a codo con un productor. Trae la necesidad y decide cómo funciona el negocio, y yo diseño, construyo y mantengo el producto."]),
      pic_mapp(m),
      [(t("AI","IA"), t("Claude API", "API de Claude")), (t("App","Aplicación"), "TypeScript, Node.js, React"), (t("Running it","Operación"), "Google Cloud")],
      [], "", t("A team of Claude agents for a car insurance brokerage, built at Insursoft: what it does, my role and the counted work.", "Un equipo de agentes de Claude para un productor de seguros de autos, hecho en Insursoft: qué hace, mi rol y el trabajo contado."),
      ("document-readers", t("Document readers", "Lectores de documentos")),
      film=m.video("mapp-ai-autos", up, t("Mapp AI Autos in one minute and five seconds, without sound", "Mapp AI Autos en un minuto y cinco segundos, sin sonido"),
        t("1:05, no sound, captions on screen. Recorded on a local copy with the AI model switched off: the renewal runs on forms and rules. The broker, the clients, the plates, the policies and the insurer are invented.",
          "1:05, sin sonido, con textos en pantalla. Grabado en una copia local con el modelo de IA apagado: la renovación usa formularios y reglas. El productor, los clientes, las patentes, las pólizas y la aseguradora son inventados.")))

def readers(m):
    t, n, day, p = m.t, m.n, m.day, m.P["lectores"]
    m.case("document-readers", "lectores", "readers", t("Document readers", "Lectores de documentos"), t("One engine that turns insurance and criminal-record certificates into data.", "Un motor que convierte certificados de seguro y de antecedentes en datos."),
      [(t("My role","Mi rol"), t("Main developer, at Insursoft","Desarrollador principal, en Insursoft")), (t("Status","Estado"), t("Live in production","En producción")),
       (t("Code","Código"), t("Private","Privado")), (t("Since","Desde"), m.month(p['first']))],
      t(["By hand, someone opens each certificate and types what it says into another system. The engine does it from the PDF.",
         "It has two uses: insurance certificates and policies, and criminal-record certificates."],
        ["A mano, alguien abre cada certificado y pasa lo que dice a otro sistema. El motor lo hace desde el PDF.",
         "Tiene dos usos: los certificados y pólizas de seguro, y los certificados de antecedentes penales."]),
      pic_readers(m),
      [(t("AI","IA"), t("Claude API", "API de Claude")), (t("Service and data","Servicio y datos"), "TypeScript, Node.js, PostgreSQL"), (t("Running it","Operación"), "Google Cloud")],
      [], "", t("A document engine I develop at Insursoft: what it does, my role and the counted work.", "Un motor de lectura de documentos que desarrollo en Insursoft: qué hace, mi rol y el trabajo contado."),
      ("planet-escaper", "Planet Escaper"))
