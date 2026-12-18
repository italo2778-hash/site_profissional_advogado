"""Texto das páginas do site (home, landing page de empresas e 404).

Tom: o de Italo. Fala com "você", explica como professor, usa número com conta e exemplo,
primeira pessoa quando fala da própria experiência. Sem analogia, sem "e/ou", sem travessão.
Marcadores trocados pelo build_paginas.py:
  __WA__ (link do WhatsApp da página), __BTNWA__ (botão de WhatsApp com ícone),
  __FORM__ (formulário de triagem), __FAQ__ (perguntas da página), __ICONEWA__ (só o ícone).
"""

MANUAL = "/manual/manual-de-recuperacao-financeira.pdf"

# Artigos do blog usados nos cartões e links
ART_PRONAMPE = "/blog/pronampe-atrasado-o-que-conferir-antes-de-renegociar/"
ART_GIRO = "/blog/capital-de-giro-renovado-quanto-a-empresa-ja-pagou/"
ART_PROGRAMAS = "/blog/renegociar-dividas-mei-pequena-empresa-desenrola-pronampe-procred/"
ART_BLOQUEIO = "/blog/bloqueio-de-conta-salario-e-valores-o-que-fazer/"
ART_SUPER = "/blog/superendividamento-o-que-e-e-como-renegociar-dividas/"
ART_CARTAO = "/blog/juros-cartao-rotativo-cheque-especial-limite-lei/"
ART_PIX = "/blog/caiu-no-golpe-do-pix-o-que-fazer/"
ART_NEG = "/blog/negativacao-e-cobranca-indevida-seus-direitos/"
ART_JUROS = "/blog/juros-abusivos-criterio-de-cada-tribunal/"

# Endereços antigos que agora apontam para outro lugar (o GitHub Pages não faz 301)
REDIRECIONAMENTOS = {
    "/capital-de-giro/": "/pronampe/#giro",
    "/defesa-execucao-bancaria/": "/pronampe/#execucao",
    "/metodo-3-tempos/": "/pronampe/#plano",
    "/busca-e-apreensao/": "/financiamento/",
    "/conta-bloqueada-servidor/": ART_BLOQUEIO,
    "/blog/metodo-3-tempos-organizar-dividas-da-empresa-com-banco/": "/pronampe/#plano",
}


def cab(num, rotulo, titulo, lead=""):
    """Cabeçalho numerado de seção."""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="sh"><div class="num"><b>{num}</b>{rotulo}</div><div><h2>{titulo}</h2>{ld}</div></div>'


def area(tema, titulo, texto, href, link_txt="Ler sobre o tema", dest=False, tag=""):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return (f'<div class="area{" dest" if dest else ""}" data-t="{tema}">{t}<h4>{titulo}</h4><p>{texto}</p>'
            f'<div class="acoes"><a class="lk" href="{href}">{link_txt} <span aria-hidden="true">→</span></a>'
            f'<a class="wz wpp" href="__WA_{tema}__" target="_blank" rel="noopener noreferrer">__ICONEWA__Conversar</a></div></div>')


def passos(itens, cls=""):
    return f'<ol class="steps {cls}">' + "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t, p in itens) + "</ol>"


