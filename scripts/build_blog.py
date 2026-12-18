#!/usr/bin/env python3
"""Gera o blog estático (uma página HTML por artigo), o sitemap, o robots.txt e o llms.txt.

Como publicar um artigo novo:
  1. Edite scripts/posts.json (copie um bloco e preencha os campos).
  2. Faça commit e push. O GitHub Actions (.github/workflows/gerar-blog.yml) roda este
     script com o segredo SITE_EMAIL e publica as pastas geradas (blog/, sitemap.xml,
     robots.txt, llms.txt).
  Para gerar no computador: export SITE_EMAIL="seu-email" e rode python3 scripts/build_blog.py

Campos de cada post em posts.json:
  slug         endereço da página (minúsculas, sem acento, com hífens): /blog/SLUG/
  aliases      endereços antigos (?artigo=...) que devem redirecionar para este
  tipo         Artigo | Atualização | Bastidores | Atividade
  tema         assunto livre (Bancário, Consumidor, Família...)
  date         data de publicação AAAA-MM-DD
  modified     data da última revisão AAAA-MM-DD (atualize ao revisar o texto)
  title        título da página (H1), com a pergunta ou o termo que a pessoa pesquisa
  seo_title    título curto para o Google (até ~60 caracteres)
  description  resumo para o Google (até ~155 caracteres)
  summary      resumo curto para os cartões do blog
  keywords     termos pesquisados (lista)
  quick        "Resposta rápida": 40 a 70 palavras respondendo direto à pergunta
  image        (opcional) imagem de compartilhamento, caminho a partir da raiz (/blog/.../capa.jpg)
  related      slugs de artigos relacionados ("Leia também")
  pagina       (opcional) página de atendimento ligada ao artigo, ex.: /pronampe/
  pagina_titulo (opcional) texto do link para essa página
  body         HTML do texto. Use <h2> para seções e, para FAQ, um
               <h2>Perguntas frequentes</h2> seguido de pares <h3>pergunta</h3><p>resposta</p>.
"""
import html, json, re, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.italobezerraadvogado.com.br"
NOME = "Italo Bezerra Advocacia"
AUTOR = "Italo Bezerra"
OAB = "OAB/PI 25.603"
WA = "https://wa.me/5586999765214"
# O e-mail de contato fica fora do código: o GitHub Actions o lê do segredo SITE_EMAIL.
# Para gerar o blog no computador, defina antes: export SITE_EMAIL="seu-email"
EMAIL = os.environ.get("SITE_EMAIL", "").strip()
if not EMAIL:
    sys.exit("Defina a variável SITE_EMAIL com o e-mail de contato antes de gerar o blog.")
IG = "https://www.instagram.com/italobezerra_adv/"
TT = "https://www.tiktok.com/@italobezerra.advogado"
IMG_OG = SITE + "/contract-banner.jpg"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
CLS = {"Atualização": "a", "Bastidores": "b", "Atividade": "x"}
TIPOS = ["Artigo", "Atualização", "Bastidores", "Atividade"]

e = lambda s: html.escape(s, quote=True)


def data_br(d):
    a, m, dia = d.split("-")
    return f"{int(dia)} de {MESES[int(m) - 1]} de {a}"


def texto(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def minutos(p):
    return max(1, round(len(texto(p["body"]).split()) / 190))


def slugify(s):
    s = texto(s).lower()
    for a, b in zip("áàâãäéèêëíìîïóòôõöúùûüç", "aaaaaeeeeiiiiooooouuuuc"):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]


def prepara_corpo(body):
    """Coloca id nos <h2> e devolve (html, lista de (id, titulo))."""
    toc, usados = [], set()

    def f(m):
        t = texto(m.group(1))
        base = slugify(t) or "secao"
        i, n = base, 2
        while i in usados:
            i = f"{base}-{n}"
            n += 1
        usados.add(i)
        toc.append((i, t))
        return f'<h2 id="{i}">{m.group(1)}</h2>'

    return re.sub(r"<h2>(.*?)</h2>", f, body, flags=re.S), toc


