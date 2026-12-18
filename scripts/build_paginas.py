#!/usr/bin/env python3
"""Gera as páginas comerciais do site (home e páginas de serviço) no visual do redesenho de dez/2026.

Como usar:
  export SITE_EMAIL="seu-email"
  python3 scripts/build_paginas.py
Depois rode scripts/build_blog.py, que lê scripts/paginas.json para montar o sitemap e o llms.txt.

O conteúdo de cada página fica em scripts/conteudo_paginas.py. Este arquivo cuida só da moldura
(cabeçalho, rodapé, metadados, dados estruturados, WhatsApp e Google Tag Manager).
Trechos que precisam de conferência de Italo aparecem marcados com [CONFERIR].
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
ASSINATURA = "Pague só o justo. Proteja o que você construiu."

e = lambda s: html.escape(s, quote=True)

GTM_HEAD = """<script>
(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-WGFQX7LF');
</script>"""
GTM_BODY = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WGFQX7LF" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>'
FONTES = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
          '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;0,900;1,600&family=Raleway:wght@400;500;600;700&display=swap" rel="stylesheet">')


def wa(origem):
    """Link do WhatsApp com mensagem que identifica a página de origem."""
    msg = f"Olá, Dr. Italo. Vim pelo site ({origem}) e quero te contar o que aconteceu com minha dívida."
    return f"https://wa.me/{NUM}?text=" + urllib.parse.quote(msg)


def conferir(txt=""):
    return f'<mark class="cf">[CONFERIR{": " + txt if txt else ""}]</mark>'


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
    "knowsAbout": ["Direito Bancário", "Dívida bancária de empresas", "Pronampe", "Capital de giro", "Defesa em execução bancária",
                   "Renegociação de dívida empresarial", "Revisão de contratos bancários", "Proteção patrimonial"],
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


def nav(atual):
    itens = [("/pronampe/", "Pronampe"), ("/capital-de-giro/", "Capital de giro"), ("/defesa-execucao-bancaria/", "Execução"),
             ("/metodo-3-tempos/", "Método"), ("/blog/", "Blog")]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{u}"{cur if u == atual else ""}>{t}</a></li>' for u, t in itens)
    return f"""<header class="nav">
  <div class="c">
    <a class="logo" href="/">Italo Bezerra<small>Advogado bancário</small></a>
    <nav aria-label="Principal"><ul id="menu">{lis}</ul></nav>
    <button class="menu-btn" type="button" aria-controls="menu" aria-expanded="false">Menu</button>
    <a class="btn bp wpp" href="__WA__" target="_blank" rel="noopener noreferrer">Me conta o que aconteceu</a>
  </div>
</header>"""


def rodape(paginas):
    empresa = [p for p in paginas if p.get("grupo") == "empresa"]
    outros = [p for p in paginas if p.get("grupo") == "outros"]
    li = lambda ps: "".join(f'<li><a href="{p["path"]}">{e(p["menu"])}</a></li>' for p in ps)
    return f"""<footer>
  <div class="c">
    <div class="cols">
      <div><span class="logo">Italo Bezerra</span><p>Advogado bancário · {OAB}<br>Teresina (PI) e atendimento online em todo o Brasil</p>
      <p style="margin-top:10px"><a href="https://wa.me/{NUM}" target="_blank" rel="noopener noreferrer">WhatsApp {TEL}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{IG}" target="_blank" rel="noopener noreferrer">Instagram</a> · <a href="{TT}" target="_blank" rel="noopener noreferrer">TikTok</a></p></div>
      <div><h4>Empresas</h4><ul>{li(empresa)}</ul></div>
      <div><h4>Outros atendimentos</h4><ul>{li(outros)}<li><a href="/financiamento/">Simulador de financiamento</a></li><li><a href="/blog/">Blog</a></li></ul></div>
    </div>
    <p class="leg">Conteúdo informativo. Não constitui aconselhamento jurídico nem promessa de resultado: cada caso depende dos documentos e das circunstâncias concretas. © <span id="ano"></span> {NOME}.</p>
  </div>
</footer>"""


SCRIPT = """<script>
document.getElementById("ano").textContent=new Date().getFullYear();
var nv=document.querySelector(".nav"),mb=document.querySelector(".menu-btn");
function fecha(){nv.classList.remove("open");mb.setAttribute("aria-expanded","false")}
mb.addEventListener("click",function(){mb.setAttribute("aria-expanded",nv.classList.toggle("open"))});
nv.querySelectorAll("ul a").forEach(function(a){a.addEventListener("click",fecha)});
document.addEventListener("keydown",function(e){if(e.key==="Escape")fecha()});
window.addEventListener("resize",function(){if(innerWidth>1000)fecha()});
// Conversões no GTM: cliques no WhatsApp e nos cartões de serviço
document.querySelectorAll(".wpp").forEach(function(a){a.addEventListener("click",function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"clique_whatsapp",local:a.classList.contains("wa")?"flutuante":(a.closest(".nav")?"menu":"pagina"),tema:document.body.dataset.tema});});});
document.querySelectorAll("[data-t]").forEach(function(c){c.addEventListener("click",function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"clique_saiba_mais",tema:c.dataset.t});});});
var fm=document.getElementById("contatoForm");
if(fm)fm.addEventListener("submit",function(ev){ev.preventDefault();
var m="Olá, Dr. Italo. Vim pelo site. Meu nome é "+fm.nome.value.trim()+".\\nAssunto: "+fm.assunto.value+"."+(fm.msg.value.trim()?"\\n\\n"+fm.msg.value.trim():"");
window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"clique_whatsapp",local:"formulario",tema:fm.assunto.value});
window.open("https://wa.me/__NUM__?text="+encodeURIComponent(m),"_blank","noopener,noreferrer");});
</script>"""


def faq_html(perguntas):
    return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><div class="r tx">{r}</div></details>' for q, r in perguntas) + "</div>"


def faq_ld(url, perguntas):
    import re
    limpa = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s.replace(conferir(), "")))).strip()
    return {"@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": limpa(r)}} for q, r in perguntas]}


def pagina(p, paginas):
    url = SITE + p["path"]
    link = wa(p["origem"])
    grafo = [ESCRITORIO, PESSOA, {"@type": "WebPage", "@id": url, "url": url, "name": p["title"], "description": p["description"],
                                   "inLanguage": "pt-BR", "isPartOf": {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": NOME}}]
    if p["path"] != "/" and p.get("servico"):
        grafo.append({"@type": "Service", "@id": url + "#servico", "name": p["servico"], "serviceType": p["servico"],
                      "provider": {"@id": SITE + "/#escritorio"}, "areaServed": {"@type": "Country", "name": "Brasil"}, "url": url})
        grafo.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["menu"], "item": url}]})
    if p.get("faq"):
        grafo.append(faq_ld(url, p["faq"]))
    corpo = p["corpo"].replace("__WA__", link).replace("__FAQ__", faq_html(p.get("faq", []))).replace("__CF__", conferir())
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#1F1E1C">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["description"])}">
<meta name="author" content="{AUTOR}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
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
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False)}
</script>
</head>
<body data-tema="{e(p["origem"])}">
{GTM_BODY}
{nav(p["path"]).replace("__WA__", link)}
<main>
{corpo}
</main>
<section class="end">
  <div class="c">
    <h2>{p.get("fecho_titulo", "Me conta o que aconteceu")}</h2>
    <p>{p.get("fecho_texto", "Antes de qualquer proposta, analiso seu contrato e seu extrato. A conversa é sigilosa e sem julgamento.")}</p>
    <a class="btn bl wpp" href="{link}" target="_blank" rel="noopener noreferrer">Me conta o que aconteceu</a>
    <p class="ass">{ASSINATURA}</p>
  </div>
</section>
{rodape(paginas)}
<a class="wa wpp" href="{link}" target="_blank" rel="noopener noreferrer" aria-label="Falar com Italo Bezerra pelo WhatsApp">WhatsApp</a>
{SCRIPT.replace("__NUM__", NUM)}
</body>
</html>
"""