# ---------------------------------------------------------------- HOME
def home():
    hero = """<section class="hero">
  <div class="c">
    <div class="txt">
      <span class="eb">Advogado bancário · Teresina (PI) e online</span>
      <h1>Advogado bancário para pequenas empresas e para quem está apertado com o banco</h1>
      <p class="sub">Sou Italo Bezerra. Atendo empresas com Pronampe, capital de giro e execução, e pessoas com financiamento de carro, consignado, cartão e conta bloqueada. Antes de falar em acordo ou processo, eu faço a conta do seu contrato.</p>
      <div class="acts">__BTNWA__<a class="btn bo" href="#contato">Preencher o formulário <span class="ar">→</span></a></div>
    </div>
    <figure class="foto"><img src="/assets/img/italo-estudio-escuro.jpg" alt="Italo Bezerra, advogado bancário em Teresina" width="1000" height="1250" fetchpriority="high">
      <figcaption><b>Italo Bezerra</b>OAB/PI 25.603 · Teresina (PI)</figcaption></figure>
  </div>
</section>
<section class="stats" aria-label="Em números">
  <div class="c">
    <div><b>2022</b><span>Primeiro contato com processos, no Tribunal de Justiça do Piauí</span></div>
    <div><b>2 anos</b><span>No Ministério Público do Piauí antes de advogar</span></div>
    <div><b>Pós</b><span>Pós-graduado em Direito do Consumidor</span></div>
    <div><b>Brasil</b><span>Atendimento online, com processos no PJe, Eproc, Projudi e e-SAJ</span></div>
  </div>
</section>"""

    sobre = f"""<section class="sec alt" id="sobre">
  <div class="c">
    {cab("01", "Quem sou", "Prazer, sou o Italo")}
    <div class="about">
      <figure class="foto-sobre"><img src="/assets/img/italo-oab.jpg" alt="Italo Bezerra no Núcleo de Apoio ao Consumidor da OAB Piauí" width="1000" height="1250" loading="lazy" decoding="async"></figure>
      <div>
        <div class="tx">
          <p>Sou advogado em Teresina e trabalho com direito bancário. Atendo pequenas empresas e pessoas que estão com dificuldade para pagar o banco, aqui no Piauí e em outros estados, pela internet.</p>
          <p>Antes de advogar, passei pelo Tribunal de Justiça do Piauí e fiquei dois anos no Ministério Público. Foi lá que aprendi a ler um processo do começo ao fim e a perceber o que o juiz precisa ver para decidir. Hoje uso isso a favor de quem é cobrado: quando um banco manda uma conta, eu quero saber de onde saiu cada real.</p>
          <p>Na minha experiência, o problema quase sempre começa no contrato. Uma taxa bem acima da média do Banco Central, um seguro que ninguém pediu, uma renegociação que só alongou a dívida. Por isso o meu trabalho começa pela conta: quanto você deve de verdade, quanto consegue pagar e quanto cada proposta vai custar no final. Só depois disso eu falo em acordo, defesa ou processo.</p>
          <p>Também preparo laudos que comparam a taxa do contrato com a média do Banco Central e uso Visual Law nas petições, com tabelas e quadros, para o juiz entender os números logo na primeira leitura.</p>
        </div>
        <ul class="trilha">
          <li><b>2022</b><span>Tribunal de Justiça do Piauí, como voluntário</span></li>
          <li><b>2023 a 2025</b><span>Ministério Público do Piauí, como estagiário</span></li>
          <li><b>2024</b><span>Bacharel em Direito pela Faculdade iCEV</span></li>
          <li><b>2025</b><span>Começo na advocacia bancária e do consumidor</span></li>
          <li><b>2026</b><span>Pós em Direito do Consumidor e abertura do escritório Italo Bezerra Advocacia</span></li>
          <li><b>Hoje</b><span>Membro da Comissão de Defesa dos Direitos do Consumidor da OAB/PI e pós-graduando em Direito Imobiliário, Notarial e Registral</span></li>
        </ul>
        <div class="tags" aria-label="Sistemas processuais"><span>PJe</span><span>Eproc</span><span>Projudi</span><span>e-SAJ</span></div>
      </div>
    </div>
  </div>
</section>"""

    empresas = "".join([
        area("Pronampe", "Pronampe atrasado ou pesando no caixa",
             "Parcela maior do que o caixa aguenta, carência que acabou, proposta de renegociação para assinar. Eu leio o contrato e mostro o que dá para fazer.",
             "/pronampe/", "Ver a página", dest=True, tag="Empresas"),
        area("capital de giro", "Capital de giro renovado várias vezes",
             "Cada renovação paga a anterior e a dívida não diminui. Eu junto todos os contratos e calculo quanto a empresa já pagou.", "/pronampe/#giro"),
        area("empresa executada", "Empresa executada pelo banco",
             "O banco entrou na Justiça e a conta PJ pode ser bloqueada. O prazo para a defesa é curto, e eu cuido dele desde o primeiro dia.", "/pronampe/#execucao"),
        area("sócio avalista", "Dívida da empresa no seu CPF",
             "Quem assinou como avalista pode ter a conta pessoal bloqueada junto com a da empresa. Eu vejo o que o contrato diz e como proteger o que é seu.", "/pronampe/#avalista"),
    ])
    pessoas = "".join([
        area("financiamento de veículo", "Financiamento de carro ou moto",
             "Parcela alta, juros acima da média ou notificação de busca e apreensão. Tenho uma página com simulador para você conferir o seu contrato.",
             "/financiamento/", "Abrir o simulador"),
        area("conta bloqueada", "Conta ou salário bloqueado",
             "Bloqueio da Justiça ou parcela atrasada debitada na conta-salário. O que decide é provar quanto você precisa para viver, e eu monto essa prova.", ART_BLOQUEIO),
        area("consignado e superendividamento", "Consignado e várias dívidas ao mesmo tempo",
             "Consignado, cartão consignado e cheque especial comendo o salário. A lei do superendividamento permite juntar tudo num plano só, e eu explico como.", ART_SUPER),
        area("cartão e cheque especial", "Cartão e cheque especial",
             "Os juros do rotativo e do cheque especial têm limite. Eu confiro se o seu banco respeitou esse limite e quanto cobrou a mais.", ART_CARTAO),
        area("golpe do Pix", "Golpe do Pix e transação que você não fez",
             "Quando a segurança do banco falha, ele responde pelo prejuízo. O pedido de devolução tem prazo, então vale agir rápido.", ART_PIX),
        area("negativação", "Nome sujo sem motivo",
             "Dívida já paga, dívida que não é sua ou negativação sem aviso. Dá para pedir a retirada e, em alguns casos, indenização.", ART_NEG),
    ])
    atuacao = f"""<section class="sec" id="atuacao">
  <div class="c">
    {cab("02", "Onde eu atuo", "Escolha o caso mais parecido com o seu", "Você pode ler sobre o tema antes ou me chamar direto no WhatsApp. A mensagem já vai com o assunto, então é só completar com a sua história.")}
    <div class="grupo"><h3>Empresas</h3><div class="g4">{empresas}</div></div>
    <div class="grupo"><h3>Pessoas</h3><div class="g3">{pessoas}</div></div>
  </div>
</section>"""

    como = f"""<section class="sec alt" id="atendimento">
  <div class="c">
    {cab("03", "Como eu trabalho", "Do primeiro contato até a estratégia")}
    {passos([
        ("Você me conta o caso", "Pelo formulário ou pelo WhatsApp. Em poucas linhas eu já sei se posso te ajudar e quais papéis vou precisar."),
        ("Eu peço os documentos", "Contrato, extratos e, se já existir, o processo. Se o banco não te entregou o contrato, eu peço por escrito, porque esse documento também é seu."),
        ("Faço a conta", "Quanto foi contratado, quanto já foi pago, quanto o banco cobra hoje e de onde vem a diferença."),
        ("Explico os caminhos", "Negociação, defesa ou ação, com os riscos de cada um e o custo. Você decide com os números na mão."),
    ])}
  </div>
</section>"""

    avisos = f"""<section class="sec dk" id="avisos">
  <div class="c">
    {cab("04", "Do dia a dia do escritório", "Quatro coisas que o banco não avisa")}
    <div class="avisos">
      <div><h3>A primeira proposta é a que o banco quer receber</h3><p>E não a menor que ele aceita. Quanto mais tempo a dívida fica parada, menos ela vale para o banco, que passa a gastar com cobrança e advogado.</p></div>
      <div><h3>Renegociar nem sempre é sair da dívida</h3><p>Muitas vezes é trocar uma dívida cara por outra mais longa, e o que você já pagou some da conta.</p></div>
      <div><h3>Juros altos não são automaticamente ilegais</h3><p>O que a Justiça revisa é a taxa muito acima da média do Banco Central para aquele tipo de contrato, naquele mês. Por isso a primeira coisa é fazer a conta, e não entrar com processo.</p></div>
      <div><h3>Nem todo banco negocia</h3><p>Alguns quase não dão desconto. Saber disso antes evita meses esperando uma proposta que não vem.</p></div>
    </div>
  </div>
</section>"""

    manual = f"""<section class="sec" id="manual">
  <div class="c">
    <div class="manual">
      <a class="livro" href="{MANUAL}" download data-manual aria-label="Baixar o Manual de recuperação financeira (PDF)">
        <div class="cap"><img src="/manual/capa-manual.jpg" alt="Capa do Manual de recuperação financeira, de Italo Bezerra" width="660" height="992" loading="lazy"></div>
      </a>
      <div class="tx">
        <span class="eb"><b>05</b> Material gratuito</span>
        <h2>Manual de recuperação financeira</h2>
        <p>Escrevi este guia para quem deve ao banco e sente que paga, paga e não sai do lugar. Tudo nele saiu do dia a dia do escritório.</p>
        <ul>
          <li>Como montar o mapa das suas dívidas com o Registrato, do Banco Central</li>
          <li>A conta que eu faço para saber quanto você pode pagar por mês</li>
          <li>Três casos do escritório: o carro, a empresa que quebrou na pandemia e a dívida da empresa no CPF do sócio</li>
          <li>Quais bancos costumam negociar e modelos prontos para pedir o seu contrato</li>
        </ul>
        <div class="acts"><a class="btn bp" href="{MANUAL}" download data-manual><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a1 1 0 0 1 1 1v9.59l3.3-3.3a1 1 0 1 1 1.4 1.42l-5 5a1 1 0 0 1-1.4 0l-5-5a1 1 0 1 1 1.4-1.42l3.3 3.3V4a1 1 0 0 1 1-1Zm-8 15a1 1 0 0 1 1 1v1h14v-1a1 1 0 1 1 2 0v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-2a1 1 0 0 1 1-1Z"/></svg>Baixar o manual (PDF)</a></div>
      </div>
    </div>
  </div>
</section>"""

    faq = f"""<section class="sec alt" id="faq">
  <div class="c">
    {cab("06", "Dúvidas", "Perguntas que eu mais recebo")}
    __FAQ__
  </div>
</section>"""

    contato = f"""<section class="sec" id="contato">
  <div class="c ct">
    <div>
      <span class="eb"><b>07</b> Contato</span>
      <h2>Fale comigo</h2>
      <p class="lead" style="margin-bottom:0">Preencha o formulário e o WhatsApp abre com tudo o que eu preciso saber para te responder melhor. Se preferir, me chame direto.</p>
      <ul class="info">
        <li><b>WhatsApp</b><a class="wpp" href="__WA__" target="_blank" rel="noopener noreferrer">(86) 99976-5214</a></li>
        <li><b>Horário</b>Segunda a sexta, das 8h às 18h</li>
        <li><b>Onde estou</b>Teresina (PI), com atendimento online em todo o Brasil</li>
        <li><b>Redes</b><a href="https://www.instagram.com/italobezerra_adv/" target="_blank" rel="noopener noreferrer">Instagram</a> e <a href="https://www.tiktok.com/@italobezerra.advogado" target="_blank" rel="noopener noreferrer">TikTok</a></li>
      </ul>
    </div>
    __FORM__
  </div>
</section>"""

    faq_itens = [
        ("Você atende só em Teresina?",
         "Não. Atendo presencialmente em Teresina e online em todo o Brasil. Os processos são eletrônicos, então consigo acompanhar o seu caso de onde você estiver."),
        ("Quais documentos eu separo?",
         "O contrato, os extratos dos últimos 12 meses e qualquer notificação ou carta da Justiça. Se for empresa, junte também o extrato da conta PJ. Se faltar algum papel, me chame mesmo assim: dá para começar com o que você tem e pedir o resto ao banco."),
        ("Vale a pena olhar o contrato se eu ainda estou pagando em dia?",
         "Vale, e é o melhor momento. Com as parcelas em dia você negocia com mais calma e evita que o banco entre na Justiça. Muita revisão começa assim, quando a pessoa percebe que paga e o saldo não baixa."),
        ("O banco pode bloquear a minha conta?",
         "Pode, se ele entrar na Justiça e o juiz autorizar. Na dívida da empresa, o bloqueio pode alcançar a conta dos sócios que assinaram como avalistas. O salário tem proteção, mas o STJ admite penhorar parte dele em casos excepcionais, e o que decide é provar quanto você precisa para viver."),
        ("Quanto custa?",
         "Depende do caso e do que for preciso fazer. Depois de entender a sua situação, eu apresento a proposta de honorários por escrito, antes de começar qualquer trabalho."),
        ("Você atende empresa de qualquer tamanho?",
         "O foco é microempresa, MEI e pequena empresa, que são as que mais sofrem com Pronampe e capital de giro. Empresa maior eu avalio caso a caso."),
    ]

    corpo = hero + sobre + atuacao + como + avisos + manual + faq + contato
    return {
        "path": "/", "menu": "Início", "origem": "home", "prioridade": "1.0", "nav_atual": "",
        "title": "Italo Bezerra | Advogado bancário em Teresina para empresas e pessoas",
        "og_title": "Italo Bezerra, advogado bancário",
        "description": "Advogado bancário em Teresina (PI), com atendimento online em todo o Brasil. Pronampe, capital de giro, execução, financiamento de veículo, consignado e conta bloqueada.",
        "corpo": corpo, "faq": faq_itens,
        "fecho_titulo": "Me conta o que está acontecendo",
        "fecho_texto": "Quanto antes eu vejo o contrato, mais opções você tem. A conversa fica entre nós.",
    }


