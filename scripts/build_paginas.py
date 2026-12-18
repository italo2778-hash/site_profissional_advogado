#!/usr/bin/env python3
"""Gera as páginas do site fora do blog: home, landing page de empresas, 404 e redirecionamentos.

Como usar:
  export SITE_EMAIL="seu-email"
  python3 scripts/build_paginas.py
  python3 scripts/build_blog.py   (lê scripts/paginas.json para o sitemap e o llms.txt)

O texto de cada página fica em scripts/conteudo_paginas.py. Este arquivo cuida da moldura:
cabeçalho, rodapé, WhatsApp (botão flutuante e formulário de triagem), metadados e Google Tag Manager.
A página /financiamento/ é escrita à mão e não passa por aqui.
"""
import html, json, os, sys, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conteudo_paginas as C  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.italobezerraadvogado.com.br"
NOME = "Italo Bezerra Advocacia"
AUTOR = "Italo Bezerra"
OAB = "OAB/PI 25.603"
NUM = "5586999765214"
TEL = "(86) 99976-5214"
EMAIL = os.environ.get("SITE_EMAIL", "").strip()
if not EMAIL:
    sys.exit("Defina a variável SITE_EMAIL com o e-mail de contato antes de gerar as páginas.")
IG = "https://www.instagram.com/italobezerra_adv/"
TT = "https://www.tiktok.com/@italobezerra.advogado"
IMG_OG = SITE + "/contract-banner.jpg"
MANUAL = "/manual/manual-de-recuperacao-financeira.pdf"
ASSINATURA = "Pague só o justo. Proteja o que você construiu."

e = lambda s: html.escape(s, quote=True)

GTM_HEAD = """<script>
(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-WGFQX7LF');
</script>"""
GTM_BODY = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WGFQX7LF" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>'
FONTES = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
          '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">')

ICONE_WA = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16.04 3C8.86 3 3.03 8.82 3.03 16c0 2.3.6 4.54 1.74 6.52L3 29l6.65-1.74A12.94 12.94 0 0 0 16.04 29C23.2 29 29 23.18 29 16S23.2 3 16.04 3Zm0 23.8c-2.02 0-4-.54-5.72-1.57l-.41-.24-3.95 1.03 1.05-3.84-.27-.4A10.73 10.73 0 0 1 5.27 16c0-5.94 4.83-10.77 10.77-10.77 5.93 0 10.75 4.83 10.75 10.77 0 5.94-4.82 10.8-10.75 10.8Zm5.9-8.06c-.32-.16-1.91-.94-2.2-1.05-.3-.11-.51-.16-.73.16-.21.32-.83 1.05-1.02 1.27-.19.21-.38.24-.7.08-.32-.16-1.36-.5-2.59-1.6-.96-.85-1.6-1.9-1.79-2.22-.19-.32-.02-.5.14-.65.15-.14.32-.38.48-.56.16-.19.21-.32.32-.54.1-.21.05-.4-.03-.56-.08-.16-.72-1.74-.99-2.38-.26-.63-.53-.54-.73-.55h-.62c-.21 0-.56.08-.86.4-.3.32-1.13 1.1-1.13 2.69 0 1.58 1.16 3.12 1.32 3.33.16.21 2.28 3.48 5.52 4.88.77.33 1.37.53 1.84.68.77.25 1.48.21 2.03.13.62-.09 1.91-.78 2.18-1.53.27-.75.27-1.4.19-1.53-.08-.13-.29-.21-.61-.37Z"/></svg>')


def wa(origem, tema=""):
    """Link do WhatsApp com mensagem que diz de onde a pessoa veio."""
    msg = f"Olá, Dr. Italo. Vim pelo site ({origem})" + (f" e quero falar sobre {tema}." if tema else ".")
    return f"https://wa.me/{NUM}?text=" + urllib.parse.quote(msg)


def conferir(txt=""):
    return f'<mark class="cf">[CONFERIR{": " + txt if txt else ""}]</mark>'