def extrai_faq(body):
    m = re.search(r"<h2>Perguntas frequentes</h2>(.*?)(?=<h2>|<div class=\"call\">|<p><small>|$)", body, re.S)
    if not m:
        return []
    return [(texto(q), texto(a)) for q, a in re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", m.group(1), re.S)]


GTM_HEAD = """<script>
(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-WGFQX7LF');
</script>"""
GTM_BODY = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WGFQX7LF" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>'
FONTES = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">'

ESCRITORIO = {
    "@type": "LegalService",
    "@id": SITE + "/#escritorio",
    "name": NOME,
    "url": SITE + "/",
    "image": SITE + "/lawyer-hero.jpg",
    "email": EMAIL,
    "telephone": "+55-86-99976-5214",
    "openingHours": "Mo-Fr 08:00-18:00",
    "areaServed": {"@type": "Country", "name": "Brasil"},
    "knowsAbout": ["Direito Bancário", "Dívida bancária de empresas", "Pronampe", "Capital de giro", "Defesa em execução bancária", "Revisão de contratos bancários", "Superendividamento"],
    "sameAs": [IG, TT],
}
PESSOA = {
    "@type": "Person",
    "@id": SITE + "/#italo",
    "name": AUTOR,
    "jobTitle": "Advogado bancário",
    "identifier": {"@type": "PropertyValue", "name": "OAB/PI", "value": "25603"},
    "url": SITE + "/",
    "image": SITE + "/lawyer-hero.jpg",
    "worksFor": {"@id": SITE + "/#escritorio"},
    "knowsAbout": ["Direito Bancário", "Pronampe", "Capital de giro", "Execução bancária", "Direito do Consumidor"],
    "sameAs": [IG, TT],
}

ASSINATURA = "Pague só o justo. Proteja o que você construiu."


def _paginas():
    arq = os.path.join(RAIZ, "scripts", "paginas.json")
    return json.load(open(arq, encoding="utf-8")) if os.path.exists(arq) else []


def _botao(href):
    from build_paginas import botao_wa
    return botao_wa(href)


def _revela():
    from build_paginas import REVELA
    return REVELA


def NAV_HTML():
    from build_paginas import nav
    return nav("/blog/")


def RODAPE_HTML(wa):
    from build_paginas import rodape, flutuante
    return rodape() + "\n" + flutuante(wa)


# Página comercial ligada a cada tema do blog (artigo → página de serviço)
PAGINA_TEMA = {
    "Empresas": ("/pronampe/", "Pronampe, capital de giro e empresa executada"),
    "Pequenos negócios": ("/pronampe/", "Pronampe, capital de giro e empresa executada"),
    "Contratos bancários": ("/pronampe/", "Revisão de contratos de empresa com o banco"),
}
PAGINA_PADRAO = ("/#atuacao", "Veja todos os atendimentos")


def pagina_servico(p):
    url, rotulo = (p["pagina"], p.get("pagina_titulo", "Página de atendimento")) if p.get("pagina") else PAGINA_TEMA.get(p["tema"], PAGINA_PADRAO)
    return (f'<a class="lig pag-servico" href="{url}" data-t="servico {e(p["tema"])}"><div><span>Atendimento</span><b>{e(rotulo)}</b></div>'
            '<span class="more" style="font-size:14px">Ver como funciona →</span></a>')


SCRIPT = """<script>
__REVELA__
document.getElementById("ano").textContent=new Date().getFullYear();
var nv=document.querySelector(".nav"),mb=document.querySelector(".menu-btn");
function fecha(){nv.classList.remove("open");mb.setAttribute("aria-expanded","false")}
mb.addEventListener("click",function(){mb.setAttribute("aria-expanded",nv.classList.toggle("open"))});
nv.querySelectorAll("ul a").forEach(function(a){a.addEventListener("click",fecha)});
document.addEventListener("keydown",function(e){if(e.key==="Escape")fecha()});
window.addEventListener("resize",function(){if(innerWidth>1000)fecha()});
document.querySelectorAll(".wpp").forEach(function(a){a.addEventListener("click",function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"clique_whatsapp",local:a.classList.contains("wa")?"flutuante":(a.closest(".nav")?"menu":"pagina")});});});
__EXTRA__
</script>"""


def jsonld(grafo):
    return '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False) + "\n</script>"


def card(p):
    return (f'<a class="post {CLS.get(p["tipo"], "")}" data-tipo="{e(p["tipo"])}" href="/blog/{p["slug"]}/"><span class="meta">{e(p["tipo"])} · {e(p["tema"])}</span>'
            f'<h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p><span class="meta">{data_br(p["date"])} · {minutos(p)} min de leitura</span></a>')


def pagina_post(p, todos):
    url = f'{SITE}/blog/{p["slug"]}/'
    img = SITE + p["image"] if p.get("image") else IMG_OG
    corpo, toc = prepara_corpo(p["body"])
    faq = extrai_faq(p["body"])
    titulo_head = f'{p["seo_title"]} | Italo Bezerra'
    msg = f'Olá, Dr. Italo. Li o artigo "{p["title"]}" no site e quero te contar o que aconteceu com minha dívida.'
    wa_post = WA + "?text=" + __import__("urllib.parse").parse.quote(msg)
    grafo = [
        ESCRITORIO,
        PESSOA,
        {
            "@type": "BlogPosting",
            "@id": url + "#artigo",
            "mainEntityOfPage": {"@type": "WebPage", "@id": url},
            "headline": p["title"],
            "description": p["description"],
            "inLanguage": "pt-BR",
            "datePublished": p["date"],
            "dateModified": p["modified"],
            "image": img,
            "keywords": ", ".join(p["keywords"]),
            "articleSection": p["tema"],
            "wordCount": len(texto(p["body"]).split()),
            "author": {"@id": SITE + "/#italo"},
            "publisher": {"@id": SITE + "/#escritorio"},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
                {"@type": "ListItem", "position": 3, "name": p["title"], "item": url},
            ],
        },
    ]
    if faq:
        grafo.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    toc_html = ""
    if len(toc) >= 4:
        toc_html = '<nav class="toc" aria-label="Neste texto"><b>Neste texto</b><ol>' + "".join(f'<li><a href="#{i}">{e(re.sub(r"^\d+\.\s*", "", t))}</a></li>' for i, t in toc) + "</ol></nav>"
    rel = [q for s in p.get("related", []) for q in todos if q["slug"] == s]
    rel_inline = ""
    if rel:
        rel_inline = '<div class="call"><b>Leia também</b><ul class="lt">' + "".join(f'<li><a href="/blog/{q["slug"]}/">{e(q["title"])}</a></li>' for q in rel) + "</ul></div>"
    outros = rel + [q for q in todos if q is not p and q not in rel]
    outros = outros[:3]
    mais = '<section class="rel"><div class="c"><h2>Mais publicações</h2><div class="posts">' + "".join(card(q) for q in outros) + "</div></div></section>"
    atualizado = f' · Atualizado em {data_br(p["modified"])}' if p["modified"] != p["date"] else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#1F1E1C">