# ---------------------------------------------------------------- LANDING PAGE DE EMPRESAS
def pronampe():
    hero = """<section class="hero lp">
  <div class="c">
    <div class="txt">
      <nav class="crumb" aria-label="Você está em"><a href="/">Início</a> › Empresas</nav>
      <span class="eb">Para ME, MEI e pequenas empresas</span>
      <h1>O Pronampe ou o capital de giro está pesando no caixa da sua empresa?</h1>
      <p class="sub">Eu analiso o contrato, o extrato da conta PJ e o processo, se o banco já entrou na Justiça. Com a conta pronta, eu te mostro o que dá para negociar e o que dá para discutir com o banco.</p>
      <div class="acts">__BTNWA__<a class="btn bo" href="#plano">Ver como eu trabalho <span class="ar">→</span></a></div>
    </div>
    <form class="teste" id="teste" onsubmit="return false">
      <h2>Teste rápido</h2>
      <p>Marque o que acontece na sua empresa.</p>
      <ul>
        <li><label><input type="checkbox">A parcela do banco está maior do que o caixa aguenta</label></li>
        <li><label><input type="checkbox">Já renovei o capital de giro mais de uma vez</label></li>
        <li><label><input type="checkbox">Tem parcela atrasada ou o banco já mandou cobrança</label></li>
        <li><label><input type="checkbox">Eu ou outro sócio assinamos como avalista</label></li>
        <li><label><input type="checkbox">A empresa deve para mais de um banco</label></li>
      </ul>
      <div class="res" aria-live="polite">Com duas ou mais marcadas, vale olhar o contrato agora, antes que o banco decida por você.
        <a class="btn bw wpp" href="__WA__" target="_blank" rel="noopener noreferrer">__ICONEWA__Quero que você analise</a></div>
    </form>
  </div>
</section>"""

    problemas = f"""<section class="sec" id="problemas">
  <div class="c">
    {cab("01", "O que mais vejo", "Os quatro problemas que chegam toda semana")}
    <div class="g2">
      <div class="prob"><span class="q">Pronampe</span><h3>A parcela ficou maior do que o caixa</h3><p>Na pandemia, o Pronampe era o empréstimo mais barato do mercado. Só que a taxa acompanha a Selic, e com a Selic alta a parcela subiu junto. Muita empresa que pegou o dinheiro para atravessar a crise hoje usa o caixa só para pagar o banco.</p></div>
      <div class="prob"><span class="q">Capital de giro</span><h3>A renovação que só alonga a dívida</h3><p>O banco oferece renovar, a empresa recebe um pouco de dinheiro novo e assina um contrato maior. Depois de duas ou três renovações, quase ninguém sabe quanto já pagou.</p></div>
      <div class="prob"><span class="q">Depois do atraso</span><h3>O fundo garantidor pagou e a cobrança continua</h3><p>Quando a empresa atrasa, o banco pode pedir a garantia do FGO. Muita gente acha que a dívida acabou ali. Ela continua, porque o banco segue cobrando a empresa e devolve ao fundo o que recuperar.</p></div>
      <div class="prob" id="avalista"><span class="q">Sócio avalista</span><h3>A dívida da empresa chega ao seu CPF</h3><p>Se você assinou como avalista, o banco pode cobrar de você o mesmo valor que cobra da empresa. Na execução, ele pode pedir o bloqueio da sua conta pessoal junto com a conta PJ.</p></div>
    </div>
  </div>
</section>"""

    regras = f"""<section class="sec dk" id="regras">
  <div class="c">
    {cab("02", "Pronampe", "As regras do Pronampe hoje", "Antes de aceitar qualquer proposta, confira se o seu contrato segue o que a lei manda.")}
    <div class="nums">
      <div><b>Selic + 6%</b><span>Taxa máxima de juros por ano</span></div>
      <div><b>72 meses</b><span>Prazo total do contrato</span></div>
      <div><b>12 meses</b><span>Carência máxima</span></div>
      <div><b>R$ 250 mil</b><span>Limite por empresa, até 30% da receita bruta do ano anterior</span></div>
    </div>
    <p class="fonte">Lei 13.999/2020. A MP 1.355/2026 perdeu a validade em 31/08/2026, e voltaram a valer essas regras.</p>
  </div>
</section>"""

    giro = f"""<section class="sec alt" id="giro">
  <div class="c">
    {cab("03", "Capital de giro", "Quanto a empresa já pagou no capital de giro?")}
    <div class="split">
      <div class="tx">
        <p>Faço essa conta em todo caso de capital de giro, porque é ela que mostra se a renovação vale a pena. Veja um exemplo com números redondos.</p>
        <p>A empresa pegou R$ 100 mil em 24 parcelas de R$ 5.900. Pagou 12 parcelas e o banco ofereceu renovar. Ou seja, a empresa assinou uma dívida nova de R$ 100 mil para receber R$ 38 mil, e os R$ 70.800 que ela já tinha pago quase não aparecem na conta.</p>
        <p>Quando isso se repete duas ou três vezes, a dívida fica maior do que o empréstimo original, mesmo com todas as parcelas em dia.</p>
        <p>Na revisão, eu junto todos os contratos da cadeia, e não só o último, e comparo a taxa de cada um com a média do Banco Central do mês em que foi assinado.</p>
        <p><a href="{ART_GIRO}">Leia o passo a passo no blog</a></p>
      </div>
      <table class="conta" aria-label="Exemplo de renovação de capital de giro">
        <tr><td>Empréstimo inicial</td><td>R$ 100.000</td></tr>
        <tr><td>Parcelas pagas até a renovação (12 × R$ 5.900)</td><td>R$ 70.800</td></tr>
        <tr><td>Contrato novo assinado na renovação</td><td>R$ 100.000</td></tr>
        <tr><td>Parte que só quita o contrato antigo</td><td>R$ 62.000</td></tr>
        <tr class="dif"><td>Dinheiro novo que entrou no caixa</td><td>R$ 38.000</td></tr>
      </table>
    </div>
  </div>
</section>"""

    execucao = f"""<section class="sec" id="execucao">
  <div class="c">
    {cab("04", "Execução", "Se o banco já entrou na Justiça")}
    <div class="split">
      <div class="tx">
        <p>Na maioria dos casos, o banco cobra a empresa por uma execução de cédula de crédito bancário. É um processo mais rápido que a cobrança comum, porque o banco já começa pedindo o pagamento e a penhora de bens.</p>
        <p>Depois que a empresa é citada, o prazo para os embargos, que é a defesa na execução, é de 15 dias úteis (art. 915 do CPC). Nesse prazo eu analiso os cálculos, peço o contrato e a memória de cálculo de cada encargo e aponto o que está errado.</p>
        <p>Enquanto isso, o banco pode pedir o bloqueio das contas da empresa e dos sócios avalistas, a penhora de bens e até de parte do faturamento, desde que isso não impeça a empresa de continuar funcionando. Se houver suspeita de fraude, ele ainda pode pedir que a cobrança alcance o patrimônio dos sócios, o que se chama desconsideração da personalidade jurídica.</p>
        <p>Na defesa, eu trabalho com dois objetivos: corrigir o que o banco cobrou a mais e dar tempo para a empresa se reorganizar e voltar à mesa de negociação com uma proposta melhor do que a de antes do processo.</p>
      </div>
      <div class="caso">
        <span class="q">Um caso do escritório</span>
        <h3>Dois capitais de giro e um sócio avalista</h3>
        <p>Uma pequena empresa pegou dois empréstimos de capital de giro num grande banco, com o sócio como avalista. Depois de alguns meses de vendas fracas, as parcelas atrasaram e o banco entrou com duas ações.</p>
        <p>Na análise, percebi que o banco não juntou o contrato de um dos empréstimos. Juntou só a ficha de abertura da conta e o extrato da liberação do dinheiro. Sem o contrato, não dá para saber qual taxa foi combinada, e é isso que estamos discutindo na defesa.</p>
        <div class="vl"><div><b>R$ 89.640</b><span>emprestado nesse contrato</span></div><div><b>R$ 118.276</b><span>cobrado na ação</span></div></div>
        <p style="font-size:13px;color:rgba(255,255,255,.55)">Caso em andamento. Valores alterados para preservar o cliente.</p>
      </div>
    </div>
  </div>
</section>"""

    plano = f"""<section class="sec alt" id="plano">
  <div class="c">
    {cab("05", "Como eu trabalho", "Como eu organizo a dívida da empresa", "Olho para três momentos da dívida, nessa ordem.")}
    {passos([
        ("O que já aconteceu", "Levanto todos os contratos, as renovações e os extratos da conta PJ. Calculo quanto a empresa pegou, quanto pagou e quanto o banco cobrou a mais."),
        ("O que fazer agora", "Se há processo, cuido do prazo da defesa. Se não há, preparo a negociação com a conta pronta. Muitas vezes as duas coisas andam juntas."),
        ("Como a empresa segue", "Uma parcela que caiba no caixa e uma estratégia para proteger o patrimônio dos sócios, para a empresa não voltar ao mesmo lugar daqui a um ano."),
    ], "t3")}
  </div>
</section>"""

    quem = """<section class="sec" id="quem">
  <div class="c">
    <div class="quem">
      <img src="/assets/img/italo-estudio-claro.jpg" alt="Italo Bezerra" width="1000" height="1250" loading="lazy">
      <div>
        <span class="eb">Quem vai cuidar do seu caso</span>
        <blockquote>Antes de falar em acordo, eu quero saber de onde saiu cada real que o banco está cobrando da sua empresa.</blockquote>
        <div class="tags"><span>Italo Bezerra · OAB/PI 25.603</span><span>Pós em Direito do Consumidor</span><span>Atendimento online em todo o Brasil</span></div>
        <p style="margin-top:16px"><a class="lk" href="/#sobre">Conheça a minha trajetória <span aria-hidden="true">→</span></a></p>
      </div>
    </div>
  </div>
</section>"""

    contato = f"""<section class="sec alt" id="contato">
  <div class="c ct">
    <div>
      <span class="eb"><b>06</b> Primeira análise</span>
      <h2>O que separar para a primeira análise</h2>
      <ul class="chk">
        <li>Contrato do Pronampe ou do capital de giro, e os das renovações anteriores</li>
        <li>Extratos da conta PJ dos últimos 12 meses</li>
        <li>Propostas de renegociação que o banco mandou</li>
        <li>Notificações, cartas de cobrança e, se houver, a citação do processo</li>
        <li>Registrato da empresa e dos sócios, que é o relatório de empréstimos do Banco Central</li>
      </ul>
      <p style="margin-top:20px;color:var(--t)">Obs.: se faltar algum desses papéis, me chame mesmo assim. Dá para começar com o que você tem e pedir o resto ao banco por escrito.</p>
    </div>
    __FORM__
  </div>
</section>"""

    faq = f"""<section class="sec" id="faq">
  <div class="c">
    {cab("07", "Dúvidas", "Perguntas sobre Pronampe e execução")}
    __FAQ__
  </div>
</section>"""

    faq_itens = [
        ("O FGO pagou a garantia. A dívida acabou?",
         "Não. Quando o fundo garantidor honra a garantia, o banco recebe parte do valor, mas a dívida da empresa continua. O banco segue cobrando e devolve ao fundo o que recuperar. Por isso ainda dá para negociar depois da honra."),
        ("Dá para renegociar o Pronampe?",
         "Dá. O banco pode renegociar prazo e parcela dentro das regras do programa. O meu cuidado é para que a renegociação não vire só uma dívida mais longa, e para isso eu comparo o total de cada proposta antes de você assinar."),
        ("O banco pode cobrar o sócio?",
         "Pode, se o sócio assinou como avalista ou deu garantia pessoal. A lei do Pronampe permite que o banco peça garantia pessoal no valor do empréstimo mais os encargos. Por isso o primeiro passo é ler o contrato e ver quem assinou e como."),
        ("Quanto tempo eu tenho para me defender na execução?",
         "Quinze dias úteis, contados da juntada do mandado de citação no processo. Se o oficial de justiça foi até a empresa ou chegou uma carta da Justiça, me chame no mesmo dia."),
        ("Minha empresa é de outro estado. Você atende?",
         "Atendo. Os processos são eletrônicos e as reuniões são por videochamada, então a distância não muda o trabalho."),
        ("Você também atende pessoa física?",
         'Atendo. Financiamento de veículo, consignado, cartão, cheque especial e conta bloqueada. <a href="/#atuacao">Veja todos os atendimentos</a>.'),
    ]

    corpo = hero + problemas + regras + giro + execucao + plano + quem + contato + faq
    return {
        "path": "/pronampe/", "menu": "Pronampe, capital de giro e execução", "grupo": "empresa", "origem": "página empresas",
        "prioridade": "0.9", "divida_padrao": "Pronampe",
        "title": "Pronampe, capital de giro e execução bancária | Italo Bezerra, advogado",
        "og_title": "O Pronampe ou o capital de giro está pesando no caixa da sua empresa?",
        "description": "Pronampe atrasado, capital de giro que não diminui ou empresa executada pelo banco? Eu analiso o contrato e o extrato da conta PJ e monto o plano para negociar e se defender.",
        "servico": "Advocacia bancária para empresas: Pronampe, capital de giro e defesa em execução",
        "corpo": corpo, "faq": faq_itens,
        "fecho_titulo": "Me manda o contrato e o extrato da empresa",
        "fecho_texto": "Com esses dois papéis eu já consigo te dizer se o banco cobrou a mais e qual caminho faz sentido para a sua empresa.",
    }