def botao_wa(href, texto="Conversar no WhatsApp", cls="bw"):
    return f'<a class="btn {cls} wpp" href="{href}" target="_blank" rel="noopener noreferrer">{ICONE_WA}{texto}</a>'


def flutuante(href):
    return (f'<a class="wa wpp" href="{href}" target="_blank" rel="noopener noreferrer" aria-label="Conversar com Italo Bezerra no WhatsApp">'
            f'{ICONE_WA}<span class="wl">WhatsApp</span></a>')


ESCRITORIO = {
    "@type": "LegalService",
    "@id": SITE + "/#escritorio",
    "name": NOME,
    "url": SITE + "/",
    "image": SITE + "/lawyer-hero.jpg",
    "email": EMAIL,
    "telephone": "+55-86-99976-5214",
    "openingHours": "Mo-Fr 08:00-18:00",
    "address": {"@type": "PostalAddress", "addressLocality": "Teresina", "addressRegion": "PI", "addressCountry": "BR"},
    "areaServed": {"@type": "Country", "name": "Brasil"},
    "knowsAbout": ["Direito Bancário", "Pronampe", "Capital de giro", "Defesa em execução bancária", "Dívida bancária de empresas",
                   "Revisão de contratos bancários", "Busca e apreensão de veículo", "Superendividamento", "Direito do Consumidor"],
    "sameAs": [IG, TT],
}
PESSOA = {
    "@type": "Person",
    "@id": SITE + "/#italo",
    "name": AUTOR,
    "jobTitle": "Advogado bancário",
    "identifier": {"@type": "PropertyValue", "name": "OAB/PI", "value": "25603"},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "Faculdade iCEV"},
    "url": SITE + "/",
    "image": SITE + "/lawyer-hero.jpg",
    "worksFor": {"@id": SITE + "/#escritorio"},
    "knowsAbout": ["Direito Bancário", "Pronampe", "Capital de giro", "Execução bancária", "Direito do Consumidor"],
    "sameAs": [IG, TT],
}

MENU = [("/#sobre", "Sobre"), ("/#atuacao", "Atuação"), ("/pronampe/", "Empresas"), ("/financiamento/", "Financiamento"),
        ("/#manual", "Manual"), ("/blog/", "Blog"), ("/#contato", "Contato")]


def nav(atual=""):
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{u}"{cur if u == atual else ""}>{t}</a></li>' for u, t in MENU)
    return f"""<header class="nav">
  <div class="c">
    <a class="logo" href="/">Italo Bezerra<small>Advogado bancário</small></a>
    <nav aria-label="Principal"><ul id="menu">{lis}</ul></nav>
    <button class="menu-btn" type="button" aria-controls="menu" aria-expanded="false">Menu</button>
    {botao_wa("__WA__", "WhatsApp")}
  </div>
</header>"""


def rodape(paginas=None):
    return f"""<footer>
  <div class="c">
    <div class="cols">
      <div><span class="logo">Italo Bezerra<small>Advogado bancário</small></span>
        <p>Teresina (PI), com atendimento online em todo o Brasil.<br>{OAB}</p>
        <p style="margin-top:12px"><a href="https://wa.me/{NUM}" target="_blank" rel="noopener noreferrer">WhatsApp {TEL}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <div><h4>Atendimento</h4><ul>
        <li><a href="/pronampe/">Pronampe e capital de giro</a></li>
        <li><a href="/pronampe/#execucao">Empresa executada pelo banco</a></li>
        <li><a href="/financiamento/">Financiamento de veículo</a></li>
        <li><a href="{C.ART_BLOQUEIO}">Conta bloqueada</a></li>
        <li><a href="{C.ART_SUPER}">Superendividamento</a></li></ul></div>
      <div><h4>Conteúdo</h4><ul>
        <li><a href="/blog/">Blog</a></li>
        <li><a href="{MANUAL}" data-manual>Manual de recuperação financeira</a></li>
        <li><a href="{IG}" target="_blank" rel="noopener noreferrer">Instagram</a></li>
        <li><a href="{TT}" target="_blank" rel="noopener noreferrer">TikTok</a></li></ul></div>
    </div>
    <p class="leg">© <span id="ano"></span> {NOME} · {OAB}</p>
  </div>
</footer>"""