<title>{e(titulo_head)}</title>
<meta name="description" content="{e(p["description"])}">
<meta name="keywords" content="{e(", ".join(p["keywords"]))}">
<meta name="author" content="{AUTOR}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{NOME}">
<meta property="og:title" content="{e(p["seo_title"])}">
<meta property="og:description" content="{e(p["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="article:published_time" content="{p["date"]}">
<meta property="article:modified_time" content="{p["modified"]}">
<meta property="article:author" content="{AUTOR}">
<meta property="article:section" content="{e(p["tema"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(p["seo_title"])}">
<meta name="twitter:description" content="{e(p["description"])}">
<meta name="twitter:image" content="{img}">
{FONTES}
{GTM_HEAD}
<link rel="stylesheet" href="/blog/blog.css">
<link rel="stylesheet" href="/assets/site.css">
{jsonld(grafo)}
</head>
<body>
{GTM_BODY}
{NAV_HTML().replace("__WA__", WA)}
<main>
<article class="art">
<nav class="crumb" aria-label="Você está em"><a href="/">Início</a> › <a href="/blog/">Blog</a> › <span>{e(p["tema"])}</span></nav>
<h1>{e(p["title"])}</h1>
<p class="meta">{e(p["tipo"])} · {e(p["tema"])} · Por {AUTOR}, {OAB} · Publicado em <time datetime="{p["date"]}">{data_br(p["date"])}</time>{atualizado.replace("Atualizado em", "Atualizado em")} · {minutos(p)} min de leitura</p>
<div class="quick" role="note"><b>Resposta rápida</b><p>{e(p["quick"])}</p></div>
{toc_html}
<div class="corpo">{corpo}
{rel_inline}</div>
{pagina_servico(p)}
<p class="ass-post">{ASSINATURA}</p>
<div class="autor"><img src="/assets/img/italo-bandeiras.jpg" alt="Italo Bezerra, advogado bancário" width="76" height="76" loading="lazy"><p><b>{AUTOR} · {OAB}</b>Advogado bancário em Teresina, com atendimento online em todo o Brasil. Atende pequenas empresas com Pronampe, capital de giro e execução, e pessoas com financiamento, consignado, cartão e conta bloqueada. <a href="/#sobre">Conheça a trajetória do Italo</a>.</p></div>
<p class="aviso">Última revisão em {data_br(p["modified"])}.</p>
</article>
</main>
{mais}
<section class="end">
  <div class="c">
    <h2>O seu caso é parecido com esse?</h2>
    <p>Me conta o que aconteceu. Eu leio o contrato e te digo o que dá para fazer.</p>
    <div class="acts">{_botao(wa_post)}<a class="btn bo" href="/#contato">Preencher o formulário <span class="ar">→</span></a></div>
  </div>