def main():
    paginas = C.paginas(conferir)
    for p in paginas:
        destino = os.path.join(RAIZ, p["path"].strip("/"), "index.html") if p["path"] != "/" else os.path.join(RAIZ, "index.html")
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        open(destino, "w", encoding="utf-8").write(pagina(p, paginas))
    # página 404 (endereços removidos ou digitados errado), fora do sitemap
    p404 = {"path": "/404/", "menu": "Página não encontrada", "origem": "página não encontrada",
            "title": "Página não encontrada | Italo Bezerra, advogado bancário", "og_title": "Página não encontrada",
            "description": "Esta página não existe mais. Veja os atendimentos para dívida bancária de empresas e pessoas.", "servico": "",
            "corpo": '<section class="hero"><div class="c"><div><span class="eb">Página não encontrada</span><h1>Esta página não existe mais</h1>'
                     '<p class="sub">O conteúdo pode ter mudado de endereço. Veja abaixo os atendimentos ou volte para o início.</p>'
                     '<div class="acts"><a class="btn bp" href="/">Ir para o início</a><a class="btn bo" href="/blog/">Ver o blog</a></div></div></div></section>'}
    html404 = pagina(p404, paginas).replace('<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">', '<meta name="robots" content="noindex">')
    html404 = html404.replace(f'<link rel="canonical" href="{SITE}/404/">\n', "")
    open(os.path.join(RAIZ, "404.html"), "w", encoding="utf-8").write(html404)
    # lista lida pelo build_blog.py para o sitemap e o llms.txt
    lista = [{"path": p["path"], "titulo": p["menu"], "menu": p["menu"], "grupo": p.get("grupo", ""), "resumo": p["description"],
              "prioridade": p.get("prioridade", "0.8")} for p in paginas]
    json.dump(lista, open(os.path.join(RAIZ, "scripts", "paginas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("Geradas", len(paginas), "páginas:", ", ".join(p["path"] for p in paginas))


if __name__ == "__main__":
    main()