def form_triagem(origem, divida_padrao=""):
    """Formulário curto que monta a mensagem do WhatsApp já com as informações do caso."""
    def radios(nome, opcoes):
        return '<div class="op">' + "".join(
            f'<label><input type="radio" name="{nome}" value="{e(o)}"><span>{e(o)}</span></label>' for o in opcoes) + "</div>"
    dividas = ["Pronampe", "Capital de giro", "Outro empréstimo da empresa", "Financiamento de veículo", "Consignado",
               "Cartão de crédito ou cheque especial", "Empréstimo pessoal", "Golpe ou transação que não reconheço", "Outra"]
    ops = "".join(f'<option{" selected" if d == divida_padrao else ""}>{e(d)}</option>' for d in dividas)
    valores = ["Até R$ 20 mil", "De R$ 20 mil a R$ 50 mil", "De R$ 50 mil a R$ 100 mil", "De R$ 100 mil a R$ 300 mil", "Mais de R$ 300 mil", "Não sei"]
    return f"""<form class="tri" id="triagem" data-origem="{e(origem)}" novalidate>
  <h3>Me conta o seu caso</h3>
  <p>Leva menos de um minuto. No final, o WhatsApp abre com as suas respostas prontas para enviar.</p>
  <div class="row">
    <div class="f"><label for="t-nome">Seu nome</label><input id="t-nome" name="nome" autocomplete="name" required></div>
    <div class="f"><label for="t-cidade">Cidade e estado</label><input id="t-cidade" name="cidade" autocomplete="address-level2" placeholder="Ex.: Teresina (PI)"></div>
  </div>
  <fieldset class="f"><legend>Quem tem a dívida?</legend>{radios("perfil", ["Minha empresa (ME ou MEI)", "Minha empresa (outro porte)", "Eu, servidor público", "Eu, autônomo", "Eu, com carteira assinada", "Outro"])}</fieldset>
  <div class="row">
    <div class="f"><label for="t-divida">Que dívida é essa?</label><select id="t-divida" name="divida" required><option value="">Escolha</option>{ops}</select></div>
    <div class="f"><label for="t-banco">Com qual banco?</label><input id="t-banco" name="banco" placeholder="Ex.: Caixa, BB, Itaú"></div>
  </div>
  <div class="f"><label for="t-valor">Valor aproximado da dívida</label><select id="t-valor" name="valor"><option value="">Escolha</option>{"".join(f"<option>{e(v)}</option>" for v in valores)}</select></div>
  <fieldset class="f"><legend>Como está hoje?</legend>{radios("situacao", ["Em dia, mas apertado", "Com parcelas atrasadas", "O banco entrou na Justiça", "Conta bloqueada", "Recebi uma proposta do banco"])}</fieldset>
  <fieldset class="f"><legend>Tem garantia ou alguém assinou como avalista?</legend>{radios("garantia", ["Sim", "Não", "Não sei"])}</fieldset>
  <div class="f"><label for="t-msg">Quer contar mais alguma coisa? (opcional)</label><textarea id="t-msg" name="msg"></textarea></div>
  <button class="btn bw" type="submit">{ICONE_WA}Enviar pelo WhatsApp</button>
  <p class="erro" role="alert">Preencha seu nome, quem tem a dívida, o tipo da dívida e como ela está hoje.</p>
  <p class="note">Suas respostas vão só para o meu WhatsApp, e você revisa a mensagem antes de enviar.</p>
</form>"""