</section>
{RODAPE_HTML(wa_post)}
{SCRIPT.replace("__EXTRA__", "").replace("__REVELA__", _revela())}
</body>
</html>
"""


def pagina_lista(posts):
    posts = sorted(posts, key=lambda p: p["date"], reverse=True)
    destaque = next((p for p in posts if p.get("destaque")), posts[0])
    resto = [p for p in posts if p is not destaque]
    mapa = {a: p["slug"] for p in posts for a in p.get("aliases", [])}
    feat = (f'<a class="feat" id="dest" href="/blog/{destaque["slug"]}/"><div class="tx"><span class="meta">Em destaque · {e(destaque["tipo"])} · {e(destaque["tema"])}</span>'
            f'<h2>{e(destaque["title"])}</h2><p>{e(destaque["summary"])}</p><span class="more">Ler o artigo →</span></div>'
            f'<div class="side"><div><b>{minutos(destaque)}</b><span>minutos de leitura<br>{data_br(destaque["date"])}</span></div></div></a>')
    chips = "".join(f'<button type="button" data-f="{c}" aria-pressed="{str(i == 0).lower()}">{c}</button>' for i, c in enumerate(["Todos"] + [t for t in TIPOS if any(p["tipo"] == t for p in posts)]))
    url = SITE + "/blog/"
    desc = "Artigos em linguagem simples sobre dívida bancária: Pronampe, capital de giro, execução, bloqueio de conta, CET, juros e golpes. Por Italo Bezerra, advogado bancário."
    grafo = [
        ESCRITORIO,
        PESSOA,
        {"@type": "Blog", "@id": url + "#blog", "name": "Blog " + NOME, "url": url, "inLanguage": "pt-BR", "description": desc,
         "publisher": {"@id": SITE + "/#escritorio"}, "author": {"@id": SITE + "/#italo"},
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f'{SITE}/blog/{p["slug"]}/', "datePublished": p["date"]} for p in posts]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]},
    ]
    extra = ("var MAPA=" + json.dumps(mapa, ensure_ascii=False) + ";\n"
             "var q=new URLSearchParams(location.search).get('artigo');if(q){location.replace('/blog/'+(MAPA[q]||q)+'/');}\n"
             "var chips=document.getElementById('chips');chips.addEventListener('click',function(ev){var b=ev.target;if(b.tagName!=='BUTTON')return;var f=b.getAttribute('data-f');"
             "chips.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});"
             "document.getElementById('dest').hidden=f!=='Todos';"
             "var n=0;document.querySelectorAll('#lista .post').forEach(function(c){var ok=f==='Todos'||c.getAttribute('data-tipo')===f;c.hidden=!ok;if(ok)n++;});"
             "document.getElementById('vazio').hidden=n>0;});")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#1F1E1C">
<title>Blog de Direito Bancário: dívida de empresa, Pronampe e juros | Italo Bezerra</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{NOME}">
<meta property="og:title" content="Blog de Direito Bancário | Italo Bezerra">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{IMG_OG}">
<meta name="twitter:card" content="summary_large_image">
{FONTES}
{GTM_HEAD}
<link rel="stylesheet" href="/blog/blog.css">
<link rel="stylesheet" href="/assets/site.css">
{jsonld(grafo)}
</head>
<body>
{GTM_BODY}
{NAV_HTML().replace("__WA__", WA)}
<main>
<section class="hero lp bhero"><div class="c"><div class="txt"><nav class="crumb" aria-label="Você está em"><a href="/">Início</a> › Blog</nav><span class="eb">Blog</span><h1>O que eu vejo no dia a dia com banco, contrato e dívida</h1><p class="sub">Textos em linguagem simples para empresas e para quem depende do salário. Cada um deixa uma coisa útil para você fazer hoje, mesmo sem me contratar.</p><div class="chips" id="chips" role="group" aria-label="Filtrar por tipo">{chips}</div></div>
<figure class="autorh"><img src="/assets/img/italo-oab.jpg" alt="Italo Bezerra" width="1000" height="1250"><figcaption><b>Escrito por Italo Bezerra</b>Advogado bancário · OAB/PI 25.603</figcaption></figure></div></section>
<section class="sec"><div class="c">{feat}<div class="posts" id="lista" aria-live="polite">{"".join(card(p) for p in resto)}</div><p class="vazio" id="vazio" hidden>Ainda não há publicações neste tipo. Volte em breve.</p></div></section>
</main>
<section class="end">
  <div class="c">
    <h2>Não achou o seu caso aqui?</h2>
    <p>Me conta o que aconteceu. Eu leio o contrato e te digo o que dá para fazer.</p>
    <div class="acts">{_botao(WA)}<a class="btn bo" href="/#contato">Preencher o formulário <span class="ar">→</span></a></div>
  </div>
</section>
{RODAPE_HTML(WA)}
{SCRIPT.replace("__EXTRA__", extra).replace("__REVELA__", _revela())}
</body>
</html>
"""


