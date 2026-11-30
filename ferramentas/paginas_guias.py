#!/usr/bin/env python3
"""Gera as páginas-guia em português (SEO e buscas por IA):
  /financiamento-imovel-foz-do-iguacu  e  /bairros-foz-do-iguacu
Usa o mesmo visual da página em espanhol (ferramentas/pagina_paraguayos.py).
Uso: python3 ferramentas/paginas_guias.py"""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagina_paraguayos as base

ROOT = base.ROOT
B = base.B
E = base.E
HOJE = "2026-11-30"
CSS = re.search(r"<style>(.*?)</style>", base.page(), re.S).group(1)
EXTRA_CSS = """
.sim{border:1px solid var(--line);border-radius:18px;padding:24px;background:linear-gradient(180deg,#141312,#0f0e0d);max-width:820px;margin-top:22px}
.sim .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.sim label{display:block;font-size:14px;color:var(--mut)}
.sim input{display:block;width:100%;margin-top:6px;min-height:48px;padding:10px 14px;border-radius:12px;border:1px solid rgba(255,255,255,.18);background:#0b0b0c;color:var(--pt);font:500 17px "JetBrains Mono",monospace}
.sim output{display:block}.res{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:22px 0 6px}
.res div{border-top:1px solid var(--gold);padding-top:10px}.res small{display:block;font-size:13px;color:var(--mut)}.res b{font:500 18px "JetBrains Mono",monospace;color:var(--goldsoft)}
.bairros{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:22px}
.bairros article{border:1px solid var(--line);border-radius:18px;padding:22px;background:linear-gradient(180deg,#141312,#0f0e0d)}
.bairros article p{margin:.4em 0 0;color:#d4cec4;font-size:16px}.bairros .tag{font:500 12px "JetBrains Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
@media (max-width:980px){.res{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.sim .g,.bairros,.res{grid-template-columns:1fr}}
"""

IMOVEIS = [
    ("/imoveis/so-004", "so-004", "Sobrado Terras Alpha I", "Casa em condomínio · Terras Alpha I", "4 quartos · 4 suítes · 260 m²", "R$ 2.400.000"),
    ("/imoveis/so-002", "so-002", "Residência Terras Alpha I", "Casa em condomínio · Terras Alpha I", "3 quartos · 2 suítes · 260 m²", "R$ 2.150.000"),
    ("/imoveis/ca-001", "ca-001", "Casa Térrea Jardim Panorama", "Casa térrea · Jardim Panorama", "3 quartos · 1 suíte · 260 m²", "R$ 1.950.000"),
    ("/imoveis/ca-002", "ca-002", "Casa Térrea Vila A", "Casa térrea · Jardim Lancaster (Vila A)", "4 quartos · 1 suíte · 350 m²", "R$ 1.370.000"),
    ("/imoveis/ap-001", "ap-001", "Edifício Residencial Liberty", "Apartamento · Centro", "2 quartos · 1 suíte · 99,84 m²", "R$ 1.250.000"),
    ("/lumina", "lumina", "Lumina Residencial", "Lançamento · LBX Construtora", "1 suíte + 1 quarto · 46 e 57 m²", "a partir de R$ 418 mil"),
]


def wa(msg):
    return "https://wa.me/5545920008896?text=" + urllib.parse.quote(msg)


def cards():
    return "".join(
        f'<a class="im" href="{h}"><img src="/media/og/{img}.jpg" alt="{E(n)}" width="1200" height="630" loading="lazy" decoding="async">'
        f'<div><small>{E(t)}</small><h3>{E(n)}</h3><p>{E(d)}</p><b>{E(p)}</b></div></a>'
        for h, img, n, t, d, p in IMOVEIS)


def faq_html(faq):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)