SCRIPT = """<script>
__REVELA__
document.getElementById("ano").textContent=new Date().getFullYear();
var dl=function(o){window.dataLayer=window.dataLayer||[];window.dataLayer.push(o)};
var nv=document.querySelector(".nav"),mb=document.querySelector(".menu-btn");
function fecha(){nv.classList.remove("open");mb.setAttribute("aria-expanded","false")}
mb.addEventListener("click",function(){mb.setAttribute("aria-expanded",nv.classList.toggle("open"))});
nv.querySelectorAll("ul a").forEach(function(a){a.addEventListener("click",fecha)});
document.addEventListener("keydown",function(e){if(e.key==="Escape")fecha()});
window.addEventListener("resize",function(){if(innerWidth>1000)fecha()});
// Conversões no GTM
document.querySelectorAll(".wpp").forEach(function(a){a.addEventListener("click",function(){var c=a.closest("[data-t]");dl({event:"clique_whatsapp",local:a.classList.contains("wa")?"flutuante":(a.closest(".nav")?"menu":(c?"cartao":"pagina")),tema:c?c.dataset.t:document.body.dataset.tema});});});
document.querySelectorAll("[data-t] .lk").forEach(function(a){a.addEventListener("click",function(){dl({event:"clique_saiba_mais",tema:a.closest("[data-t]").dataset.t});});});
document.querySelectorAll("[data-manual]").forEach(function(a){a.addEventListener("click",function(){dl({event:"download_manual"});});});
// Teste rápido da landing page
var ts=document.getElementById("teste");
if(ts)ts.addEventListener("change",function(){var n=ts.querySelectorAll("input:checked").length;ts.querySelector(".res").classList.toggle("on",n>=(+ts.dataset.min||2));});
// Formulário de triagem → WhatsApp
var fm=document.getElementById("triagem");
if(fm)fm.addEventListener("submit",function(ev){ev.preventDefault();
var v=function(n){var x=fm.querySelector('[name="'+n+'"]:checked')||fm.querySelector('[name="'+n+'"]:not([type=radio])');return x?x.value.trim():""};
var er=fm.querySelector(".erro");
if(!v("nome")||!v("perfil")||!v("divida")||!v("situacao")){er.classList.add("on");return}
er.classList.remove("on");
var l=["Olá, Dr. Italo. Vim pelo site ("+fm.dataset.origem+") e preenchi o formulário.","","Nome: "+v("nome")];
if(v("cidade"))l.push("Cidade: "+v("cidade"));
l.push("Quem tem a dívida: "+v("perfil"),"Dívida: "+v("divida")+(v("banco")?" ("+v("banco")+")":""));
if(v("valor"))l.push("Valor aproximado: "+v("valor"));
l.push("Situação: "+v("situacao"));
if(v("garantia"))l.push("Garantia ou aval: "+v("garantia"));
if(v("msg"))l.push("",""+v("msg"));
dl({event:"formulario_triagem",perfil:v("perfil"),divida:v("divida"),valor:v("valor"),situacao:v("situacao")});
dl({event:"clique_whatsapp",local:"formulario",tema:v("divida")});
window.open("https://wa.me/__NUM__?text="+encodeURIComponent(l.join("\\n")),"_blank","noopener,noreferrer");});
</script>"""


# Animação de entrada dos blocos ao rolar a página (leve, sem biblioteca)
REVELA = """(function(){if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches)return;
var els=document.querySelectorAll(".sh,.area,.prob,.steps li,.avisos>div,.nums>div,.caso,.quem,.tri,.conta,.about,.manual,.post,.feat,.faq,.teste:not(.hero .teste),.stats div,.lig,.calc-wrap");
document.documentElement.classList.add("rv-on");
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("rv-in");io.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px"});
els.forEach(function(el,i){el.classList.add("rv");el.style.transitionDelay=(i%4)*60+"ms";io.observe(el)});})();"""


def faq_html(perguntas):
    return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><div class="r tx">{r}</div></details>' for q, r in perguntas) + "</div>"


def faq_ld(url, perguntas):
    import re
    limpa = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
    return {"@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": limpa(r)}} for q, r in perguntas]}


def head(p, url, grafo, robots="index,follow,max-snippet:-1,max-image-preview:large", canonical=True):
    can = f'<link rel="canonical" href="{url}">\n' if canonical else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#171614">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["description"])}">
