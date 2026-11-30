#!/usr/bin/env python3
"""Gera es/comprar-casa-foz-do-iguacu.html (página em espanhol para compradores do Paraguai).
Uso: python3 ferramentas/pagina_paraguayos.py"""
import html, json, os, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://barackprime.com"
URL = B + "/es/comprar-casa-foz-do-iguacu"
E = lambda t: html.escape(t, quote=True)
WA = "https://wa.me/5545920008896?text=" + urllib.parse.quote("¡Hola! Vengo de la página para compradores de Paraguay de Barack Prime y quiero información para comprar casa en Foz do Iguaçu.")

TITLE = "Casa en Foz do Iguaçu para paraguayos | Barack Prime"
DESC = "Casas y apartamentos en Foz do Iguaçu para compradores de Paraguay: cómo comprar con CPF, financiación y visitas con atención en español. Escríbenos."

IMOVEIS = [  # mesmos dados das fichas e do llms.txt
    ("/imoveis/so-004", "so-004", "Sobrado Terras Alpha I", "Casa en condominio cerrado · Terras Alpha I", "4 dormitorios · 4 suites · 260 m²", "R$ 2.400.000"),
    ("/imoveis/so-002", "so-002", "Residencia Terras Alpha I", "Casa en condominio cerrado · Terras Alpha I", "3 dormitorios · 2 suites · 260 m²", "R$ 2.150.000"),
    ("/imoveis/ca-001", "ca-001", "Casa Jardim Panorama", "Casa de una planta · Jardim Panorama", "3 dormitorios · 1 suite · 260 m²", "R$ 1.950.000"),
    ("/imoveis/ca-002", "ca-002", "Casa Vila A", "Casa de una planta · Jardim Lancaster (Vila A)", "4 dormitorios · 1 suite · 350 m²", "R$ 1.370.000"),
    ("/imoveis/ap-001", "ap-001", "Edificio Residencial Liberty", "Apartamento · Centro", "2 dormitorios · 1 suite · 99,84 m²", "R$ 1.250.000"),
    ("/lumina", "lumina", "Lumina Residencial", "Lanzamiento · LBX Construtora", "1 suite + 1 dormitorio · 46 y 57 m²", "desde R$ 418 mil"),
]

FAQ = [
    ("¿Un paraguayo puede comprar casa en Brasil?",
     "Sí. Un extranjero, viva o no en Brasil, puede comprar casa, apartamento o terreno urbano. Necesita el CPF, el número de contribuyente de Brasil, y la compra sigue el mismo camino que la de un brasileño."),
    ("¿Foz do Iguaçu tiene alguna restricción por estar en la frontera?",
     "Foz está dentro de la faja de frontera de 150 km. Las reglas especiales de esa faja se aplican sobre todo a inmuebles rurales. Para casas y apartamentos urbanos, la regla general no exige autorización especial, pero antes de firmar se confirma el caso con la escribanía y recomendamos la revisión de un abogado."),
    ("¿Cómo saco el CPF?",
     "La inscripción es gratuita. Si vives en Paraguay, se pide en el consulado o la embajada de Brasil; si ya estás en Brasil, en la Receita Federal. Te orientamos sobre los documentos."),
    ("¿Puedo financiar la compra?",
     "Los bancos brasileños financian a extranjeros con más exigencias: en general piden residencia en Brasil y comprobante de ingresos. Sin residencia, lo más común es la compra al contado. Puedes simular cuotas en nuestro sitio y un especialista acompaña la propuesta con el banco."),
    ("¿Cuándo el inmueble pasa a ser mío?",
     "Después de firmar la escritura en la escribanía y registrarla en el Registro de Inmuebles. El registro es lo que pone el inmueble a tu nombre."),
    ("¿Atienden en español?",
     "Sí. Barack Prime atiende en español, portugués e inglés, por WhatsApp y en visitas privadas de lunes a sábado, de 9 a 18 h."),
]