def pagina_404():
    corpo = """<section class="hero lp"><div class="c"><div class="txt"><span class="eb">Página não encontrada</span>
<h1>Esta página não existe mais</h1>
<p class="sub">O conteúdo pode ter mudado de endereço. Volte para o início ou procure o assunto no blog.</p>
<div class="acts"><a class="btn bp" href="/">Ir para o início</a><a class="btn bo" href="/blog/">Ver o blog <span class="ar">→</span></a></div></div></div></section>"""
    return {"path": "/404/", "menu": "Página não encontrada", "origem": "página não encontrada", "noindex": True, "nav_atual": "",
            "title": "Página não encontrada | Italo Bezerra, advogado bancário", "og_title": "Página não encontrada",
            "description": "Esta página não existe mais.", "corpo": corpo}



# ---------------------------------------------------------------- FINANCIAMENTO DE VEÍCULO
def financiamento():
    import os
    form_calc = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calc_form.html"), encoding="utf-8").read()
    hero = """<section class="hero lp">
  <div class="c">
    <div class="txt">
      <nav class="crumb" aria-label="Você está em"><a href="/">Início</a> › Financiamento de veículo</nav>
      <span class="eb">Financiamento de carro ou moto</span>
      <h1>A parcela do seu financiamento está pesada demais?</h1>
      <p class="sub">A calculadora compara a taxa do seu contrato com a média do Banco Central no mês em que você assinou. Se passar do limite que o tribunal do seu estado usa, vale revisar. Leva menos de um minuto.</p>
      <div class="acts"><a class="btn bp" href="#calculadora">Simular meu contrato <span class="ar">→</span></a>__BTNWA__</div>
    </div>
    <div class="teste fixo">
      <h2>O que eu confiro no seu contrato</h2>
      <ul class="chk">
        <li>Juros acima da média do Banco Central</li>
        <li>Tarifa de cadastro, avaliação e registro</li>
        <li>Seguro prestamista embutido na parcela</li>
        <li>Cláusulas que encarecem o atraso</li>
        <li>Falhas na notificação da busca e apreensão</li>
      </ul>
    </div>
  </div>
</section>"""

    calc = f"""<section class="sec alt" id="calculadora">
  <div class="c">
    {cab("01", "Simulação", "Descubra se a taxa do seu contrato passou do limite", "Você precisa do contrato em mãos. A taxa aparece como “taxa de juros mensal” ou “% a.m.”. Se não achar, use o valor da parcela que a calculadora descobre a taxa.")}
    <div class="calc-wrap"><div class="calc-layout">
      {form_calc}
    </div>
    <p class="calc-method"><strong>Como a conta é feita:</strong> comparo a taxa do contrato com a média oficial do Banco Central para financiamento de veículos no mês da contratação e recalculo as parcelas pela Tabela Price sobre o mesmo valor, com os seguros e tarifas informados. Na maioria dos estados, o tribunal considera abusiva a taxa que passa de uma vez e meia a média. Os valores são uma estimativa. A confirmação vem com a leitura do contrato.</p></div>
  </div>
</section>"""

    revisao = f"""<section class="sec" id="revisao">
  <div class="c">
    {cab("02", "Revisão", "O que a revisão pode mudar no seu contrato")}
    <div class="g3">
      <div class="prob"><span class="q">Parcela</span><h3>Parcela recalculada pela média</h3><p>Quando a taxa passa do limite, o pedido é para recalcular o contrato pela média do Banco Central. A diferença aparece em todas as parcelas que faltam.</p></div>
      <div class="prob"><span class="q">Devolução</span><h3>O que você pagou a mais</h3><p>O valor cobrado indevidamente pode ser devolvido, e em alguns casos em dobro, como prevê o art. 42 do Código de Defesa do Consumidor.</p></div>
      <div class="prob"><span class="q">Tarifas e seguros</span><h3>Cobranças que você não pediu</h3><p>Seguro prestamista, tarifa de avaliação e registro somados ao valor financiado. Se não houve escolha ou o serviço não foi prestado, dá para discutir.</p></div>
      <div class="prob"><span class="q">Atraso</span><h3>Defesa se o banco pedir o carro</h3><p>Na busca e apreensão, a defesa discute os juros, os encargos e a notificação. Se a notificação teve falha, o processo pode nem seguir.</p></div>
      <div class="prob"><span class="q">Acordo</span><h3>Negociação com a conta pronta</h3><p>Com o cálculo em mãos, você negocia sabendo quanto deve de verdade, e não só o valor que o banco quer receber.</p></div>
      <div class="prob"><span class="q">Clareza</span><h3>Você entende cada passo</h3><p>Eu explico o que encontrei no contrato, quanto custa cada caminho e qual o risco de cada um. A decisão fica com você.</p></div>
    </div>
  </div>
</section>"""

    busca = f"""<section class="sec dk" id="busca">
  <div class="c">
    {cab("03", "Busca e apreensão", "Como funciona a busca e apreensão do carro", "Do primeiro atraso até o leilão, estes são os passos e os prazos da lei.")}
    {passos([
        ("Notificação", "A partir da primeira parcela atrasada, o banco já pode mandar a notificação para o endereço do contrato."),
        ("Ação e liminar", "O banco entra na Justiça e o juiz pode mandar apreender o carro sem ouvir você antes."),
        ("Apreensão", "O oficial de justiça vai até a sua casa ou o seu trabalho e leva o carro."),
        ("Pagamento", "A partir da apreensão, você tem 5 dias para pagar a dívida toda, com as parcelas vencidas e as que ainda vão vencer."),
        ("Defesa", "São 15 dias para apresentar a defesa, em que dá para discutir juros, encargos e falhas na notificação."),
        ("Leilão", "Se nada for feito, o banco vende o carro. O que faltar da dívida e os custos do leilão ainda podem ser cobrados."),
    ], "t3")}
    <div class="split" style="margin-top:48px">
      <div class="caso claro">
        <span class="q">Um caso do escritório</span>
        <h3>O carro de trabalho que o banco pediu de volta</h3>
        <p>Um carro popular financiado, com parcelas atrasadas. O banco pediu a busca e apreensão e passou a cobrar a dívida inteira, e não só as parcelas em atraso.</p>
        <p>O cliente chegou antes de o oficial de justiça levar o carro, o que nos deu tempo para analisar o contrato. Encontrei juros excessivos e seguro prestamista embutido, e hoje estamos conduzindo um acordo que cabe na renda dele.</p>
        <div class="vl"><div><b>R$ 31.476</b><span>cobrado pelo banco na ação</span></div></div>
        <p style="font-size:13px;opacity:.6">Caso em andamento. Valores alterados para preservar o cliente.</p>
      </div>
      <div class="tx" style="color:rgba(255,255,255,.8)">
        <h3 style="color:#fff;font-size:21px">Quais bancos mais pedem o carro de volta?</h3>
        <p style="margin-top:12px">Num levantamento que fiz no Piauí, entre setembro e novembro de 2026, os bancos que mais entraram com esse tipo de ação foram o Banco Votorantim (BV), a Aymoré (Santander) e o Banco C6, seguidos de Itaú, Bradesco e Banco Pan.</p>
        <p>Obs.: o carro ser de trabalho não impede a busca e apreensão no financiamento, porque nele o carro é a garantia do banco. Isso só ajuda como defesa quando o banco cobra um empréstimo sem garantia e tenta penhorar o carro.</p>
      </div>
    </div>
  </div>
</section>"""

    teste = f"""<section class="sec alt" id="teste-rapido">
  <div class="c">
    <div class="split">
      <div>
        <span class="eb"><b>04</b> Teste rápido</span>
        <h2>Seu contrato pode ter problema se...</h2>
        <p class="lead">Marque o que acontece com você. Com um item marcado, já vale uma conversa.</p>
      </div>
      <form class="teste" id="teste" data-min="1" onsubmit="return false">
        <ul>
          <li><label><input type="checkbox">A dívida só cresce, mesmo pagando</label></li>
          <li><label><input type="checkbox">Tem seguro que você não pediu</label></li>
          <li><label><input type="checkbox">Pagou tarifa de cadastro, avaliação ou registro</label></li>
          <li><label><input type="checkbox">A parcela ficou mais cara do que o combinado</label></li>
          <li><label><input type="checkbox">Está atrasado e o banco ameaça buscar o carro</label></li>
          <li><label><input type="checkbox">Refinanciou e a situação piorou</label></li>
        </ul>
        <div class="res" aria-live="polite">Vale conferir o seu contrato. Me manda uma mensagem e eu te digo o que olhar primeiro.
          <a class="btn bw wpp" href="__WA__" target="_blank" rel="noopener noreferrer">__ICONEWA__Quero conferir meu contrato</a></div>
      </form>
    </div>
  </div>
</section>"""

    quem = """<section class="sec" id="quem">
  <div class="c">
    <div class="quem">
      <img src="/assets/img/italo-terno-claro.jpg" alt="Italo Bezerra, advogado" width="1000" height="1250" loading="lazy">
      <div>
        <span class="eb">Quem vai cuidar do seu caso</span>
        <blockquote>Meu trabalho é fazer você pagar só o que é justo pelo seu carro, e nada além disso.</blockquote>
        <div class="tags"><span>Italo Bezerra · OAB/PI 25.603</span><span>Pós em Direito do Consumidor</span><span>Atendimento online em todo o Brasil</span></div>
        <p style="margin-top:16px"><a class="lk" href="/#sobre">Conheça a minha trajetória <span aria-hidden="true">→</span></a></p>
      </div>
    </div>
  </div>
</section>"""

    contato = f"""<section class="sec alt" id="contato">
  <div class="c ct">
    <div>
      <span class="eb"><b>05</b> Primeira análise</span>
      <h2>O que separar</h2>
      <ul class="chk">
        <li>Contrato do financiamento</li>
        <li>Documento do carro</li>
        <li>Comprovantes das parcelas pagas</li>
        <li>Notificações de cobrança que chegaram</li>
        <li>Cartas da Justiça, se houver</li>
      </ul>
      <p style="margin-top:20px;color:var(--t)">Obs.: se o banco não te entregou o contrato, me chame mesmo assim. Eu peço por escrito, porque esse documento pertence a você tanto quanto ao banco.</p>
    </div>
    __FORM__
  </div>
</section>"""

    faq = f"""<section class="sec" id="faq">
  <div class="c">
    {cab("06", "Dúvidas", "Perguntas sobre financiamento")}
    __FAQ__
  </div>
</section>"""

    faq_itens = [
        ("Atrasei parcelas. Ainda dá para revisar?",
         "Dá, e quanto antes melhor. Com o contrato em mãos, eu vejo se há juros acima da média e cobranças indevidas, e isso entra na negociação e na defesa se o banco pedir o carro."),
        ("Se eu entrar com a revisão, posso parar de pagar?",
         "Não. A revisão sozinha não suspende as parcelas, e se você parar de pagar o banco pode pedir a busca e apreensão. O que se discute é o valor, e cada caso tem a sua estratégia."),
        ("Juros altos são sempre ilegais?",
         "Não. A Justiça compara a sua taxa com a média do Banco Central para financiamento de veículos no mês da assinatura. Na maioria dos estados, o limite usado é uma vez e meia essa média. É exatamente essa conta que a calculadora faz."),
        ("Posso recuperar o que paguei a mais?",
         "Pode, quando a cobrança foi indevida. Em alguns casos, a devolução é em dobro, pelo art. 42 do Código de Defesa do Consumidor."),
        ("Meu carro é de trabalho. Isso impede a busca e apreensão?",
         "Não impede. No financiamento, o carro é a garantia do banco. Ser instrumento de trabalho só ajuda como defesa quando o banco cobra um empréstimo sem garantia e tenta penhorar o carro."),
        ("Moro em outro estado. Você atende?",
         "Atendo. O processo é eletrônico e a conversa é por WhatsApp e videochamada, então você não precisa sair de casa."),
    ]

    corpo = hero + calc + revisao + busca + teste + quem + contato + faq
    return {
        "path": "/financiamento/", "menu": "Financiamento de veículo", "grupo": "pessoa", "origem": "página financiamento",
        "prioridade": "0.9", "divida_padrao": "Financiamento de veículo",
        "title": "Revisão de financiamento de veículo e busca e apreensão | Italo Bezerra, advogado",
        "og_title": "A parcela do seu financiamento está pesada demais?",
        "description": "Simule em menos de um minuto se a taxa do seu financiamento passou da média do Banco Central. Revisão de contrato e defesa na busca e apreensão, online em todo o Brasil.",
        "servico": "Revisão de financiamento de veículo e defesa em busca e apreensão",
        "corpo": corpo, "faq": faq_itens,
        "extra_head": '<link rel="stylesheet" href="/assets/calculadora.css">',
        "extra_body": '<script src="/assets/calculadora.js" defer></script>',
        "fecho_titulo": "Não deixe o banco decidir sozinho quanto você paga",
        "fecho_texto": "Me manda o contrato do financiamento. Eu faço a conta e te mostro o que dá para fazer.",
    }


def paginas():
    return [home(), pronampe(), financiamento()]