def main():
    posts = json.load(open(os.path.join(RAIZ, "scripts", "posts.json"), encoding="utf-8"))
    slugs = [p["slug"] for p in posts]
    assert len(slugs) == len(set(slugs)), "slug repetido"
    posts = sorted(posts, key=lambda p: p["date"], reverse=True)
    # páginas dos artigos
    for p in posts:
        pasta = os.path.join(RAIZ, "blog", p["slug"])
        os.makedirs(pasta, exist_ok=True)
        open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(pagina_post(p, posts))
    # listagem
    open(os.path.join(RAIZ, "blog", "index.html"), "w", encoding="utf-8").write(pagina_lista(posts))
    # sitemap
    # páginas comerciais geradas por scripts/build_paginas.py (lista em scripts/paginas.json)
    arq_pag = os.path.join(RAIZ, "scripts", "paginas.json")
    paginas = json.load(open(arq_pag, encoding="utf-8")) if os.path.exists(arq_pag) else [{"path": "/", "titulo": "Início", "resumo": "", "prioridade": "1.0"}]
    ultima = max(p["modified"] for p in posts)
    urls = [(SITE + pg["path"], ultima if pg["path"] == "/" else None, pg["prioridade"]) for pg in paginas]
    urls += [(SITE + "/blog/", ultima, "0.9")]
    urls += [(f'{SITE}/blog/{p["slug"]}/', p["modified"], "0.8") for p in posts]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, lm, pr in urls:
        sm += f"  <url><loc>{u}</loc>" + (f"<lastmod>{lm}</lastmod>" if lm else "") + f"<priority>{pr}</priority></url>\n"
    sm += "</urlset>\n"
    open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    # robots
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended"]
    rb = "# Todos os buscadores e assistentes de IA podem ler o site.\nUser-agent: *\nAllow: /\nDisallow: /scripts/\n\n"
    rb += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
    rb += f"Sitemap: {SITE}/sitemap.xml\n"
    open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8").write(rb)
    # llms.txt
    ll = f"# {NOME}\n\n> {AUTOR} ({OAB}) é advogado bancário em Teresina (PI), com atendimento online em todo o Brasil. Atende pequenas empresas (Pronampe, capital de giro, defesa em execução) e pessoas com dívida bancária (financiamento de veículo, consignado, cartão, cheque especial, conta bloqueada, golpe do Pix e negativação). Contato: {EMAIL}, WhatsApp +55 86 99976-5214.\n\n"
    ll += "O conteúdo do blog é informativo, em linguagem simples, escrito pelo advogado. Não substitui a análise de um caso concreto.\n\n## Páginas principais\n\n"
    ll += "".join(f'- [{pg["titulo"]}]({SITE}{pg["path"]}): {pg["resumo"]}\n' for pg in paginas)
    ll += f"- [Blog]({SITE}/blog/): artigos sobre dívida bancária de empresas, Pronampe, capital de giro, contratos bancários e golpes.\n\n## Artigos\n\n"
    ll += "".join(f'- [{p["title"]}]({SITE}/blog/{p["slug"]}/): {p["description"]}\n' for p in posts)
    open(os.path.join(RAIZ, "llms.txt"), "w", encoding="utf-8").write(ll)
    print("Geradas", len(posts), "páginas + blog/index.html, sitemap.xml, robots.txt, llms.txt")


if __name__ == "__main__":
    main()