def shell(*, slug, title, desc, h1, crumb, kicker, lead, body, faq, whats, script=""):
    url = f"{B}/{slug}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": h1, "description": desc, "inLanguage": "pt-BR", "url": url, "mainEntityOfPage": url,
         "image": B + "/media/og.jpg", "datePublished": HOJE, "dateModified": HOJE,
         "author": {"@type": "Organization", "name": "Barack Prime", "url": B + "/"}, "publisher": {"@id": B + "/#org"},
         "about": {"@type": "City", "name": "Foz do Iguaçu", "containedInPlace": {"@type": "State", "name": "Paraná"}}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": B + "/"},
                                                        {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    ld = json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    W = E(whats)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#0b0b0c">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Barack Prime"><meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{url}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{B}/media/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/bp-icon-v2-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="preload" href="/fonts/tenor-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}{EXTRA_CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<div class="wrap">
<header><a href="/" aria-label="Barack Prime – página inicial"><img src="/brand/logo-full.png" alt="Barack Prime Assessoria Imobiliária" width="115" height="44"></a>
<a class="btn btn-w" href="{W}" target="_blank" rel="noopener">Falar no WhatsApp</a></header>
<main id="conteudo" tabindex="-1">
<nav class="bc" aria-label="Navegação"><a href="/">Início</a> › {E(crumb)}</nav>
<div class="hero">
<p class="k" style="margin-top:22px">{E(kicker)}</p>
<h1>{E(h1)}</h1>
<p class="lead">{lead}</p>
<div class="row"><a class="btn btn-w" href="{W}" target="_blank" rel="noopener">Falar com um especialista</a><a class="btn btn-o" href="#imoveis">Ver imóveis disponíveis</a></div>
<p class="note" style="margin-top:0">Atualizado em 30/11/2026 pela equipe Barack Prime.</p>
</div>
{body}
<section id="imoveis" aria-labelledby="t-im"><h2 id="t-im">Imóveis disponíveis em Foz do Iguaçu</h2><p style="color:var(--mut);margin:0">Valores sujeitos a alteração.</p><div class="ims">{cards()}</div></section>
<section aria-labelledby="t-faq"><h2 id="t-faq">Perguntas frequentes</h2><div class="faq">{faq_html(faq)}</div></section>
<section aria-labelledby="t-mais"><h2 id="t-mais">Outros guias</h2><p><a href="/financiamento-imovel-foz-do-iguacu">Financiamento de imóvel em Foz do Iguaçu</a> · <a href="/bairros-foz-do-iguacu">Melhores bairros para morar em Foz</a> · <a href="/guia-foz-do-iguacu">Guia para morar em Foz do Iguaçu</a> · <a href="/es/comprar-casa-foz-do-iguacu" hreflang="es" lang="es">Comprar casa en Foz siendo paraguayo</a></p></section>
<section aria-labelledby="t-end" style="text-align:center"><h2 id="t-end">Vamos agendar sua visita?</h2><p class="lead" style="margin:0 auto">Visitas privadas de segunda a sábado, das 9h às 18h. Atendimento em português, espanhol e inglês.</p><div class="row" style="justify-content:center"><a class="btn btn-w" href="{W}" target="_blank" rel="noopener">Falar no WhatsApp</a></div></section>
</main>
<footer>Barack Prime Assessoria Imobiliária · CNPJ 63.338.295/0001-20 · CRECI J10762 · Foz do Iguaçu (PR) · WhatsApp <a href="{W}" target="_blank" rel="noopener">(45) 92000-8896</a> · <a href="mailto:contato@barackprime.com.br">contato@barackprime.com.br</a> · <a href="/privacidade">Política de Privacidade</a> · <a href="/termos">Termos de uso</a></footer>
</div>
<a class="btn btn-w fab" href="{W}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">WhatsApp</a>
{script}
</body>
</html>
"""


# ---------------------------------------------------------------- financiamento
FIN_FAQ = [
    ("Quanto de entrada preciso para financiar um imóvel em Foz do Iguaçu?",
     "Na Caixa, o financiamento pelo SBPE chega a até 80% do valor do imóvel no sistema SAC, então a entrada mínima costuma ser de 20%. No sistema Price, o percentual financiado é menor. Outros bancos têm regras próprias, e a aprovação depende da análise de crédito."),
    ("Qual o valor máximo de imóvel no SFH?",
     "O limite do Sistema Financeiro da Habitação passou para R$ 2,25 milhões. Imóveis acima desse valor podem ser financiados pelo Sistema de Financiamento Imobiliário (SFI), com regras e taxas próprias de cada banco."),
    ("Posso usar o FGTS na compra?",
     "Pode, se o imóvel for residencial, estiver dentro do limite do SFH e você cumprir as regras do FGTS, como não ter outro imóvel residencial na mesma cidade em que mora ou trabalha. O banco confirma o saldo e as condições na análise."),
    ("Quais custos existem além do valor do imóvel?",
     "O ITBI, imposto municipal pago pelo comprador (em Foz do Iguaçu, cerca de 2,5% sobre o maior valor entre a venda e o valor venal), mais escritura ou registro do contrato no cartório e a avaliação do banco. Algumas linhas permitem somar ITBI e cartório ao financiamento."),
    ("Qual a diferença entre SAC e Price?",
     "No SAC, as parcelas começam mais altas e caem com o tempo, e o total de juros é menor. Na Price, as parcelas são iguais do início ao fim, mas o total pago tende a ser maior."),
    ("Estrangeiro pode financiar imóvel em Foz?",
     "Pode comprar com CPF. O financiamento em banco brasileiro costuma exigir residência no Brasil e comprovação de renda. Sem isso, o mais comum é a compra à vista. Veja o guia em espanhol para compradores do Paraguai."),
]

FIN_PASSOS = [
    ("Simule e defina o teto", "Veja quanto de entrada você tem, quanto cabe na parcela e qual faixa de imóvel faz sentido. Use o simulador abaixo."),
    ("Análise de crédito", "Com RG, CPF, comprovante de renda e de residência, o banco aprova um valor máximo. A aprovação vale por alguns meses."),
    ("Escolha o imóvel", "Agendamos visitas aos imóveis dentro do valor aprovado e conferimos a documentação do imóvel e do vendedor."),
    ("Avaliação e contrato", "O banco avalia o imóvel, emite o contrato e você paga o ITBI. A entrada vai para o vendedor."),
    ("Registro e chaves", "O contrato é registrado no Registro de Imóveis de Foz do Iguaçu. Com o registro, o banco libera o dinheiro e o imóvel é seu."),
]

FIN_SCRIPT = """<script>
(function(){
var f=document.getElementById('simf');if(!f)return;
var brl=function(v){return v.toLocaleString('pt-BR',{style:'currency',currency:'BRL',maximumFractionDigits:0})};
var num=function(id){var v=String(document.getElementById(id).value||'').replace(/\\./g,'').replace(',','.');return Math.max(0,parseFloat(v)||0)};
var wa=document.getElementById('simwa');
function calc(){
  var p=num('preco'),e=num('entrada'),t=num('taxa'),a=Math.round(num('anos'))||30;
  a=Math.min(Math.max(a,1),35);
  var fin=Math.max(0,p-e),n=a*12,i=Math.pow(1+t/100,1/12)-1;
  var sac=fin>0?fin/n+fin*i:0,itbi=p*0.025,pct=p>0?Math.round(e/p*100):0;
  document.getElementById('r-fin').textContent=brl(fin);
  document.getElementById('r-sac').textContent=brl(sac);
  document.getElementById('r-renda').textContent=brl(sac/0.3);
  document.getElementById('r-itbi').textContent=brl(itbi);
  var aviso=document.getElementById('r-aviso');
  aviso.textContent=p>0&&pct<20?'Atenção: a entrada está abaixo de 20%. Na Caixa, o SAC financia até 80% do imóvel.':'';
  var msg='Olá! Fiz a simulação de financiamento no site da Barack Prime: imóvel de '+brl(p)+', entrada de '+brl(e)+' ('+pct+'%), prazo de '+a+' anos. Quero ajuda para encontrar um imóvel nessa faixa.';
  wa.href='https://wa.me/5545920008896?text='+encodeURIComponent(msg);
}
f.addEventListener('input',calc);calc();
})();
</script>"""


def financiamento():
    passos = "".join(f"<li><h3>{E(h)}</h3><p>{E(d)}</p></li>" for h, d in FIN_PASSOS)
    body = f"""<section aria-labelledby="t-reg"><h2 id="t-reg">As regras principais em 2026</h2>
<div class="ok">
<div><b>Até 80%</b><p>A Caixa financia até 80% do imóvel pelo SBPE no sistema SAC. A entrada mínima fica em torno de 20%.</p></div>
<div><b>Até R$ 2,25 mi</b><p>É o novo limite de valor do imóvel no SFH, que permite usar o FGTS. Acima disso, o financiamento segue pelo SFI.</p></div>
<div><b>Até 35 anos</b><p>O prazo pode chegar a 420 meses. Quanto maior a entrada, menor o total pago em juros.</p></div>
</div>
<p class="note">Regras e taxas mudam e cada banco tem as suas. Antes da proposta, confirmamos as condições atuais com o banco escolhido.</p></section>
<section aria-labelledby="t-sim"><h2 id="t-sim">Simule em 1 minuto</h2>
<p style="color:var(--mut);margin:0;max-width:70ch">Valores aproximados, só para planejar. A parcela é a primeira do SAC, sem seguros e taxas do banco. A renda sugerida considera que a parcela ocupe até 30% da renda da família.</p>
<form class="sim" id="simf" onsubmit="return false">
<div class="g">
<label>Valor do imóvel (R$)<input id="preco" inputmode="numeric" value="800000" autocomplete="off"></label>
<label>Entrada (R$)<input id="entrada" inputmode="numeric" value="200000" autocomplete="off"></label>
<label>Juros ao ano (%)<input id="taxa" inputmode="decimal" value="11,5" autocomplete="off"></label>
<label>Prazo (anos)<input id="anos" inputmode="numeric" value="30" autocomplete="off"></label>
</div>
<div class="res" aria-live="polite">
<div><small>Valor financiado</small><b><output id="r-fin">–</output></b></div>
<div><small>1ª parcela (SAC)</small><b><output id="r-sac">–</output></b></div>
<div><small>Renda familiar sugerida</small><b><output id="r-renda">–</output></b></div>
<div><small>ITBI estimado (2,5%)</small><b><output id="r-itbi">–</output></b></div>
</div>
<p id="r-aviso" role="status" style="color:var(--goldsoft);font-size:15px;min-height:1.4em;margin:0 0 10px"></p>
<a class="btn btn-w" id="simwa" href="{E(wa('Olá! Quero ajuda com financiamento de imóvel em Foz do Iguaçu.'))}" target="_blank" rel="noopener">Enviar minha simulação no WhatsApp</a>
<p class="note" style="margin-top:12px">Nada é salvo no site: a simulação só vai para a Barack Prime se você tocar no botão e enviar a mensagem.</p>
</form></section>
<section aria-labelledby="t-pass"><h2 id="t-pass">Passo a passo do financiamento</h2><ol class="p">{passos}</ol></section>
<section aria-labelledby="t-cus"><h2 id="t-cus">Custos além do valor do imóvel</h2>
<div class="ok">
<div><b>ITBI</b><p>Imposto da prefeitura, pago pelo comprador antes do registro. Em Foz do Iguaçu, cerca de 2,5% sobre o maior valor entre a venda e o valor venal.</p></div>
<div><b>Cartório</b><p>Registro do contrato do banco (que já vale como escritura) no Registro de Imóveis. O valor segue a tabela de custas do Paraná.</p></div>
<div><b>Banco</b><p>Avaliação do imóvel e, nas parcelas, seguros obrigatórios e tarifa de administração.</p></div>
</div>
<p class="note">Informação geral, não é consultoria financeira nem jurídica. Simulador oficial: <a href="https://habitacao.caixa.gov.br/siopiweb-web/simulaOperacaoInternet.do?method=inicializarCasoUso" target="_blank" rel="noopener">Caixa</a>.</p></section>"""
    return shell(
        slug="financiamento-imovel-foz-do-iguacu",
        title="Financiamento de imóvel em Foz do Iguaçu | Barack Prime",
        desc="Como financiar imóvel em Foz do Iguaçu em 2026: entrada, FGTS, SAC ou Price, ITBI e passo a passo, com simulador. Fale com um especialista.",
        h1="Financiamento de imóvel em Foz do Iguaçu: guia 2026",
        crumb="Financiamento de imóvel em Foz",
        kicker="Guia do comprador",
        lead="Para financiar um imóvel em Foz do Iguaçu hoje, você precisa de cerca de 20% de entrada, renda compatível com a parcela e o dinheiro do ITBI e do cartório. Veja as regras de 2026, simule a parcela e entenda cada etapa até receber as chaves.",
        body=body, faq=FIN_FAQ,
        whats="Olá! Vim pelo guia de financiamento da Barack Prime e quero ajuda para financiar um imóvel em Foz do Iguaçu.",
        script=FIN_SCRIPT)


# ---------------------------------------------------------------- bairros
BAIRROS = [
    ("Centro", "Prédios e comércio",
     "Quem quer fazer tudo a pé: comércio, bancos, restaurantes, academias e serviços. É onde ficam a maioria dos edifícios residenciais da cidade, como o Residencial Liberty."),
    ("Vila A e Jardim Lancaster", "Casas amplas e arborizado",
     "Região nascida das vilas construídas para os trabalhadores da Itaipu. Ruas largas e arborizadas, terrenos grandes e bom acesso à usina, ao Parque Tecnológico Itaipu e às universidades."),
    ("Condomínios fechados (Terras Alpha I e outros)", "Segurança e lazer",
     "Para famílias que querem portaria, área verde e lazer dentro do condomínio. Os condomínios de alto padrão de Foz ficam em regiões de crescimento e com acesso rápido ao Centro."),
    ("Jardim Panorama e entorno", "Casas térreas",
     "Bairro residencial de casas, com ruas mais tranquilas e acesso fácil às avenidas principais. Bom para quem quer quintal e garagem para vários carros."),
    ("Polo Centro e Vila Yolanda", "Perto de tudo",
     "Bairros residenciais vizinhos ao Centro, com casas e prédios menores. Combinam rua tranquila com comércio a poucos minutos."),
    ("Região das Cataratas", "Natureza e aeroporto",
     "Ao longo da Rodovia das Cataratas, a caminho do Parque Nacional e do aeroporto. Para quem quer mais verde e espaço, com hotéis e restaurantes por perto."),
]

BAIRROS_FAQ = [
    ("Qual o melhor bairro para morar em Foz do Iguaçu?",
     "Depende do estilo de vida. O Centro é ideal para fazer tudo a pé. A Vila A e o Jardim Lancaster têm casas amplas e ruas arborizadas. Os condomínios fechados, como o Terras Alpha I, oferecem segurança e lazer para famílias."),
    ("Onde morar em Foz do Iguaçu com família?",
     "Famílias costumam escolher condomínios fechados ou bairros residenciais como a Vila A e o Jardim Lancaster, pela tranquilidade, pelos terrenos maiores e pela proximidade de escolas e universidades."),
    ("Qual bairro de Foz é melhor para quem trabalha na Itaipu?",
     "A Vila A e o Jardim Lancaster ficam no caminho da usina e do Parque Tecnológico Itaipu, por isso são muito procurados por quem trabalha na região."),
    ("Foz do Iguaçu é boa para morar?",
     "Foz tem aeroporto internacional, universidades públicas, hospitais de referência, as Cataratas e a vida de fronteira, com Argentina e Paraguai a poucos minutos. Veja o guia completo para morar em Foz."),
    ("Dá para morar em Foz e trabalhar em Ciudad del Este?",
     "Sim, muita gente faz esse trajeto pela Ponte da Amizade. Bairros com saída rápida para a BR-277, como o Centro e a região norte, ajudam no dia a dia. O tempo de travessia varia muito com o movimento na ponte."),
]


def bairros():
    arts = "".join(f'<article><span class="tag">{E(t)}</span><h3 style="margin-top:8px">{E(n)}</h3><p>{E(d)}</p></article>' for n, t, d in BAIRROS)
    body = f"""<section aria-labelledby="t-b"><h2 id="t-b">Os bairros mais procurados</h2>
<div class="bairros">{arts}</div>
<p class="note">Descrição geral para orientar a busca. Preço, segurança e infraestrutura variam de rua para rua: na visita, mostramos cada região de perto.</p></section>
<section aria-labelledby="t-esc"><h2 id="t-esc">Como escolher</h2>
<div class="ok">
<div><b>Rotina</b><p>Onde você trabalha e onde os filhos estudam pesa mais que tudo. Teste o trajeto no horário de pico.</p></div>
<div><b>Casa ou prédio</b><p>Casa dá espaço e quintal; prédio e condomínio dão portaria e menos manutenção.</p></div>
<div><b>Fronteira</b><p>Se você vai muito ao Paraguai ou à Argentina, prefira saída rápida para a Ponte da Amizade ou para a Ponte Tancredo Neves.</p></div>
</div>
<p style="margin-top:22px"><a href="/guia-foz-do-iguacu">Guia completo para morar em Foz do Iguaçu →</a></p></section>"""
    return shell(
        slug="bairros-foz-do-iguacu",
        title="Melhores bairros para morar em Foz do Iguaçu | Barack Prime",
        desc="Centro, Vila A, Jardim Lancaster, condomínios fechados e mais: como escolher o melhor bairro para morar em Foz do Iguaçu, com imóveis à venda.",
        h1="Melhores bairros para morar em Foz do Iguaçu",
        crumb="Bairros de Foz do Iguaçu",
        kicker="Guia do comprador",
        lead="Os bairros mais procurados para morar em Foz do Iguaçu são o Centro, para quem quer tudo a pé; a Vila A e o Jardim Lancaster, com casas amplas e ruas arborizadas; e os condomínios fechados, para famílias que buscam segurança e lazer. Veja o perfil de cada região e os imóveis disponíveis.",
        body=body, faq=BAIRROS_FAQ,
        whats="Olá! Vim pelo guia de bairros da Barack Prime e quero ajuda para escolher onde morar em Foz do Iguaçu.")


if __name__ == "__main__":
    for nome, fn, t, d in [("financiamento-imovel-foz-do-iguacu.html", financiamento, "Financiamento de imóvel em Foz do Iguaçu | Barack Prime", ""),
                           ("bairros-foz-do-iguacu.html", bairros, "", "")]:
        out = fn()
        title = re.search(r"<title>(.*?)</title>", out).group(1)
        desc = re.search(r'name="description" content="([^"]*)"', out).group(1)
        assert len(html.unescape(title)) <= 62 and len(html.unescape(desc)) <= 160, (nome, len(title), len(desc))
        open(os.path.join(ROOT, nome), "w", encoding="utf-8").write(out)
        print("ok", nome, len(html.unescape(title)), len(html.unescape(desc)))
