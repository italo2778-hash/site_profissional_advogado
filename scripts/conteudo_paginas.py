"""Conteúdo das páginas comerciais do site (redesenho de dez/2026).

Regras que valem para todo texto daqui (OAB e posicionamento):
- sem promessa de resultado, desconto, redução ou prazo;
- sem honorários, valor de consulta, "consulta grátis" ou "sem custo";
- sem caso inventado, depoimento ou número sem fonte e data;
- sem orientação para esconder bens ou para parar de pagar como regra.
Marcadores: __WA__ (link do WhatsApp da página), __FAQ__ (perguntas da página), __CF__ ([CONFERIR]).
"""

# Artigos do blog ligados às páginas comerciais (página ↔ artigo)
ART_PRONAMPE = "/blog/pronampe-atrasado-o-que-conferir-antes-de-renegociar/"
ART_GIRO = "/blog/capital-de-giro-renovado-quanto-a-empresa-ja-pagou/"
ART_METODO = "/blog/metodo-3-tempos-organizar-dividas-da-empresa-com-banco/"
ART_PROGRAMAS = "/blog/renegociar-dividas-mei-pequena-empresa-desenrola-pronampe-procred/"
ART_CONTRATO = "/blog/analise-de-contrato-bancario-e-laudo-tecnico-como-funciona/"
ART_CET = "/blog/o-que-e-cet-custo-efetivo-total-financiamento/"
ART_BLOQUEIO = "/blog/bloqueio-de-conta-salario-e-valores-o-que-fazer/"


def ligacao(rotulo, titulo, href, tema):
    return (f'<a class="lig" href="{href}" data-t="{tema}"><div><span>{rotulo}</span><b>{titulo}</b></div>'
            f'<span class="more" style="text-transform:none;letter-spacing:0;font-size:14px">Ler agora →</span></a>')


def tempos(passado, presente, futuro):
    def li(n, nome, q, itens):
        return (f'<li><span class="n">{n}</span><h3>{nome}</h3><p class="q">{q}</p><ul>'
                + "".join(f"<li>{i}</li>" for i in itens) + "</ul></li>")
    return ('<ol class="tempos">' + li("1º tempo", "Passado", passado[0], passado[1]) + li("2º tempo", "Presente", presente[0], presente[1])
            + li("3º tempo", "Futuro", futuro[0], futuro[1]) + "</ol>")


def hero(eb, h1, sub, cena, crumb=None, secundario=None):
    cr = f'<nav class="crumb" aria-label="Você está em"><a href="/">Início</a> › {crumb}</nav>' if crumb else ""
    sec = f'<a class="btn bo" href="{secundario[0]}">{secundario[1]}</a>' if secundario else ""
    cena_html = "".join(f"<p>{c}</p>" for c in cena)
    return f"""<section class="hero">
  <div class="c">
    <div>{cr}<span class="eb">{eb}</span>
      <h1>{h1}</h1>
      <p class="sub">{sub}</p>
      <div class="acts"><a class="btn bp wpp" href="__WA__" target="_blank" rel="noopener noreferrer">Me conta o que aconteceu</a>{sec}</div>
    </div>
    <aside class="cena" aria-label="Situação comum"><b>Talvez seja assim com você</b>{cena_html}</aside>
  </div>
</section>"""