PASOS = [
    ("Elige el inmueble", "Te mandamos las fichas completas por WhatsApp y agendamos una visita privada en el horario que te quede mejor."),
    ("Saca tu CPF", "Es gratuito y se pide en el consulado de Brasil o en la Receita Federal. Sin CPF no se puede firmar la compra."),
    ("Propuesta y negociación", "Armamos la propuesta con el valor, la forma de pago y los plazos, y negociamos con el vendedor."),
    ("Documentos y escritura", "Se revisan las certidões del inmueble y del vendedor y se firma la escritura en la escribanía (cartório)."),
    ("Registro", "La escritura se registra en el Registro de Inmuebles de Foz do Iguaçu. Desde ahí el inmueble es tuyo."),
]


def page():
    cards = "".join(
        f'<a class="im" href="{h}"><img src="/media/og/{img}.jpg" alt="{E(n)}" width="1200" height="630" loading="lazy" decoding="async">'
        f'<div><small>{E(t)}</small><h3>{E(n)}</h3><p>{E(d)}</p><b>{E(p)}</b></div></a>'
        for h, img, n, t, d, p in IMOVEIS)
    pasos = "".join(f"<li><h3>{E(h)}</h3><p>{E(d)}</p></li>" for h, d in PASOS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Comprar casa en Foz do Iguaçu siendo paraguayo", "description": DESC, "inLanguage": "es", "url": URL,
         "mainEntityOfPage": URL, "image": B + "/media/og.jpg", "dateModified": "2026-11-28",
         "author": {"@type": "Organization", "name": "Barack Prime", "url": B + "/"}, "publisher": {"@id": B + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": B + "/"},
                                                        {"@type": "ListItem", "position": 2, "name": "Comprar casa en Foz siendo paraguayo", "item": URL}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    ld = json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#0b0b0c">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Barack Prime"><meta property="og:locale" content="es_PY">
<meta property="og:url" content="{URL}"><meta property="og:title" content="{E(TITLE)}"><meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="{B}/media/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/bp-icon-v2-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="preload" href="/fonts/tenor-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:"Tenor Sans";src:url(/fonts/tenor-sans-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:"Hanken Grotesk";src:url(/fonts/hanken-grotesk-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:"Hanken Grotesk";src:url(/fonts/hanken-grotesk-latin-600-normal.woff2) format("woff2");font-weight:600;font-display:swap}}
@font-face{{font-family:"JetBrains Mono";src:url(/fonts/jetbrains-mono-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}}
:root{{--ink:#0b0b0c;--gold:#c9a45c;--goldsoft:#e2c992;--pt:#ece8e1;--mut:#b5afa5;--line:rgba(255,255,255,.09)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--ink);color:var(--pt);font:17px/1.65 "Hanken Grotesk",system-ui,sans-serif;overflow-x:hidden}}
a{{color:var(--goldsoft)}}a:hover{{color:var(--gold)}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 20px}}
header{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 0;border-bottom:1px solid var(--line)}}
header img{{height:44px;width:auto;display:block}}
.k{{font:500 12px "JetBrains Mono",monospace;letter-spacing:.24em;text-transform:uppercase;color:var(--gold)}}
h1,h2,h3{{font-family:"Tenor Sans",serif;font-weight:400;line-height:1.15;color:#f6f2ea;text-wrap:balance}}
h1{{font-size:clamp(2.1rem,5vw,3.8rem);margin:.35em 0 .3em;max-width:18ch}}h2{{font-size:clamp(1.6rem,3vw,2.2rem);margin:0 0 .5em}}h3{{font-size:1.15rem;margin:0 0 .3em}}
.lead{{font-size:clamp(1.05rem,1.6vw,1.25rem);color:#d9d3c8;max-width:62ch}}
.btn{{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:10px 22px;border-radius:999px;font-weight:600;text-decoration:none}}
.btn-w{{background:#22a55a;color:#fff}}.btn-w:hover{{color:#fff;filter:brightness(1.1)}}.btn-o{{border:1px solid rgba(255,255,255,.25);color:var(--pt)}}
.row{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin:26px 0}}
.hero{{position:relative;padding:40px 0 56px}}
.hero::after{{content:"";position:absolute;inset:0 -20px auto;height:100%;background:radial-gradient(50% 60% at 80% 20%,rgba(201,164,92,.16),transparent 70%);pointer-events:none;z-index:-1}}
section{{padding:56px 0;border-top:1px solid var(--line)}}
.ok{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:22px}}
.ok div{{border:1px solid var(--line);border-radius:18px;padding:22px;background:linear-gradient(180deg,#141312,#0f0e0d)}}
.ok b{{display:block;font:500 13px "JetBrains Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin-bottom:8px}}
.ok p{{margin:0;color:#d4cec4;font-size:16px}}
ol.p{{list-style:none;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;counter-reset:p}}
ol.p li{{counter-increment:p;border-top:1px solid var(--gold);padding-top:16px}}
ol.p li::before{{content:"0" counter(p);display:block;font:500 13px "JetBrains Mono",monospace;color:var(--gold);margin-bottom:8px}}
ol.p p{{color:var(--mut);font-size:15px;margin:0}}
.ims{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:22px}}
.im{{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:var(--pt);background:#121110;transition:transform .25s,border-color .25s}}
.im:hover{{transform:translateY(-3px);border-color:rgba(201,164,92,.5);color:var(--pt)}}
.im img{{display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover;background:#161616}}
.im div{{padding:18px 20px 20px}}.im small{{display:block;color:var(--mut);font-size:13px}}.im h3{{margin:6px 0 4px}}.im p{{margin:0;color:var(--mut);font-size:15px}}
.im b{{display:block;margin-top:10px;font:500 18px "JetBrains Mono",monospace;color:var(--goldsoft)}}
.faq{{max-width:820px}}.faq details{{border-bottom:1px solid var(--line)}}
.faq summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;padding:20px 0;font:400 1.15rem/1.35 "Tenor Sans",serif;color:#f6f2ea}}
.faq summary::-webkit-details-marker{{display:none}}.faq summary::after{{content:"+";color:var(--gold);font-size:1.5rem;line-height:1}}
.faq details[open] summary::after{{content:"–"}}.faq p{{margin:0 0 20px;color:#d4cec4;max-width:70ch}}
.note{{font-size:14px;color:var(--mut);max-width:80ch;margin-top:26px}}
footer{{padding:28px 0 90px;border-top:1px solid var(--line);font-size:14px;color:var(--mut)}}
nav.bc{{font-size:13px;color:var(--mut);margin-top:18px}}nav.bc a{{color:var(--mut)}}
:focus-visible{{outline:2px solid var(--gold);outline-offset:3px}}
.skip-link{{position:absolute;left:12px;top:-80px;z-index:1000;padding:12px 18px;border-radius:999px;background:var(--gold);color:var(--ink);font-weight:600;text-decoration:none}}.skip-link:focus{{top:12px}}
.fab{{position:fixed;right:16px;bottom:16px;z-index:20;display:none;box-shadow:0 10px 26px rgba(34,165,90,.4)}}
@media (max-width:980px){{.ok,.ims{{grid-template-columns:repeat(2,minmax(0,1fr))}}ol.p{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media (max-width:640px){{.ok,.ims,ol.p{{grid-template-columns:1fr}}header .btn-w{{display:none}}.fab{{display:inline-flex}}.row .btn{{width:100%;justify-content:center}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip-link" href="#contenido">Saltar al contenido</a>
<div class="wrap">
<header><a href="/" aria-label="Barack Prime – página de inicio"><img src="/brand/logo-full.png" alt="Barack Prime Assessoria Imobiliária" width="115" height="44"></a>
<a class="btn btn-w" href="{E(WA)}" target="_blank" rel="noopener">Hablar por WhatsApp</a></header>
<main id="contenido" tabindex="-1">
<nav class="bc" aria-label="Navegación"><a href="/">Inicio</a> › Comprar casa en Foz siendo paraguayo</nav>
<div class="hero">
<p class="k" style="margin-top:22px">Compradores de Paraguay</p>
<h1>Comprar casa en Foz do Iguaçu siendo paraguayo</h1>
<p class="lead">Sí, puedes. Para comprar casa, apartamento o terreno urbano en Brasil necesitas el CPF y la compra sigue el mismo camino que la de un brasileño. Barack Prime te atiende en español, desde la elección del inmueble hasta la escritura.</p>
<div class="row"><a class="btn btn-w" href="{E(WA)}" target="_blank" rel="noopener">Hablar con un especialista</a><a class="btn btn-o" href="#inmuebles">Ver inmuebles disponibles</a></div>
</div>
<section aria-labelledby="t-puedo"><h2 id="t-puedo">¿Qué puedes comprar?</h2>
<div class="ok">
<div><b>Urbano</b><p>Casas, apartamentos y terrenos dentro de la ciudad: un extranjero puede comprarlos, viva o no en Brasil, con el CPF.</p></div>
<div><b>Faja de frontera</b><p>Foz está dentro de la faja de 150 km. Sus reglas especiales recaen sobre todo en inmuebles rurales; en lo urbano se confirma cada caso con la escribanía.</p></div>
<div><b>Rural</b><p>Chacras y campos tienen reglas propias para extranjeros y pueden necesitar autorización previa. Barack Prime trabaja con inmuebles urbanos.</p></div>
</div></section>
<section aria-labelledby="t-pasos"><h2 id="t-pasos">Paso a paso de la compra</h2><ol class="p">{pasos}</ol>
<p class="note">Además del precio, la compra tiene costos de impuesto de transmisión (ITBI), escritura y registro. Te pasamos el cálculo de cada inmueble antes de la propuesta.</p></section>
<section aria-labelledby="t-fin"><h2 id="t-fin">Financiación y pago</h2>
<p class="lead" style="font-size:1.05rem">Los bancos brasileños financian a extranjeros con más exigencias: en general piden residencia en Brasil y comprobante de ingresos. Sin residencia, lo más común es la compra al contado. En el <a href="/#financiamento">simulador del sitio</a> puedes calcular cuotas en los sistemas SAC y Price, y un especialista acompaña la propuesta con el banco.</p></section>
<section id="inmuebles" aria-labelledby="t-im"><h2 id="t-im">Inmuebles disponibles en Foz do Iguaçu</h2><p class="mut" style="color:var(--mut);margin:0">Valores en reales, sujetos a cambio. Foz do Iguaçu queda a pocos minutos de Ciudad del Este.</p><div class="ims">{cards}</div>
<p style="margin-top:22px"><a href="/bairros-foz-do-iguacu" hreflang="pt-BR">Mejores barrios para vivir en Foz (en portugués) →</a> · <a href="/guia-foz-do-iguacu" hreflang="pt-BR">Guía de vida en Foz do Iguaçu (en portugués) →</a></p></section>
<section aria-labelledby="t-faq"><h2 id="t-faq">Preguntas frecuentes</h2><div class="faq">{faq}</div>
<p class="note">Información general, no es asesoramiento jurídico. Cada compra se confirma con la escribanía y recomendamos la revisión de un abogado. Inscripción en el CPF: <a href="https://www.gov.br/pt-br/servicos/inscrever-no-cpf-no-exterior" target="_blank" rel="noopener">gov.br</a>.</p></section>
<section aria-labelledby="t-end" style="text-align:center"><h2 id="t-end">¿Agendamos tu visita?</h2><p class="lead" style="margin:0 auto">Visitas privadas de lunes a sábado, de 9 a 18 h. Escríbenos y te respondemos en español.</p><div class="row" style="justify-content:center"><a class="btn btn-w" href="{E(WA)}" target="_blank" rel="noopener">Hablar por WhatsApp</a></div></section>
</main>
<footer>Barack Prime Assessoria Imobiliária · CNPJ 63.338.295/0001-20 · Foz do Iguaçu (PR, Brasil) · WhatsApp <a href="{E(WA)}" target="_blank" rel="noopener">+55 45 92000-8896</a> · <a href="mailto:contato@barackprime.com.br">contato@barackprime.com.br</a> · <a href="/privacidade">Política de privacidad (en portugués)</a></footer>
</div>
<a class="btn btn-w fab" href="{E(WA)}" target="_blank" rel="noopener" aria-label="Hablar por WhatsApp">WhatsApp</a>
</body>
</html>
"""


if __name__ == "__main__":
    assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))
    os.makedirs(os.path.join(ROOT, "es"), exist_ok=True)
    open(os.path.join(ROOT, "es", "comprar-casa-foz-do-iguacu.html"), "w", encoding="utf-8").write(page())
    print("ok", len(TITLE), len(DESC))