<meta name="author" content="{AUTOR}">
<meta name="robots" content="{robots}">
{can}<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{NOME}">
<meta property="og:title" content="{e(p["og_title"])}">
<meta property="og:description" content="{e(p["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{IMG_OG}">
<meta name="twitter:card" content="summary_large_image">
{FONTES}
{GTM_HEAD}
<link rel="stylesheet" href="/assets/site.css">
{p.get("extra_head", "")}
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False)}
</script>
</head>"""


def pagina(p):
    url = SITE + p["path"]
    link = wa(p["origem"])
    grafo = [ESCRITORIO, PESSOA, {"@type": "WebPage", "@id": url, "url": url, "name": p["title"], "description": p["description"],
                                   "inLanguage": "pt-BR", "isPartOf": {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": NOME}}]
    if p.get("servico"):
        grafo.append({"@type": "Service", "@id": url + "#servico", "name": p["servico"], "serviceType": p["servico"],
                      "provider": {"@id": SITE + "/#escritorio"}, "areaServed": {"@type": "Country", "name": "Brasil"}, "url": url})
        grafo.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["menu"], "item": url}]})
    if p.get("faq"):
        grafo.append(faq_ld(url, p["faq"]))
    import re
    corpo = re.sub(r"__WA_([^_\"<]+)__", lambda m: wa(p["origem"], m.group(1)), p["corpo"])
    corpo = (corpo.replace("__FAQ__", faq_html(p.get("faq", [])))
             .replace("__FORM__", form_triagem(p["origem"], p.get("divida_padrao", "")))
             .replace("__BTNWA__", botao_wa(link)).replace("__WA__", link).replace("__ICONEWA__", ICONE_WA))
    fecho = ""
    if p.get("fecho_titulo"):
        fecho = f"""<section class="end">
  <div class="c">
    <h2>{p["fecho_titulo"]}</h2>
    <p>{p["fecho_texto"]}</p>
    <div class="acts">{botao_wa(link)}<a class="btn bo" href="#contato">Preencher o formulário <span class="ar">→</span></a></div>
    <p class="ass">{ASSINATURA}</p>
  </div>
</section>"""
    robots = "noindex" if p.get("noindex") else "index,follow,max-snippet:-1,max-image-preview:large"
    return f"""{head(p, url, grafo, robots, canonical=not p.get("noindex"))}
<body data-tema="{e(p["origem"])}">
{GTM_BODY}
{nav(p.get("nav_atual", p["path"])).replace("__WA__", link)}
<main>
{corpo}
</main>
{fecho}
{rodape()}
{flutuante(link)}
{SCRIPT.replace("__NUM__", NUM).replace("__REVELA__", REVELA)}
{p.get("extra_body", "")}
</body>
</html>
"""


def redirecionamento(destino):
    """Página antiga que passou a apontar para outra (o GitHub Pages não faz 301)."""
    url = SITE + destino
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Página movida | {NOME}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={destino}">
<script>location.replace("{destino}")</script>
</head>
<body><p>Esta página mudou de endereço. <a href="{destino}">Continue por aqui</a>.</p></body>
</html>
"""


def main():
    paginas = C.paginas()
    for p in paginas:
        destino = os.path.join(RAIZ, p["path"].strip("/"), "index.html") if p["path"] != "/" else os.path.join(RAIZ, "index.html")
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        open(destino, "w", encoding="utf-8").write(pagina(p))
    open(os.path.join(RAIZ, "404.html"), "w", encoding="utf-8").write(pagina(C.pagina_404()))
    for antigo, novo in C.REDIRECIONAMENTOS.items():
        pasta = os.path.join(RAIZ, antigo.strip("/"))
        os.makedirs(pasta, exist_ok=True)
        open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(redirecionamento(novo))
    # lista lida pelo build_blog.py para o sitemap e o llms.txt
    lista = [{"path": p["path"], "titulo": p["menu"], "menu": p["menu"], "grupo": p.get("grupo", ""), "resumo": p["description"],
              "prioridade": p.get("prioridade", "0.8")} for p in paginas]
    json.dump(lista, open(os.path.join(RAIZ, "scripts", "paginas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("Geradas", len(paginas), "páginas, 404 e", len(C.REDIRECIONAMENTOS), "redirecionamentos")


if __name__ == "__main__":
    main()