def secao(id_, titulo, lead, conteudo, alt=False, cls=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<section class="sec{" alt" if alt else ""} {cls}" id="{id_}"><div class="c"><h2>{titulo}</h2>{lead_html}{conteudo}</div></section>'


def checklist(titulo, itens, texto=""):
    t = f"<p>{texto}</p>" if texto else ""
    return f'<div class="box ok"><h3>{titulo}</h3>{t}<ul class="chk">' + "".join(f"<li>{i}</li>" for i in itens) + "</ul></div>"


def cenarios(lista):
    return '<div class="cen">' + "".join(f"<div><b>{t}</b><p>{d}</p></div>" for t, d in lista) + "</div>"


ATENDIMENTO = """<ol class="steps">
<li><h3>Você me conta o que aconteceu</h3><p>Pelo WhatsApp, do seu jeito. Qual banco, qual dívida e o que está preocupando hoje. Sem compromisso de contratar.</p></li>
<li><h3>Eu analiso contrato e extrato</h3><p>O que foi assinado, o que o banco já cobrou e o que dá para defender. Nenhuma proposta antes dessa análise.</p></li>
<li><h3>Você recebe um plano em 3 tempos</h3><p>Passado, presente e futuro, com os cenários e os riscos ditos com clareza, para você decidir com documento na mesa.</p></li>
</ol>"""


def paginas(conferir):
    CF = conferir()

    # ------------------------------------------------------------------ HOME
    home_faq = [
        ("O Pronampe da minha empresa atrasou. Por onde eu começo?",
         f"<p>Comece pelos papéis: o contrato (a cédula de crédito), o extrato do empréstimo desde a contratação e qualquer aviso que o banco mandou. Anote também a data em que o Pronampe foi contratado, porque as regras do programa mudaram ao longo dos anos e o que vale para o seu contrato depende dessa data.</p><p>Com isso em mãos, dá para saber quanto já foi pago, quanto falta e o que o banco está propondo. Leia também: <a href=\"{ART_PRONAMPE}\">Pronampe atrasado: o que conferir antes de renegociar</a>.</p>"),
        ("Vale a pena aceitar a primeira proposta de renegociação do banco?",
         "<p>Antes de aceitar, peça a proposta por escrito e confira o valor total que será pago, o número de parcelas, a taxa de juros, o custo efetivo total (CET) e se ela pede garantia nova ou aval de alguém. Alongar o prazo alivia a parcela, mas pode aumentar bastante o total. Aceitar no susto, para o telefone parar de tocar, costuma sair caro.</p>"),
        ("O que eu junto antes de renegociar: contrato, extrato, garantia?",
         f"<ul><li>Contrato ou cédula de cada dívida, inclusive das renegociações anteriores.</li><li>Extrato do empréstimo e da conta da empresa.</li><li>Documento de qualquer garantia: aval, imóvel, veículo, aplicação.</li><li>Notificações, e-mails e mensagens do banco.</li><li>Uma visão simples do caixa: o que entra e o que sai no mês.</li></ul><p>Se faltar algum papel, peça cópia ao banco, por escrito.</p>"),
        ("Sou avalista da dívida da empresa. Isso muda o meu risco?",
         "<p>Muda. Quem assina como avalista responde pela dívida junto com a empresa, e o banco pode cobrar o avalista diretamente, inclusive na Justiça. Por isso o aval precisa entrar no plano desde o início: ele define o que está em risco além do caixa da empresa.</p>"),
        ("O banco pode bloquear a conta da empresa?",
         "<p>Quando a dívida vira processo de execução, o banco pode pedir ao juiz o bloqueio de valores nas contas da empresa e dos sócios que assinaram como avalistas. Se houver suspeita de fraude, o banco também pode pedir a desconsideração da personalidade jurídica, para alcançar o patrimônio dos sócios. Além disso, alguns contratos trazem cláusulas que permitem ao próprio banco debitar valores da conta da empresa. Entender o contrato e o ponto em que a cobrança está é o que permite agir antes.</p>"),
        ("Negociar significa parar de pagar?",
         "<p>Não existe uma regra geral. Parar de pagar tem consequências: juros de atraso, negativação, execução e bloqueio. Qualquer decisão sobre o que pagar primeiro é individual, tomada no atendimento, com o contrato e o caixa da empresa na mesa.</p>"),
        ("Você atende online? Como funciona o primeiro contato?",
         "<p>Sim. Atendo em Teresina e online em todo o Brasil. O primeiro contato é pelo WhatsApp: você me conta o que aconteceu, eu indico os documentos e, antes de qualquer proposta de trabalho, analiso seu contrato e seu extrato.</p>"),
    ]
    home = hero(
        "Advogado bancário para empresas · Teresina e online em todo o Brasil",
        "Proteja o que você construiu, pagando só o justo",
        "Para empresas com Pronampe, capital de giro e outras dívidas com banco pesando no caixa. Antes de qualquer proposta, analiso seu contrato e seu extrato, em linguagem simples e sem promessa de resultado.",
        ["A parcela do Pronampe vence no mesmo dia da folha.", "O capital de giro já foi renovado três vezes e o saldo não baixa.", "E o gerente liga oferecendo mais um."],
        secundario=("#metodo", "Conheça o método em 3 tempos"),
    )
    situacoes = '<div class="g3">' + "".join(f'<div class="sit"><b>{t}</b>{d}</div>' for t, d in [
        ("Pronampe atrasado", "A parcela que ajudou a empresa lá atrás hoje disputa espaço com a folha."),
        ("Capital de giro renovado várias vezes", "Cada renovação quita a anterior, e o total devido continua do mesmo tamanho."),
        ("Cheque especial e cartão da empresa", "O limite virou parte do caixa e os juros comem a margem do mês."),
        ("Aval do sócio", "Você assinou junto e agora a dívida da empresa também é sua."),
        ("Cobrança apertando", "Ligações, negativação do CNPJ, notificação. O próximo passo do banco pode ser a Justiça."),
        ("Execução ou bloqueio", "O processo já começou e a conta da empresa está em risco."),
    ]) + "</div>"
    metodo_home = tempos(
        ("O que eu assinei e o que o banco já cobrou?", ["Cada contrato, taxa e custo total", "Garantias e aval", "Renegociações anteriores"]),
        ("O que está em risco agora e o que o caixa aguenta?", ["Atrasos e fase da cobrança", "Conta, folha, bens e veículo", "Entradas e saídas reais do mês"]),
        ("Qual a ordem certa dos próximos passos?", ["Cenários lado a lado", "Qual dívida enfrentar primeiro", "Proteção lícita do que você construiu"]),
    ) + '<div class="acts"><a class="btn bg" href="/metodo-3-tempos/" data-t="metodo">Entenda o método completo</a></div>'
    servicos = '<div class="g4">' + "".join(
        f'<a class="card" href="{h}" data-t="{t}"><h3>{n}</h3><p>{d}</p><span class="more">Saiba mais →</span></a>' for n, d, h, t in [
            ("Pronampe", "Parcela atrasada, proposta de renegociação, aval e garantia do programa.", "/pronampe/", "pronampe"),
            ("Capital de giro", "Renovações sucessivas, juros, tarifas e o custo total de cada contrato.", "/capital-de-giro/", "capital de giro"),
            ("Defesa em execução bancária", "Cobrança que virou processo, risco para conta, bens e operação.", "/defesa-execucao-bancaria/", "execução"),
            ("Plano em 3 tempos", "Negociação e gestão do passivo, revisão de contratos e proteção patrimonial.", "/metodo-3-tempos/", "metodo"),
        ]) + "</div>"
    sobre = f"""<section class="sec alt" id="sobre"><div class="c about">
<img src="/lawyer-hero.jpg" alt="Italo Bezerra, advogado bancário" width="800" height="1000" loading="lazy" decoding="async">
<div><span class="eb">Quem vai cuidar do seu caso</span><h2>Italo Bezerra, advogado bancário</h2>
<p class="lead" style="margin-bottom:0">Trabalho com dívida bancária de empresas e de quem depende do salário. Explico o contrato em linguagem simples, sem culpar ninguém pela dívida, e conduzo a conversa com o banco com documento na mesa.</p>
<ul class="fatos">
<li>OAB/PI 25.603. Escritório próprio em Teresina desde setembro de 2026, com atendimento online em todo o Brasil.</li>
<li>Formado pela Faculdade iCEV (2024). Pós-graduação em Direito do Consumidor concluída em janeiro de 2026; pós-graduação em Direito Imobiliário em curso.</li>
<li>Membro da Comissão de Defesa do Consumidor da OAB/PI. Mediou o OABCast sobre superendividamento.</li>
<li>Estágio de pós-graduação no Ministério Público do Piauí (junho a setembro de 2026).</li>
<li>Participações na TV Assembleia, na TV Clube e no <a href="/blog/entrevista-bom-dia-news-emprestar-o-nome/">Bom Dia News</a>.</li>
</ul></div></div></section>"""
    contato = """<section class="sec" id="contato"><div class="c ct">
<div><h2>Me conta o que aconteceu</h2><p class="lead" style="margin-bottom:0">Escreva do seu jeito. A conversa é sigilosa e não pedimos senha, código ou acesso ao banco.</p>
<ul class="info"><li><b>WhatsApp</b><a class="wpp" href="__WA__" target="_blank" rel="noopener noreferrer">(86) 99976-5214</a></li><li><b>Horário</b>Segunda a sexta, das 8h às 18h</li><li><b>Onde</b>Teresina (PI) e online em todo o Brasil</li></ul></div>
<form id="contatoForm"><h3>Enviar pelo WhatsApp</h3>
<div class="f"><label for="nome">Seu nome</label><input id="nome" name="nome" autocomplete="name" required></div>
<div class="f"><label for="assunto">Qual é a dívida?</label><select id="assunto" name="assunto" required><option value="">Selecione</option>
<option>Pronampe</option><option>Capital de giro</option><option>Cheque especial ou cartão da empresa</option><option>Execução ou bloqueio da empresa</option><option>Conta ou salário bloqueado</option><option>Carro ou busca e apreensão</option><option>Outra dívida com banco</option></select></div>
<div class="f"><label for="msg">Conte brevemente o que aconteceu</label><textarea id="msg" name="msg"></textarea></div>
<button class="btn bp" type="submit">Abrir o WhatsApp com a mensagem</button>
<p class="note">O WhatsApp abre com a sua mensagem. Seus dados são usados só para o atendimento jurídico.</p></form>
</div></section>"""
    blog = '<div class="g3">' + "".join(
        f'<a class="card" href="{h}" data-t="blog"><h3>{n}</h3><p>{d}</p><span class="more">Ler →</span></a>' for n, d, h in [
            ("Pronampe atrasado: o que conferir antes de renegociar", "Data da contratação, taxa, saldo, garantia e o que olhar na proposta do banco.", ART_PRONAMPE),
            ("Capital de giro renovado: quanto a empresa já pagou?", "Como levantar o custo real de cada renovação antes de assinar a próxima.", ART_GIRO),
            ("Dívidas do MEI e da pequena empresa: os programas que podem ajudar", "Desenrola MEI, Pronampe e ProCred 360: quem pode e onde pedir.", ART_PROGRAMAS),
        ]) + '</div><div class="acts"><a class="btn bg" href="/blog/">Ver todos os artigos</a></div>'
    p_home = {
        "path": "/", "menu": "Início", "origem": "home", "prioridade": "1.0",
        "title": "Advogado bancário para empresas: Pronampe e capital de giro | Italo Bezerra",
        "og_title": "Italo Bezerra, advogado bancário para empresas",
        "description": "Dívida da empresa com o banco, Pronampe atrasado ou capital de giro pesando no caixa? Análise de contrato e extrato antes de qualquer proposta. Online em todo o Brasil.",
        "servico": "Advocacia bancária para empresas",
        "faq": home_faq,
        "corpo": home
        + secao("situacoes", "Situações em que a empresa se reconhece", "Se uma delas é a sua, o primeiro passo é entender o que foi assinado, antes de assinar mais alguma coisa.", situacoes)
        + secao("metodo", "Método em 3 tempos", "Você recebe um plano: o que já foi cobrado, o que fazer agora e como proteger o que você construiu.", metodo_home, alt=True)
        + secao("servicos", "Como posso ajudar sua empresa", "Negociação e gestão do passivo, defesa contra cobranças e execuções, revisão de contratos e juros, planejamento financeiro e proteção patrimonial.", servicos
                + '<p class="fonte">Também atendo pessoa física em <a href="/conta-bloqueada-servidor/" style="text-decoration:underline">conta bloqueada de servidor</a>, <a href="/busca-e-apreensao/" style="text-decoration:underline">busca e apreensão de veículo</a> e outras dívidas bancárias.</p>')
        + secao("atendimento", "Como funciona o atendimento", "Três passos, nesta ordem.", ATENDIMENTO, alt=True)
        + sobre
        + secao("duvidas", "Perguntas frequentes", "", "__FAQ__")
        + secao("blog", "Para ler antes de falar com o banco", "", blog, alt=True)
        + contato,
    }

    # ------------------------------------------------------------- PRONAMPE
    pron_faq = [
        ("Quais são as regras do Pronampe hoje?",
         "<p>Pela Lei 13.999/2020, com as mudanças posteriores, o Pronampe é uma linha para microempresas e empresas de pequeno porte, com juros de no máximo a Selic mais 6% ao ano, prazo total de até 72 meses e carência de até 12 meses, e valor de até 30% da receita bruta do ano anterior, com limite de R$ 250 mil por empresa. O contrato do seu Pronampe pode ter condições diferentes conforme a data em que foi assinado.</p><p class=\"fonte\">Fonte: Lei 13.999/2020, arts. 2º e 3º, texto compilado no Planalto, consultado em 18/12/2026.</p>"),
        ("Posso renegociar um Pronampe atrasado?",
         f"<p>O banco pode propor renegociação, e cada instituição tem sua política. Entre maio e agosto de 2026 uma medida provisória (MP 1.355/2026) abriu condições especiais, mas ela perdeu a validade em 31/08/2026, e o programa voltou às regras de antes: prazo total de até 72 meses e carência de até 12 meses. Quem renegociou nesse período mantém o que contratou. Até 18/12/2026 não houve regra nova de renegociação. Peça ao banco a proposta por escrito.</p>"),
        ("O que acontece se eu não pagar o Pronampe?",
         "<p>O banco segue a cobrança como em qualquer empréstimo: juros de atraso, negativação e, depois, cobrança na Justiça. O Pronampe tem garantia de um fundo público (FGO), mas essa garantia protege o banco: quando o fundo paga o banco, a dívida da empresa continua existindo e segue sendo cobrada.</p>"),
        ("Meu Pronampe tem aval. Quem responde?",
         "<p>A lei do Pronampe só permite ao banco exigir a garantia pessoal do proponente, no valor do empréstimo mais os encargos. Se você deu essa garantia, responde junto com a empresa. Confira no contrato quem assinou e em que condição.</p>"),
    ]
    pronampe = (hero(
        "Pronampe · Empresas", "Pronampe atrasado: entenda o contrato antes de aceitar a próxima proposta",
        "Microempresas e empresas de pequeno porte com parcela do Pronampe pesando no caixa. Analiso o contrato, o extrato e a proposta do banco antes de você decidir.",
        ["O Pronampe veio numa hora difícil e ajudou a empresa a seguir.", "Agora a parcela disputa espaço com a folha e com o fornecedor.", "O banco liga com uma proposta para assinar hoje."],
        crumb="Pronampe", secundario=(ART_PRONAMPE, "Ler o artigo sobre Pronampe atrasado"))
        + secao("o-que-e", "O que o Pronampe tem de diferente", "É crédito com regra própria em lei. Por isso, o primeiro passo é saber quais regras valem para o seu contrato.",
                '<div class="g3">'
                + '<div class="card"><h3>Juros com teto em lei</h3><p>No máximo a Selic mais 6% ao ano. Quando a Selic sobe, a parcela pode subir junto.</p></div>'
                + '<div class="card"><h3>Prazo, carência e valor</h3><p>Prazo total de até 72 meses, carência de até 12 meses e até 30% da receita bruta do ano anterior, com limite de R$ 250 mil por empresa.</p></div>'
                + '<div class="card"><h3>Garantia do fundo</h3><p>O FGO garante o banco. Se ele paga o banco, a dívida da empresa continua sendo cobrada.</p></div>'
                + '</div><p class="fonte">Fonte: Lei 13.999/2020, arts. 2º, 3º, 4º e 6º (texto compilado no Planalto), e regras do programa, consultadas em 18/12/2026. Regras de contratos antigos podem ser diferentes.</p>')
        + secao("tempos", "Seu Pronampe em 3 tempos", "", tempos(
            ("O que foi assinado?", ["Data de contratação e regras daquela época", "Taxa, prazo, carência e CET", "Garantia pessoal e quem assinou"]),
            ("Onde a cobrança está?", ["Parcelas em atraso e há quanto tempo", "Negativação, notificação ou processo", "Quanto o caixa aguenta de verdade"]),
            ("Qual a ordem certa?", ["Comparar a proposta com o contrato atual", "Decidir o que enfrentar primeiro", "Proteger a operação e o patrimônio"]),
        ), alt=True)
        + secao("juntar", "O que juntar antes de falar com o banco", "",
                checklist("Separe estes documentos", ["Cédula de crédito do Pronampe e de cada renegociação", "Extrato do empréstimo desde a contratação", "Extrato da conta da empresa dos últimos meses", "Notificações, e-mails e mensagens do banco", "Faturamento do último ano"])
                + '<div style="height:16px"></div>'
                + cenarios([("Renegociar já", "Faz sentido quando a proposta cabe no caixa e o total não explode. Precisa estar por escrito."),
                            ("Negociar com estratégia", "Organizar caixa e reserva antes de propor, para não assinar no susto."),
                            ("Defender a cobrança", "Quando a dívida já virou processo ou há bloqueio, a defesa entra no plano."),
                            ("Não contratar agora", "Às vezes a melhor decisão é não assumir uma dívida nova até ter os números.")])
                + '<p class="fonte">Cenários possíveis, nunca promessa. Qual faz sentido depende do contrato e do caixa da sua empresa.</p>')
        + secao("ler", "Leia antes de decidir", "", ligacao("Artigo", "Pronampe atrasado: o que conferir antes de renegociar", ART_PRONAMPE, "artigo pronampe")
                + '<div style="height:12px"></div>' + ligacao("Artigo", "Dívidas do MEI e da pequena empresa: os programas que podem ajudar", ART_PROGRAMAS, "artigo programas"), alt=True)
        + secao("duvidas", "Perguntas sobre Pronampe", "", "__FAQ__"))
    p_pron = {
        "path": "/pronampe/", "menu": "Pronampe", "grupo": "empresa", "origem": "página Pronampe", "prioridade": "0.9",
        "title": "Pronampe atrasado: advogado para renegociar a dívida da empresa | Italo Bezerra",
        "og_title": "Pronampe atrasado: entenda o contrato antes de renegociar",
        "description": "Parcela do Pronampe atrasada ou proposta do banco para assinar? Entenda as regras do seu contrato, o que juntar e os cenários. Análise de contrato e extrato antes de qualquer proposta.",
        "servico": "Renegociação e defesa em dívida do Pronampe", "faq": pron_faq, "corpo": pronampe,
        "fecho_titulo": "Seu Pronampe está pesando no caixa?",
    }

    # ------------------------------------------------------- CAPITAL DE GIRO
    giro_faq = [
        ("O que é renovar o capital de giro?",
         "<p>É quando o banco libera um novo empréstimo que quita o anterior, às vezes com um pequeno valor a mais na conta. A parcela pode até cair, mas o prazo recomeça, entram novos juros, tarifas e IOF, e o total devido tende a crescer.</p>"),
        ("Como sei quanto a empresa já pagou de juros?",
         f"<p>Juntando cada contrato e o extrato de cada um. Com eles dá para montar a linha do tempo: valor recebido, parcelas pagas, quanto foi quitado em cada renovação e quanto entrou de fato no caixa. Leia o passo a passo em <a href=\"{ART_GIRO}\">Capital de giro renovado: quanto a empresa já pagou</a>.</p>"),
        ("Dá para revisar os juros do capital de giro?",
         f"<p>Depende do contrato. A revisão olha se a taxa cobrada é a que foi contratada, se há cobrança de tarifas e seguros sem previsão e como os juros foram calculados. Empresa nem sempre tem as mesmas proteções do consumidor, e a análise é caso a caso. Veja como funciona a <a href=\"{ART_CONTRATO}\">análise de contrato bancário</a>.</p>"),
        ("O sócio responde pela dívida de capital de giro?",
         "<p>Se assinou como avalista ou deu garantia pessoal, sim. No MEI, o patrimônio da pessoa e o da empresa se confundem, então a dívida do CNPJ pode alcançar a pessoa.</p>"),
    ]
    giro = (hero(
        "Capital de giro · Empresas", "Capital de giro renovado de novo e o saldo não baixa?",
        "Antes de assinar a próxima renovação, descubra quanto a empresa já pagou e quanto ainda deve de verdade. Analiso cada contrato e o extrato em linguagem simples.",
        ["Faltou caixa para o fornecedor e o banco ofereceu giro.", "Depois veio o limite, o cartão da empresa e mais uma renovação.", "A parcela cabe no mês, mas a dívida não diminui."],
        crumb="Capital de giro", secundario=(ART_GIRO, "Ler o artigo sobre capital de giro"))
        + secao("ciclo", "O ciclo que trava o caixa", "É comum, e não é culpa de quem precisou de crédito para manter a empresa aberta.",
                '<ol class="steps"><li><h3>Giro</h3><p>Um empréstimo para cobrir o mês difícil.</p></li><li><h3>Limite e cartão</h3><p>O cheque especial e o cartão da empresa viram parte do caixa.</p></li><li><h3>Renovação</h3><p>Um novo contrato quita o anterior, e o prazo e os custos recomeçam.</p></li></ol>')
        + secao("tempos", "Seu capital de giro em 3 tempos", "", tempos(
            ("Quanto já foi pago?", ["Cada contrato e cada renovação", "Taxa, tarifas, seguros e IOF", "Quanto entrou de fato no caixa"]),
            ("O que está em risco?", ["Fase da cobrança e atrasos", "Aval do sócio e garantias", "Folha, fornecedor e conta da empresa"]),
            ("Qual a ordem certa?", ["Parar de renovar no susto", "Ordem de negociação entre as dívidas", "Reserva e continuidade da operação"]),
        ), alt=True)
        + secao("juntar", "O que juntar hoje", "",
                checklist("Antes da próxima renovação", ["Todos os contratos de capital de giro, inclusive os já quitados por renovação", "Extratos da conta da empresa nos meses de cada contrato", "Contratos de cheque especial e cartão PJ", "Documento de qualquer garantia ou aval", "Proposta atual do banco, por escrito"], "Com esses papéis, dá para montar a linha do tempo da dívida.")
                + '<p class="fonte">Para empresas com dívida bancária mais alta, a partir de R$ 50 mil, o plano em 3 tempos costuma fazer mais diferença, porque há mais contratos e garantias em jogo.</p>')
        + secao("ler", "Leia antes de decidir", "", ligacao("Artigo", "Capital de giro renovado: quanto a empresa já pagou?", ART_GIRO, "artigo capital de giro")
                + '<div style="height:12px"></div>' + ligacao("Artigo", "O que é CET (Custo Efetivo Total)", ART_CET, "artigo cet"), alt=True)
        + secao("duvidas", "Perguntas sobre capital de giro", "", "__FAQ__"))
    p_giro = {
        "path": "/capital-de-giro/", "menu": "Capital de giro", "grupo": "empresa", "origem": "página capital de giro", "prioridade": "0.9",
        "title": "Dívida de capital de giro com o banco: advogado para empresas | Italo Bezerra",
        "og_title": "Capital de giro renovado e o saldo não baixa?",
        "description": "Capital de giro renovado várias vezes e a dívida não diminui? Descubra quanto a empresa já pagou antes de assinar de novo. Advogado bancário, online em todo o Brasil.",
        "servico": "Revisão e renegociação de capital de giro", "faq": giro_faq, "corpo": giro,
        "fecho_titulo": "Antes de renovar, me conta o que aconteceu",
    }

    # ------------------------------------------------------------- EXECUÇÃO
    exec_faq = [
        ("Recebi uma execução do banco. O que acontece agora?",
         "<p>Na execução, o banco pede que o juiz mande a empresa pagar com base no contrato, que a lei trata como título executivo. Depois da citação, a lei abre prazo para pagar e prazo para apresentar defesa (os embargos à execução, em regra 15 dias contados da juntada do mandado de citação, art. 915 do CPC). Se não houver pagamento, o banco pode pedir bloqueio de valores e penhora de bens. Junte a citação e o contrato e procure orientação logo.</p>"),
        ("A empresa pode continuar funcionando durante a defesa?",
         "<p>Pode, e manter a operação é parte do plano. A defesa e a negociação são pensadas para proteger o caixa, a folha e os bens que fazem a empresa funcionar, dentro do que a lei permite. Como isso se aplica depende do processo e do contrato.</p>"),
        ("O banco pode cobrar o avalista no mesmo processo?",
         "<p>Pode. Quem assinou como avalista costuma ser incluído na execução junto com a empresa, e os bens e contas dele também ficam sujeitos à cobrança.</p>"),
    ]
    execucao = (hero(
        "Defesa em execução bancária · Empresas", "A cobrança virou processo. Sua empresa precisa de um plano agora.",
        "Empresa executada pelo banco, com risco para a conta, os bens e a continuidade da operação. Analiso o processo e o contrato e organizo a defesa e a negociação.",
        ["Chegou a citação do processo.", "A conta da empresa pode ser bloqueada a qualquer momento.", "E a folha vence na semana que vem."],
        crumb="Defesa em execução bancária", secundario=("#juntar", "Ver o que juntar"))
        + secao("risco", "O que está em risco numa execução", "Saber onde o processo está muda a ordem do que fazer.",
                '<div class="g3"><div class="card"><h3>Conta da empresa</h3><p>O juiz pode mandar bloquear valores nas contas da empresa e dos avalistas.</p></div>'
                '<div class="card"><h3>Bens e garantias</h3><p>Veículos, equipamentos, imóveis e aplicações podem ser penhorados.</p></div>'
                '<div class="card"><h3>Operação</h3><p>Caixa travado atrasa folha e fornecedor. A defesa precisa olhar para isso também.</p></div></div>')
        + secao("tempos", "A execução em 3 tempos", "", tempos(
            ("O que o banco está cobrando?", ["Contrato e valor de origem", "Como o saldo cobrado foi calculado", "Quem assinou como avalista"]),
            ("Em que fase o processo está?", ["Citação e prazos da defesa", "Bloqueios e penhoras pedidos", "Caixa e bens essenciais da empresa"]),
            ("Qual a ordem certa?", ["Defesa no processo quando houver fundamento", "Negociação com estratégia", "Proteção lícita da operação e do patrimônio"]),
        ), alt=True)
        + secao("juntar", "O que juntar", "",
                checklist("Separe estes documentos", ["A citação ou o número do processo", "O contrato que está sendo cobrado e as renegociações", "Extratos do empréstimo e da conta da empresa", "Notificações e propostas do banco", "Lista dos bens e contas da empresa e dos avalistas"])
                + '<div style="height:16px"></div><div class="box al"><h3>Proteção patrimonial é lícita e documentada</h3><p>Não oriento esconder bens nem transferir patrimônio para fugir da cobrança: isso pode ser fraude e piorar a situação. O plano protege o que a lei permite proteger, com tudo registrado.</p></div>')
        + secao("ler", "Leia também", "", ligacao("Artigo", "Bloqueio de conta e de valores: o que fazer", ART_BLOQUEIO, "artigo bloqueio")
                + '<div style="height:12px"></div>' + ligacao("Artigo", "Análise de contrato bancário: como funciona", ART_CONTRATO, "artigo contrato"), alt=True)
        + secao("duvidas", "Perguntas sobre execução", "", "__FAQ__"))
    p_exec = {
        "path": "/defesa-execucao-bancaria/", "menu": "Defesa em execução bancária", "grupo": "empresa", "origem": "página execução", "prioridade": "0.9",
        "title": "Defesa em execução bancária para empresas | Italo Bezerra, advogado",
        "og_title": "Empresa executada pelo banco: o que fazer agora",
        "description": "Empresa executada pelo banco, com risco de bloqueio da conta e penhora de bens? Entenda o processo, o que juntar e como organizar defesa e negociação.",
        "servico": "Defesa em execução bancária", "faq": exec_faq, "corpo": execucao,
        "fecho_titulo": "Recebeu uma execução? Me conta o que aconteceu",
    }

    # -------------------------------------------------------------- MÉTODO
    metodo_faq = [
        ("Para quem é o método em 3 tempos?",
         "<p>Para empresas com dívida bancária, como Pronampe, capital de giro, cheque especial e cartão da empresa, e também para pessoa física com salário ou bens em risco. Ele faz mais diferença quando há vários contratos, garantias e uma cobrança avançando.</p>"),
        ("O método garante desconto ou redução da dívida?",
         "<p>Não. Nenhum advogado pode garantir desconto, prazo ou resultado. O método garante que você decida com informação: o que foi assinado, o que está em risco e qual a ordem dos próximos passos.</p>"),
        ("Quanto tempo leva?",
         "<p>Depende da quantidade de contratos e da fase da cobrança. A primeira etapa, de análise de contrato e extrato, começa assim que os documentos chegam.</p>"),
    ]
    metodo = (hero(
        "Método · Empresas e pessoa física", "Método em 3 tempos: um plano para a dívida com o banco",
        "Passado, presente e futuro: o que já foi cobrado, o que fazer agora e como proteger o que você construiu. Gestão do passivo com plano, sem decisão no susto.",
        ["Uma dívida puxa a outra.", "Cada proposta do banco chega com pressa.", "Falta alguém para colocar tudo em ordem."],
        crumb="Método em 3 tempos", secundario=(ART_METODO, "Ler o artigo sobre o método"))
        + secao("tempos", "Os três tempos", "Quem está endividado com o banco precisa de plano, com documento na mesa.", tempos(
            ("O que exatamente eu assinei, e o que o banco já cobrou de mim?", ["Produto, banco, valor, taxa, prazo e custo total de cada contrato", "O que já foi pago e como o saldo evoluiu", "Tarifas, seguros e venda casada", "Garantias, aval e renegociações anteriores"]),
            ("O que está em risco agora, e o que o meu caixa aguenta de verdade?", ["Atrasos e fase da cobrança: ligação, negativação, notificação, execução, bloqueio", "Risco imediato: conta, folha, veículo, bens, salário, margem", "O que entra, o que sai e o que a parcela faz com o mês"]),
            ("Qual é a ordem certa dos próximos passos para eu proteger o que construí?", ["Cenários lado a lado", "Qual dívida se enfrenta primeiro e por quê", "Reserva para negociar com informação", "Proteção lícita e documentada", "Conversa com o banco centralizada e registrada"]),
        ), alt=True)
        + secao("atendimento", "Como funciona na prática", "", ATENDIMENTO)
        + secao("nao-e", "O que o método não é", "",
                '<div class="g2"><div class="box"><h3>Sem promessa</h3><p>Não promete desconto, redução, prazo ou resultado. Também não é "limpar o nome" por mágica.</p></div>'
                '<div class="box"><h3>Sem atalho ilegal</h3><p>Não ensina a esconder bens nem a parar de pagar como regra. Qualquer decisão desse tipo é individual, lícita e documentada.</p></div></div>', alt=True)
        + secao("aplicacao", "Onde aplico o método", "", '<div class="g3">' + "".join(
            f'<a class="card" href="{h}" data-t="{t}"><h3>{n}</h3><p>{d}</p><span class="more">Saiba mais →</span></a>' for n, d, h, t in [
                ("Pronampe", "Contrato, garantia e proposta do banco.", "/pronampe/", "pronampe"),
                ("Capital de giro", "Renovações sucessivas e custo real.", "/capital-de-giro/", "capital de giro"),
                ("Execução bancária", "Defesa, bloqueio e continuidade da operação.", "/defesa-execucao-bancaria/", "execução")]) + "</div>"
                + '<div style="height:16px"></div>' + ligacao("Artigo", "Método em 3 tempos: como organizar as dívidas da empresa com o banco", ART_METODO, "artigo metodo"))
        + secao("duvidas", "Perguntas sobre o método", "", "__FAQ__", alt=True))
    p_met = {
        "path": "/metodo-3-tempos/", "menu": "Método em 3 tempos", "grupo": "empresa", "origem": "página método", "prioridade": "0.8",
        "title": "Método em 3 tempos: plano para dívida bancária | Italo Bezerra, advogado",
        "og_title": "Método em 3 tempos: passado, presente e futuro da dívida",
        "description": "Passado, presente e futuro: o que já foi cobrado, o que fazer agora e como proteger o que você construiu. Conheça o método de Italo Bezerra para dívida bancária.",
        "servico": "Gestão do passivo bancário com plano em 3 tempos", "faq": metodo_faq, "corpo": metodo,
    }

    return [p_home, p_pron, p_giro, p_exec, p_met] + extras(conferir)


def extras(conferir):
    """Páginas secundárias (pessoa física). Não mudam o foco da home nem o menu principal."""
    return [servidor(conferir), carro(conferir)]


def servidor(conferir):
    CF = conferir()
    faq = [
        ("Minha conta foi bloqueada e o salário caiu nela. O que eu faço?",
         "<p>Primeiro, descubra de onde veio o bloqueio: ordem de um juiz num processo ou desconto feito pelo próprio banco. Se for ordem judicial, a lei protege o salário e dá um prazo curto, de 5 dias depois da intimação, para provar no processo que o valor bloqueado é salário (art. 854, § 3º, do CPC). Separe o contracheque e o extrato do mês e procure orientação logo.</p>"),
        ("O consignado tomou minha margem. Tem o que analisar?",
         "<p>Tem. Dá para conferir se cada desconto no contracheque corresponde a um contrato que você assinou, se a taxa cobrada é a contratada, se entrou cartão consignado sem você pedir e se a soma respeita a margem que a lei do seu órgão permite. O limite da margem muda conforme a lei da União, do estado ou do município.</p>"),
        ("O salário pode ser penhorado?",
         f"<p>Em regra, não: o CPC diz que salário e vencimentos são impenhoráveis (art. 833, IV), com exceções, como pensão alimentícia e valores acima de 50 salários mínimos por mês. O STJ já admitiu, em casos excepcionais, a penhora de parte do salário quando sobra o necessário para a pessoa viver (EREsp 1.874.222/DF, 2023). Por isso o que decide é a prova do que você realmente precisa para viver: contas da casa, saúde, escola, outras dívidas. Quem está superendividado normalmente precisa de todo o salário, e isso tem de estar documentado no processo.</p>"),
        ("E se o próprio banco está descontando da minha conta?",
         "<p>Depende de o banco credor ser o mesmo onde o salário cai. Ele não pode bloquear a sua conta-salário, mas, conforme o contrato, pode fazer débito automático de parcelas em atraso. Aqui também vale a prova: mostrar que aquele dinheiro era essencial para viver. Junte o contrato, os extratos dos últimos meses e os comprovantes das despesas básicas.</p>"),
    ]
    corpo = (hero(
        "Servidor público · Conta e salário", "Conta bloqueada e salário que cai e não fica?",
        "Para servidor público com conta bloqueada, salário retido ou margem tomada pelo consignado. Analiso contracheque, extrato e contrato para entender o que pode ser feito.",
        ["O salário caiu na conta de manhã.", "À tarde, o saldo estava bloqueado.", "E as contas do mês continuam vencendo."],
        crumb="Conta bloqueada de servidor", secundario=("#juntar", "Ver o que juntar"))
        + secao("tipos", "De onde vem o bloqueio", "Cada tipo tem um caminho diferente. Saber qual é o seu muda o primeiro passo.",
                '<div class="g3"><div class="card"><h3>Ordem judicial</h3><p>Um processo de cobrança e um juiz mandando bloquear valores. A lei protege o salário e dá prazo curto para agir.</p></div>'
                '<div class="card"><h3>Débito do próprio banco</h3><p>O banco onde você recebe debita parcelas em atraso de empréstimo ou cheque especial, conforme o contrato.</p></div>'
                '<div class="card"><h3>Consignado no contracheque</h3><p>Descontos que tomam a margem e deixam pouco do salário para o mês.</p></div></div>')
        + secao("tempos", "Seu salário em 3 tempos", "", tempos(
            ("O que foi assinado?", ["Cada consignado e cartão no contracheque", "Empréstimos e cheque especial na conta", "Processos de cobrança em seu nome"]),
            ("O que sobra do salário?", ["Valor bloqueado ou retido e a origem", "Prazo para agir no processo", "Contas essenciais do mês"]),
            ("Qual a ordem certa?", ["Provar o que é essencial para viver", "Pedir a liberação quando couber", "Organizar as dívidas por prioridade", "Recuperar fôlego sem nova dívida no susto"]),
        ), alt=True)
        + secao("juntar", "O que juntar", "",
                checklist("Separe estes documentos", ["Contracheques dos últimos meses", "Extrato da conta onde o salário cai, mostrando o bloqueio", "Contratos de consignado, cartão consignado e empréstimos", "Número do processo ou a intimação, se houver", "Comprovantes das despesas básicas: aluguel, contas, saúde, escola"])
                + '<div style="height:16px"></div><div class="box al"><h3>O prazo é curto</h3><p>Em bloqueio judicial, a lei dá 5 dias depois da intimação para mostrar que o valor é salário. Não espere o mês virar.</p></div>')
        + secao("ler", "Leia também", "", ligacao("Artigo", "Bloqueio de conta, salário e valores: o que fazer", ART_BLOQUEIO, "artigo bloqueio")
                + '<div style="height:12px"></div>' + ligacao("Método", "Como funciona o plano em 3 tempos", "/metodo-3-tempos/", "metodo"), alt=True)
        + secao("duvidas", "Perguntas sobre conta bloqueada", "", "__FAQ__"))
    return {
        "path": "/conta-bloqueada-servidor/", "menu": "Conta bloqueada de servidor", "grupo": "outros", "origem": "página conta bloqueada", "prioridade": "0.7",
        "title": "Conta bloqueada de servidor público: salário e consignado | Italo Bezerra",
        "og_title": "Conta bloqueada e salário retido: o que fazer",
        "description": "Servidor com conta bloqueada, salário retido ou margem tomada pelo consignado? Entenda de onde vem o bloqueio, o prazo para agir e o que juntar.",
        "servico": "Desbloqueio de conta e salário de servidor público", "faq": faq, "corpo": corpo,
        "fecho_titulo": "Conta bloqueada? Me conta o que aconteceu",
    }


def carro(conferir):
    CF = conferir()
    faq = [
        ("Recebi notificação de busca e apreensão. Quanto tempo eu tenho?",
         "<p>Depende do ponto em que o caso está, e por isso o documento importa. A notificação serve para comprovar o atraso e costuma vir antes do processo. Se o juiz der a liminar e o veículo for apreendido, a lei do financiamento com alienação fiduciária (Decreto-Lei 911/1969, art. 3º) prevê 5 dias para pagar a dívida pendente e 15 dias para apresentar defesa, contados da apreensão. Não espere o carro ser levado para procurar orientação.</p>"),
        ("Vale revisar o contrato de financiamento do veículo?",
         "<p>Vale conferir. A análise olha a taxa de juros contratada e a cobrada, o custo efetivo total (CET), tarifas e seguros embutidos. Se houver cobrança sem base no contrato ou acima do que a Justiça aceita, isso entra na defesa e na negociação. Você pode fazer uma primeira conta no <a href=\"/financiamento/\">simulador de financiamento</a>.</p>"),
        ("O carro é meu instrumento de trabalho. Isso muda alguma coisa?",
         "<p>Depende do tipo de dívida. No financiamento com alienação fiduciária, o carro é a própria garantia do contrato, e usar o veículo para trabalhar não impede a busca e apreensão. Já quando a dívida é um empréstimo sem garantia e o banco executa e pede a penhora do carro, provar que ele é instrumento de trabalho é um argumento de defesa, porque a lei protege os bens necessários à profissão (art. 833, V, do CPC). Em qualquer caso, o uso do carro na renda da família muda a ordem das prioridades no plano.</p>"),
    ]
    corpo = (hero(
        "Busca e apreensão · Veículo", "Chegou a notificação e o carro de trabalho está em risco?",
        "Para quem tem financiamento de veículo atrasado ou já recebeu notificação de busca e apreensão. Analiso o contrato, o extrato e a notificação para montar a defesa ou a negociação.",
        ["A parcela do carro atrasou dois meses.", "Chegou uma carta do banco com aviso de recebimento.", "E o carro é o que leva você para o trabalho."],
        crumb="Busca e apreensão de veículo", secundario=("/financiamento/", "Simular meu financiamento"))
        + secao("etapas", "Como a busca e apreensão costuma andar", "Saber em que etapa você está muda o que dá para fazer.",
                '<ol class="steps"><li><h3>Atraso e notificação</h3><p>O banco comprova o atraso, em geral por carta com aviso de recebimento.</p></li>'
                '<li><h3>Processo e liminar</h3><p>O banco pede ao juiz a busca e apreensão. Se o juiz conceder, o veículo pode ser recolhido.</p></li>'
                '<li><h3>Prazos depois da apreensão</h3><p>A lei prevê 5 dias para pagar a dívida pendente e 15 dias para a defesa.</p></li></ol>'
                '<p class="fonte">Fonte: Decreto-Lei 911/1969, arts. 2º e 3º.</p>')
        + secao("tempos", "Seu financiamento em 3 tempos", "", tempos(
            ("O que foi assinado?", ["Taxa, CET, tarifas e seguros", "Total já pago até hoje", "Renegociações anteriores"]),
            ("Qual é o risco real?", ["Parcelas em atraso", "Notificação ou processo", "O carro na renda da família ou da empresa"]),
            ("Qual a ordem certa?", ["Defesa quando houver fundamento", "Negociação com estratégia", "Cenários sem promessa de prazo ou resultado"]),
        ), alt=True)
        + secao("juntar", "O que juntar", "",
                checklist("Separe estes documentos", ["Contrato de financiamento", "Extrato ou carnê com as parcelas pagas", "A notificação recebida e o envelope", "Número do processo, se já houver", "Propostas do banco por escrito"]))
        + secao("ler", "Leia também", "", ligacao("Simulador", "Simule seu financiamento de veículo", "/financiamento/", "simulador")
                + '<div style="height:12px"></div>' + ligacao("Artigo", "O que é CET (Custo Efetivo Total)", ART_CET, "artigo cet"), alt=True)
        + secao("duvidas", "Perguntas sobre busca e apreensão", "", "__FAQ__"))
    return {
        "path": "/busca-e-apreensao/", "menu": "Busca e apreensão de veículo", "grupo": "outros", "origem": "página carro", "prioridade": "0.7",
        "title": "Busca e apreensão de veículo: o que fazer | Italo Bezerra, advogado",
        "og_title": "Notificação de busca e apreensão: o que fazer agora",
        "description": "Financiamento de veículo atrasado ou notificação de busca e apreensão? Entenda as etapas, os prazos da lei e o que juntar para a defesa ou a negociação.",
        "servico": "Defesa em busca e apreensão de veículo", "faq": faq, "corpo": corpo,
        "fecho_titulo": "Carro em risco? Me conta o que aconteceu",
    }
