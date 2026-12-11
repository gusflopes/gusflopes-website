import json,re,html,subprocess,sys
sys.path.insert(0,'medicao')
from cor import cr,gray,oklch
ART='https://x.com/isaacdsign/status/2130374365435060500'
css=subprocess.run(['git','show','2cd8ef7:src/index.css'],capture_output=True,text=True).stdout.split('\n')
toks=[]
for i,l in enumerate(css,1):
    m=re.match(r'\s*--color-([a-z0-9-]+):\s*(#[0-9a-fA-F]{6});',l)
    if m: toks.append((m.group(1),m.group(2).lower(),i))
T={n:h for n,h,_ in toks}
uso={'noite':'bg×16, text×6','noite-2':'bg×1','linha':'border×6','quadro':'sem uso','ceu':'sem uso','petroleo':'text×26, bg×7, border×5','petroleo-claro':'sem uso','ardosia':'border×5','ardosia-clara':'sem uso','areia':'text×5','marrom':'sem uso','marrom-escuro':'sem uso','ferrugem':'sem uso','campo':'bg×5','nevoa':'text×22 + body','bruma':'text×15','papel':'bg×27','papel-tom':'sem uso (só hex literal)','papel-2':'bg×1 + code','regua':'border×30','tinta':'text×75','tinta-2':'text×66','laranja':'border×41, bg×15, 13 regras CSS','laranja-claro':'text×15','pessego':'text×9','laranja-fundo':'text×49','laranja-tinta':'sem uso'}
from cor import L
ink=lambda h:'#0b1a33' if L(h)>0.3 else '#fff'
def chip(h,label=None,cls=''): return f'<div class="chip {cls}" style="background:{h};color:{ink(h)}">{label or h}</div>'
sw=''.join(f'<div class="sw{" dead" if "sem uso" in uso[n] else ""}">{chip(h)}<b>{n}</b><span>index.css:{i}</span><span>{uso[n]}</span></div>' for n,h,i in toks)
def tabela(pairs):
    rows=''
    for o in pairs:
        if 'sr-only' in o['samples'][0]['cls'] and o['cr']<3: continue
        need=3 if o['large'] else 4.5
        st='ok' if o['cr']>=need+0.5 else ('justo' if o['cr']>=need else 'falha')
        rows+=f'<tr class="{st}"><td><span class="ab" style="background:{o["bg"]};color:{o["fg"]}">Aa</span></td><td><code>{o["fg"]}</code> {o.get("fgName","")}</td><td><code>{o["bg"]}</code> {o.get("bgName","")}</td><td class="n">{o["cr"]:.2f}:1</td><td>{"≥3 (grande)" if o["large"] else "≥4,5"}</td><td>{st}</td><td class="n">{o["n"]}</td><td class="n">{o["minPx"]:.0f}px</td><td class="s">{html.escape(o["samples"][0]["t"][:30])}</td></tr>'
    return '<div class="tw"><table><tr><th></th><th>Texto</th><th>Fundo</th><th>Razão</th><th>Mínimo AA</th><th>Estado</th><th>Nós</th><th>Menor</th><th>Exemplo</th></tr>'+rows+'</table></div>'
pairs=json.load(open('medicao/pairs.json')); pairs2=json.load(open('medicao/pairs-v2.json'))
prop=json.load(open('medicao/proporcao.json'))
nt=[('regua','papel','borda do input claro','InscricaoForm.tsx:154',3),('linha','noite','borda do input escuro','InscricaoForm.tsx:154',3),('laranja','papel','borda de foco do input claro','InscricaoForm.tsx:153',3),('bruma','papel','placeholder no input claro','index.css:108',4.5),('laranja-fundo','campo','link sobre creme','index.css:324',4.5),('laranja-fundo','papel-2','link dentro de code','index.css:40',4.5),('laranja-claro','noite','anel de foco sobre noite','index.css:96',3),('laranja-fundo','papel','anel de foco sobre papel','index.css:101',3),('regua','campo','fio decorativo','index.css:41',None),('papel-tom','papel','degrau de superfície','index.css:39',None),('campo','papel','degrau de superfície','index.css:34',None),('noite-2','noite','degrau de superfície','index.css:20',None)]
nrows=''
for a,b,what,ev,need in nt:
    c=cr(T[a],T[b]);st='—' if need is None else ('ok' if c>=need+.5 else ('justo' if c>=need else 'falha'))
    nrows+=f'<tr class="{st if st!="—" else ""}"><td><span class="ab" style="background:{T[b]};border:3px solid {T[a]}">&nbsp;&nbsp;</span></td><td>{a} <code>{T[a]}</code></td><td>{b} <code>{T[b]}</code></td><td class="n">{c:.2f}:1</td><td>{"decorativo" if need is None else "≥"+str(need).replace(".",",")}</td><td>{st}</td><td>{what}</td><td><code>{ev}</code></td></tr>'
prows=''.join(f'<tr><td>{k}</td><td class="n">{v["claro"]}%</td><td class="n">{v["escuro"]}%</td><td class="n">{v["medio"]}%</td><td class="n">{v["laranjaVivo"]}%</td><td class="n">{v["cromaAlta"]}%</td></tr>' for k,v in prop.items() if k.startswith('atual'))
STYLE='''
:root{--bg:#fbfaf8;--fg:#16202e;--mut:#56627a;--line:#d9d4cc;--card:#fff;--ok:#1a6b3c;--warn:#8a5a00;--bad:#a3201a}
@media(prefers-color-scheme:dark){:root{--bg:#10151d;--fg:#e6eaf0;--mut:#9aa6ba;--line:#2c3644;--card:#171e29;--ok:#6fcf97;--warn:#e8b64c;--bad:#ff8a80}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}a{color:inherit}
main{max-width:1080px;margin:0 auto;padding:40px 20px 80px}h1{font-size:2rem;line-height:1.2;margin:0 0 8px;text-wrap:balance}h2{margin:56px 0 12px;font-size:1.35rem}h3{margin:0 0 4px;font-size:1.05rem}
p,li{max-width:72ch}.mut{color:var(--mut)}code{font:0.85em ui-monospace,monospace}
.nota{border:1px solid var(--line);border-left:0;border-right:0;padding:12px 0;margin:20px 0;color:var(--mut)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.sw{background:var(--card);border:1px solid var(--line);font-size:.8rem;display:flex;flex-direction:column}.sw b,.sw span{padding:0 8px}.sw span{color:var(--mut)}.sw span:last-child{padding-bottom:8px}
.chip{height:64px;display:flex;align-items:flex-end;padding:6px 8px;font:0.75rem ui-monospace,monospace}.sw.dead{border:2px dashed var(--bad)}.sw.dead span:last-child{color:var(--bad);font-weight:700}
.esc{display:grid;grid-template-columns:repeat(10,1fr);margin:6px 0 2px}.esc .chip{height:72px;flex-direction:column;align-items:flex-start;justify-content:flex-end;font-size:.68rem;line-height:1.3}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.85rem;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--mut);font-weight:600}
td.n{text-align:right;white-space:nowrap}td.s{color:var(--mut)}.ab{display:inline-block;padding:4px 10px;font:700 1rem Georgia,serif}
tr.ok td:nth-child(6){color:var(--ok)}tr.justo td:nth-child(6){color:var(--warn);font-weight:700}tr.falha td:nth-child(6){color:var(--bad);font-weight:700}
.p{background:var(--card);border:1px solid var(--line);padding:14px 18px;margin:10px 0}.p ul{margin:6px 0;padding-left:20px}.g{font-size:.75rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase}.g.a{color:var(--bad)}.g.m{color:var(--warn)}.g.b{color:var(--mut)}.g.o{color:var(--ok)}
.cri{font-size:.8rem;color:var(--mut);margin-top:6px}
.par{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 0}.par figure{margin:0}.par img{width:100%;border:1px solid var(--line);display:block}.par figcaption{font-size:.8rem;color:var(--mut);padding:4px 0}
.rec{height:420px;overflow:hidden}.rec img{width:100%}
.demo{padding:20px;display:flex;gap:12px;flex-wrap:wrap;align-items:center}
.bt{display:inline-flex;align-items:center;min-height:48px;padding:0 24px;font:700 1rem system-ui,sans-serif;border:0;color:#0b1a33}
'''
def page(title,body): return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{STYLE}</style></head><body><main>{body}</main></body></html>'
def P(g,gl,t,body,c): return f'<div class="p"><span class="g {g}">{gl}</span><h3>{t}</h3>{body}<div class="cri">Critério do artigo: {c}</div></div>'
ds=[('Laranja de marca','#f97316','#fe8c00 (orange-500)'),('Chão escuro','#0b1a33 noite','#0f2541 / #020617 (slate)'),('Claro','#fff8f2 papel + #fdeed9 campo, no site todo','#f5f5f0, só em /insights'),('Serifa','Literata 600','Cormorant Garamond 700'),('Sans','Hanken Grotesk','Plus Jakarta Sans'),('Raio','0 em tudo (1 rounded-full)','12px cards, 8px botões, pílulas'),('Cartão','campo chapado, fio laranja 3px no topo','translúcido + blur + borda laranja 2px + glow'),('Sombra','nenhuma','glow laranja em 3 níveis'),('Tokens shadcn','código morto (styles/globals.css não é importado)','publicados como tokens vivos (~70)'),('Espaçamento','gutter 16/24, seção 64/96 (DESIGN.md)','vazio (spacing.tokens = [])')]
dsr=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in ds)
cab=f'<p class="mut"><a href="index.html">site-paleta</a> · 10/12/2026 · branch <code>design/paleta</code>, medido sobre <code>2cd8ef7</code> (main)</p>'
fonte=f'<p class="nota">Critérios: artigo "Color for Designers", de Isaac (@isaacdsign), 08/12/2026, <a href="{ART}">{ART}</a>. A API do X estava sem créditos; o artigo foi lido no Chrome pelo dex-agent e chegou a esta sessão como um resumo de 15 critérios, não como o texto integral. Os números entre parênteses (crit. N) seguem esse resumo. As linhas de <code>index.css</code> são as do <code>main</code> antes do v2.</p>'
CH=[('laranja','#f97316','marca, ação'),('laranja-fundo','#c2410c','link sobre claro'),('noite-2','#13284d','superfície'),('linha','#22385c','fio'),('petroleo','#315b6f','rótulo, campo'),('noite','#0b1a33','chão, título'),('tinta-2','#3d4e68','texto secundário'),('bruma','#9fb0c6','metadado'),('areia','#aa9c87','rótulo'),('campo','#fdeed9','destaque'),('regua','#e6d9c8','fio'),('nevoa','#c9d6e6','texto sobre noite'),('papel','#fff8f2','leitura')]
chr_=''.join(f'<tr><td><span class="ab" style="background:{h};border:1px solid var(--line)">&nbsp;&nbsp;</span></td><td>{n} <code>{h}</code></td><td>{u}</td><td class="n">{oklch(h)[1]:.3f}</td><td><div style="height:10px;width:{oklch(h)[1]/0.19*100:.0f}%;background:{h};border:1px solid var(--line)"></div></td></tr>' for n,h,u in CH)
XOXA=P('a','Alta','A paleta é grande e apagada (impressão do Gustavo, confirmada na medição)',
f'''<ul><li><b>Grande:</b> 27 tokens declarados, 18 em uso, 9 mortos. Sete famílias de matiz (azul, petróleo, ardósia, areia, marrom, ferrugem, laranja) para um site com dois papéis de cor: estrutura e destaque.</li><li><b>Apagada:</b> tirando o laranja, nenhuma cor em uso passa de croma 0,073 (OKLCH). Os tons de apoio aprovados do quadro têm croma de 0,03 a 0,06: na tela leem como cinza azulado e bege. As duas cores mais vivas fora do laranja (<code>quadro</code> 0,084 e <code>ceu</code> 0,068) são tokens sem uso.</li><li><b>Na página:</b> pixels de croma alta são de 0,2% a 1,1% (tabela da seção 4). Numa página de leitura, 70% é papel quase branco e o resto é azul muito escuro.</li></ul><div class="tw"><table><tr><th></th><th>Token em uso</th><th>Papel</th><th>Croma</th><th style="width:35%"></th></tr>{chr_}</table></div>O pedido do artigo de "cores suaves na maior parte" já estava mais que cumprido; o problema aqui é o inverso. A primeira versão do v2 que publiquei piorava isso (tirava o laranja dos enfeites) e contrariava o <code>PRODUCT.md</code> ("uma página em que o laranja só aparece no botão perdeu a marca"). Foi desfeita.''','1 e 3 (cores suaves na maior parte, mas cada cor com um motivo); análise complementar com o Impeccable (colorize).')
analise=cab+f'''<h1>Design system atual do gusflopes.dev: paleta, contraste e os 15 critérios do artigo</h1>
<p>O site passa no contraste de texto. Os problemas são outros: a paleta é grande e apagada (27 tokens, e fora o laranja nada passa de croma 0,073), os controles não têm todos os estados e há tons avulsos e mortos. A proposta de correção está em <a href="system-design-v2.html">system-design-v2.html</a>.</p>{fonte}

<h2>1. Paleta real ({len(toks)} tokens de cor, <code>src/index.css:19-49</code>)</h2>
<p class="mut">Tracejado = token declarado e sem nenhum uso em <code>src/</code>. O site tem um tema só: chão azul-escuro (<code>noite</code>) alternando com seções claras (<code>papel</code>, <code>campo</code>). Não há modo claro/escuro alternável: <code>.dark</code> só existe em <code>src/styles/globals.css</code>, que nenhum arquivo importa.</p>
<div class="grid">{sw}</div>
<p class="mut">Fora dos tokens: <code>#1a2740</code>, a cor do corpo de leitura, é literal em <code>index.css:277</code>. <code>tinta</code> e <code>noite</code> têm o mesmo valor.</p>

<h2>2. Tipografia, espaço e forma</h2>
<div class="tw"><table><tr><th>Item</th><th>Valor no site</th><th>Evidência</th></tr>
<tr><td>Serifa (títulos e leitura)</td><td>Literata Variable, 600 em h1–h3; leitura 1,0625→1,125rem / 1,72</td><td><code>index.css:15, 69-73, 273</code></td></tr>
<tr><td>Sans (UI)</td><td>Hanken Grotesk Variable; rótulo 0,75rem / 700 / 0,12em caixa alta</td><td><code>index.css:14, 119</code></td></tr>
<tr><td>Mono</td><td>JetBrains Mono Variable; código 0,82rem</td><td><code>index.css:16</code></td></tr>
<tr><td>Escala de tamanhos</td><td>23 tamanhos arbitrários em <code>text-[…]</code> (0,8rem a 3,1rem), além da escala do Tailwind; 2rem, 2,1rem, 2,15rem, 2,2rem, 2,25rem, 2,3rem e 2,4rem convivem</td><td>grep em <code>src/components</code>, <code>src/pages</code></td></tr>
<tr><td>Raio</td><td>0 em tudo; 2px no code inline; 1 <code>rounded-full</code></td><td><code>DESIGN.md</code>, grep</td></tr>
<tr><td>Espaçamento</td><td>gutter 16/24px, seção 64/96px, coluna de leitura 40rem, container 80rem; só documentado, sem token</td><td><code>DESIGN.md</code></td></tr>
<tr><td>Componentes próprios</td><td>.botao, .acao, .rotulo, .marca, .capitulo, .fio, .fio-vivo, .cartao, .tela, .margem, .leitura, .pular</td><td><code>index.css:116-500</code></td></tr>
<tr><td>Componentes mortos</td><td>46 arquivos em <code>src/components/ui/</code> (shadcn) sem nenhum import</td><td>grep de imports</td></tr></table></div>

<h2>3. Problemas, por gravidade</h2>
{XOXA}
{P('m','Média (aceito pela marca)','O laranja é a cor de ação e também a cor de enfeite',
'''<ul><li>Laranja 500 aparece em 13 regras de <code>index.css</code>. Quatro são ação ou foco (<code>.botao</code> :235, <code>.pular</code> :197, seleção :91, cursor :110). Nove são enfeite: <code>.marca</code> :130, <code>.capitulo</code> :141, <code>.fio</code> :146, <code>.fio-vivo</code> :154, filete do h2 :307, marca da fonte :349, topo do resumo :376, citação :425, topo do código :448.</li><li>Nos componentes, <code>border-laranja</code> aparece 41 vezes e <code>border-t-laranja</code> 10.</li><li>Os marcadores de lista usam <code>laranja-fundo</code> (:404), a mesma cor dos links do texto (:324).</li><li>A segunda linha do título da home é laranja (<code>text-pessego</code>, <code>Hero.tsx:30</code>) e não é clicável.</li></ul>Pelo artigo, a cor não diz ao leitor o que é clicável. Pelo <code>PRODUCT.md</code>, é decisão de marca: o laranja vive em detalhes pela página inteira. O v2 mantém a decisão da marca.''','7 (uma cor só para o que é clicável) e 3 (cada cor com um motivo).')}
{P('a','Alta','Os controles não têm todos os estados',
'''<ul><li><code>.botao</code> só tem hover (<code>index.css:243</code>). Não há pressed nem disabled, e o botão do formulário é desabilitado durante o envio (<code>InscricaoForm.tsx:157</code>) sem mudar de aparência.</li><li>Nos componentes: 56 <code>hover:</code>, 0 <code>active:</code>, 0 <code>disabled:</code>.</li><li>O campo de e-mail remove o anel de foco e troca a borda para laranja 500 (<code>InscricaoForm.tsx:153</code>): 2,66:1 sobre papel, abaixo dos 3:1.</li><li>Placeholder em <code>bruma</code> (<code>index.css:108</code>) dentro do campo claro: 2,10:1.</li></ul>''','8 (default, hover, pressed, focus e disabled desenhados) e 10 (contraste).')}
{P('a','Alta','A borda do campo de formulário quase não aparece',
'<code>InscricaoForm.tsx:154</code>: <code>border-regua</code> sobre <code>bg-papel</code> = 1,32:1; <code>border-linha</code> sobre noite = 1,48:1. O mínimo para o limite de um controle é 3:1 (WCAG 1.4.11).','o artigo só fixa 4,5:1 para texto (10); este item se apoia na WCAG 1.4.11 e no estado default do critério 8.')}
{P('m','Média','Tons avulsos em vez de escala',
'''<ul><li>27 tokens, 9 sem uso: <code>quadro</code>, <code>ceu</code>, <code>petroleo-claro</code>, <code>ardosia-clara</code>, <code>marrom</code>, <code>marrom-escuro</code>, <code>ferrugem</code>, <code>papel-tom</code>, <code>laranja-tinta</code>. <code>tinta</code> duplica <code>noite</code>.</li><li>O laranja usa 5 passos da escala do Tailwind (300, 400, 500, 700, 800) com nomes próprios e sem os outros 5.</li><li>Os azuis são 8 valores com croma entre 0,026 e 0,084 e nenhum passo definido.</li><li>19 hex literais em componentes (<code>TechRadarPage.tsx:84,142-149</code>, <code>DiagnosticoPerfil.tsx:128</code>, <code>NewsletterCta.tsx:12</code>, <code>Themes.tsx:6</code>, <code>ArtigoPage.tsx:37</code>), um deles (<code>#f3ece6</code>) sem token.</li></ul>''','5 (escala de 10 passos; tons saem da escala) e 3 (cada cor com um motivo).')}
{P('m','Média','Nomes descrevem a cor, não a função; erro usa a cor de link',
'Os tokens se chamam <code>noite</code>, <code>bruma</code>, <code>névoa</code>, <code>areia</code>, <code>pêssego</code>. Não existe token de erro nem de sucesso: a mensagem de erro do formulário sai em <code>text-laranja-fundo</code> / <code>text-laranja-claro</code> (<code>InscricaoForm.tsx:164</code>), a cor dos links. O erro tem texto e <code>role="alert"</code>, então não depende só da cor (crit. 11 atendido).','6 (nomes pela função; erro com cor reservada).')}
{P('m','Média','Laranja de texto sem folga nos claros secundários',
'<code>laranja-fundo</code> (#c2410c): 4,92:1 no papel (86 nós medidos, alguns a 12px), 4,67 no papel-tom, 4,54 no campo e 4,23 no papel-2. O substituto previsto, <code>laranja-tinta</code>, nunca é aplicado.','10 (mínimo de 4,5:1 no texto).')}
{P('b','Baixa','Código morto com tokens de outra paleta',
'<code>src/styles/globals.css</code> (198 linhas, tokens shadcn em oklch, <code>.dark</code>) não é importado; os 46 componentes de <code>src/components/ui/</code> também não.','3 (cada cor com um motivo).')}

<h2>4. O que o site já atende</h2>
{P('o','Atende','Cores vivas só onde se quer atenção, e proporção dominada por neutros',
f'Medido nas capturas (pixels por faixa). Laranja vivo ocupa de 0,2% a 1,1% da página; o resto é neutro claro, neutro escuro e a pintura.<div class="tw"><table><tr><th>Captura</th><th>Claro</th><th>Escuro</th><th>Médio (pintura)</th><th>Laranja vivo</th><th>Croma alta</th></tr>{prows}</table></div>','1 (cores suaves na maior parte) e 4 (60-30-10: o destaque fica bem abaixo de 10%).')}
{P('o','Atende','A hierarquia sobrevive em escala de cinza',
'<div class="par"><figure><div class="rec"><img src="capturas/atual-home.jpg" alt="Home em cor"></div><figcaption>Home, em cor</figcaption></figure><figure><div class="rec"><img src="capturas/atual-home-cinza.jpg" alt="Home em escala de cinza"></div><figcaption>Home, em escala de cinza</figcaption></figure></div>Título, subtítulo, botão e metadado continuam em ordem sem o matiz. O que se perde em cinza é a diferença entre a segunda linha do título (pêssego vira #c7c7c7) e a primeira (branco): ali a distinção é só de cor.','2 (teste em escala de cinza).')}
{P('o','Atende','Escuro que não é preto, neutros com temperatura e nenhuma sombra',
'O chão é <code>#0b1a33</code> (azul, não preto), o texto corrido sobre ele é <code>névoa</code> e não branco puro, e o laranja de texto sobre escuro usa o passo 400, mais claro e menos saturado que o 500. Os neutros claros são quentes (matiz 63–78) e os de texto são frios (matiz 254–261): as duas temperaturas da marca. O site não usa sombra.','9 (modo escuro), 13 (neutros com um toque da marca) e 15 (sombras).')}
<p class="mut">Critérios 12 (luminosidade percebida) e 14 (avaliar a cor no lugar) são de método: valem para a escolha dos tons do v2, feita sobre capturas do site e não sobre amostras soltas.</p>

<h2>5. Contraste WCAG de texto, medido no site</h2>
<p class="mut">Build de produção, Chrome headless a 1440px; um script percorre todo nó de texto visível, compõe a cor sobre o primeiro fundo opaco dos ancestrais e calcula a razão WCAG 2.x. 12 páginas (home, notícias, 1 notícia, análise, 1 análise, artigos, 1 artigo, radar, ferramentas, sobre, newsletter). "Justo" = passa com menos de 0,5 de folga. Não cobre hover, blocos <code>pre</code> nem texto sobre imagem.</p>
{tabela(pairs)}
<p>Nenhum par de texto visível falha AA. O mais apertado é <code>laranja-fundo</code> sobre <code>papel</code>.</p>
<h3 style="margin-top:28px">Não-texto e estados (calculado dos tokens)</h3>
<div class="tw"><table><tr><th></th><th>Frente</th><th>Fundo</th><th>Razão</th><th>Mínimo</th><th>Estado</th><th>Onde</th><th>Evidência</th></tr>{nrows}</table></div>

<h2>6. Site × Design System publicado</h2>
<p>O artifact <a href="https://claude.ai/artifact/FnTjqk3qfnWhdd3o6iVGN9">Gusflopes.dev Design System</a> documenta a versão anterior do site (migrado em 19/09/2026). O <code>DESIGN.md</code> do repositório ("Pincelada") bate com o código; o artifact não.</p>
<div class="tw"><table><tr><th>Aspecto</th><th>Site hoje (código)</th><th>Design System publicado</th></tr>{dsr}</table></div>

<h2>7. Capturas do estado atual</h2>
<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">{"".join(f'<a href="capturas/atual-{n}.jpg"><img src="capturas/atual-{n}.jpg" alt="{n} atual" style="width:100%;height:320px;object-fit:cover;object-position:top;border:1px solid var(--line)"></a>' for n in ["home","noticias","artigo","analise","newsletter"])}</div>'''
open('analise.html','w').write(page('site-paleta — análise do design system atual',analise))

# ---------- v2
PAPEL,CAMPO,NOITE,P2='#fff8f2','#fdeed9','#0b1a33','#eee7e1'
def c(a,b): return f'{cr(a,b):.1f}'.replace('.',',')
NOVA=[('Azul','estrutura e texto',[('noite','#0b1a33','chão; título sobre claro',f'{c("#0b1a33",PAPEL)}:1 papel','igual'),('azul','#173463','superfície elevada e fio sobre noite','decorativo','era noite-2 #13284d e linha #22385c'),('tinta-2','#284d83','texto secundário sobre claro',f'{c("#284d83",PAPEL)}:1 papel · {c("#284d83",CAMPO)}:1 campo','era #3d4e68'),('ceu','#83b6e8','metadado sobre noite',f'{c("#83b6e8",NOITE)}:1','era bruma #9fb0c6'),('nevoa','#c4daf2','texto sobre noite',f'{c("#c4daf2",NOITE)}:1','era #c9d6e6')]),
('Apoio','do quadro',[('petroleo','#006683','rótulo e metadado sobre claro; campo de seção',f'{c("#006683",PAPEL)}:1 papel · branco sobre ele {c("#ffffff","#006683")}:1','era #315b6f'),('ocre','#daa75d','rótulo quente sobre noite',f'{c("#daa75d",NOITE)}:1','era areia #aa9c87'),('ocre-escuro','#935a11','borda de controle',f'{c("#935a11",PAPEL)}:1 papel · {c("#935a11",CAMPO)}:1 campo · {c("#935a11",NOITE)}:1 noite','novo')]),
('Claros','Shelfye',[('papel','#fff8f2','leitura e claro padrão','—','igual'),('campo','#fdeed9','campo de destaque','—','igual'),('papel-2','#eee7e1','fundo rebaixado (código)','—','igual'),('regua','#e6d9c8','fio decorativo sobre claro','decorativo','igual')]),
('Laranja','marca: ação e detalhes',[('laranja','#f97316','botão, fios, marcas',f'texto noite {c(NOITE,"#f97316")}:1','igual'),('laranja-claro','#fb923c','hover; link, destaque e foco sobre noite',f'{c("#fb923c",NOITE)}:1','igual; absorve pêssego #fdba74'),('laranja-forte','#ea580c','botão pressionado',f'texto noite {c(NOITE,"#ea580c")}:1','novo'),('laranja-texto','#b53900','link e foco sobre claro',f'{c("#b53900",PAPEL)}:1 papel · {c("#b53900",CAMPO)}:1 campo · {c("#b53900",P2)}:1 papel-2','era laranja-fundo #c2410c')]),
('Estado','',[('erro','#a3123a','mensagem de erro sobre claro',f'{c("#a3123a",PAPEL)}:1 papel','novo'),('erro-claro','#ffa3b1','mensagem de erro sobre noite',f'{c("#ffa3b1",NOITE)}:1','novo')])]
blocos=''
for g,sub,its in NOVA:
    blocos+=f'<h3 style="margin-top:22px">{g} <span class="mut" style="font-weight:400">{sub}</span></h3><div class="grid">'+''.join(f'<div class="sw">{chip(h)}<b>{n}</b><span>{u}</span><span>{k}</span><span>croma {oklch(h)[1]:.3f} · {o}</span></div>' for n,h,u,k,o in its)+'</div>'
cmp_=[('Texto secundário sobre claro','#3d4e68','#284d83'),('Metadado sobre noite','#9fb0c6','#83b6e8'),('Texto sobre noite','#c9d6e6','#c4daf2'),('Rótulo e campo petróleo','#315b6f','#006683'),('Rótulo quente sobre noite','#aa9c87','#daa75d'),('Superfície elevada','#13284d','#173463'),('Link sobre claro','#c2410c','#b53900'),('Destaque do título (home)','#fdba74','#fb923c')]
cmpr=''.join(f'<tr><td>{n}</td><td><span class="ab" style="background:{a};color:{ink(a)}">{a}</span></td><td class="n">{oklch(a)[1]:.3f}</td><td><span class="ab" style="background:{b};color:{ink(b)}">{b}</span></td><td class="n">{oklch(b)[1]:.3f}</td><td class="n">{(oklch(b)[1]/oklch(a)[1]-1)*100:+.0f}%</td></tr>' for n,a,b in cmp_)
ad=[('Tamanho da paleta','27 tokens (18 em uso), 7 famílias de matiz','18 tokens, todos em uso, 4 famílias (azul, petróleo, ocre, laranja) + claros','Paleta grande','3'),
('Tons de apoio','croma 0,03 a 0,06 (bruma, areia, petróleo, tinta-2)','croma 0,09 a 0,11 (céu, ocre, petróleo, tinta-2)','Paleta apagada','1, 12, 14'),
('Tokens mortos','<code>quadro</code>, <code>ceu</code>, <code>petroleo-claro</code>, <code>ardosia-clara</code>, <code>marrom</code>, <code>marrom-escuro</code>, <code>ferrugem</code>, <code>papel-tom</code>, <code>laranja-tinta</code>','removidos; <code>ardosia</code>, <code>linha</code>, <code>noite-2</code>, <code>pessego</code>, <code>tinta</code> e o literal do corpo fundidos em vizinhos','Tons avulsos','3, 5'),
('Laranja nos detalhes','fios, marcas e filetes em laranja','igual (compromisso de marca)','—','7 (não seguido, por decisão de marca)'),
('Link e foco sobre claro','<code>#c2410c</code>: 4,9 / 4,5 / 4,2:1','<code>#b53900</code>: 5,6 / 5,2 / 4,8:1, mesma croma','Laranja de texto sem folga','10'),
('Borda do campo de formulário','<code>regua</code> 1,32:1 · <code>linha</code> 1,48:1','<code>ocre-escuro</code>: 5,4:1 papel · 3,1:1 noite','Borda quase invisível','8, WCAG 1.4.11'),
('Foco do campo','anel removido, borda laranja (2,66:1)','anel global: laranja-texto sobre claro, laranja-claro sobre noite','Estados incompletos','8'),
('Placeholder em campo claro','<code>bruma</code> 2,10:1','tinta-2: 8,1:1','Estados incompletos','8, 10'),
('Botão pressionado e inativo','não existiam','laranja-forte; inativo em régua com texto tinta-2','Estados incompletos','8'),
('Link do texto em hover','só engrossa o sublinhado','passa a noite e engrossa','Estados incompletos','8'),
('Mensagem de erro','cor de link','<code>erro</code> / <code>erro-claro</code>, sempre com texto','Erro com a cor de link','6, 11')]
adr=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{d}</td><td>{p}</td><td class="n">{k}</td></tr>' for a,b,d,p,k in ad)
caps=''.join(f'<div class="par"><figure><div class="rec" style="height:{h}px"><img src="capturas/atual-{n}.jpg" alt="{n} antes"></div><figcaption>Antes: {t} (<a href="capturas/atual-{n}.jpg">inteira</a>)</figcaption></figure><figure><div class="rec" style="height:{h}px"><img src="capturas/v2-{n}.jpg" alt="{n} depois"></div><figcaption>Depois: {t} (<a href="capturas/v2-{n}.jpg">inteira</a>)</figcaption></figure></div>' for n,t,h in [('home','home',760),('artigo','artigo',700),('newsletter','newsletter: campo, placeholder, metadado',340),('analise','análise da semana',600),('noticias','notícias',500)])
O4,O5,O6='#fb923c','#f97316','#ea580c'
v2=cab+f"""<h1>Design system v2 do gusflopes.dev: paleta menor e mais viva</h1>
<p>O v2 corta a paleta de 27 para 18 cores, todas em uso, e sobe a croma dos tons de apoio de 0,03–0,06 para 0,09–0,11. Azul-escuro <code>#0b1a33</code>, laranja <code>#f97316</code> e os claros da Shelfye não mudam, e o laranja continua nos detalhes da página inteira. Está aplicado no worktree <code>design/paleta</code> e dá para navegar em <a href="site/">site/</a> (11 páginas).</p>
<p class="mut">Esta é a segunda rodada do v2. A primeira (escalas de 10 passos, enfeites sem laranja) deixava a paleta maior e mais apagada, o contrário da sua impressão, e foi substituída.</p>{fonte}

<h2>1. A paleta inteira</h2>{blocos}

<h2>2. O que ficou mais vivo</h2>
<p class="mut">Mesmo papel, mesma luminosidade aproximada, mais croma (OKLCH). Os valores foram escolhidos olhando as capturas da seção 5, não a amostra solta.</p>
<div class="tw"><table><tr><th>Papel</th><th>Antes</th><th>Croma</th><th>Depois</th><th>Croma</th><th>Variação</th></tr>{cmpr}</table></div>

<h2>3. Estados do botão</h2>
<div class="demo" style="background:{NOITE}"><span class="bt" style="background:{O5}">Default</span><span class="bt" style="background:{O4}">Hover</span><span class="bt" style="background:{O6}">Pressed</span><span class="bt" style="background:{O5};outline:2px solid {O4};outline-offset:3px">Focus</span><span class="bt" style="background:#e6d9c8;color:#284d83">Inativo</span><span style="color:{O4};font-weight:700">Link</span><span style="color:#83b6e8">Metadado</span><span style="color:#daa75d;font-weight:700;letter-spacing:.12em;font-size:.75rem">RÓTULO</span></div>
<div class="demo" style="background:{PAPEL}"><span class="bt" style="background:{O5}">Default</span><span class="bt" style="background:{O4}">Hover</span><span class="bt" style="background:{O6}">Pressed</span><span class="bt" style="background:{O5};outline:2px solid #b53900;outline-offset:3px">Focus</span><span class="bt" style="background:#e6d9c8;color:#284d83">Inativo</span><span style="color:#b53900;font-weight:700;text-decoration:underline">Link</span><span style="color:#284d83">Texto secundário</span><span style="color:#006683;font-weight:700">Rótulo</span><span style="color:#a3123a;font-weight:600">Não deu certo. Tente de novo.</span></div>

<h2>4. Antes e depois, com o problema que cada mudança resolve</h2>
<div class="tw"><table><tr><th>O que muda</th><th>Antes</th><th>Depois</th><th>Problema da análise</th><th>Crit.</th></tr>{adr}</table></div>
<p class="mut">No código: <code>src/index.css</code> (tokens e estados), <code>InscricaoForm.tsx</code> (borda, foco e erro do campo) e 28 componentes em que só o nome da classe de cor mudou (<code>text-bruma</code> → <code>text-ceu</code>, <code>text-tinta</code> → <code>text-noite</code> etc.). Nenhum texto nem estrutura.</p>

<h2>5. No lugar: capturas antes e depois</h2>{caps}

<h2>6. Contraste de texto depois do v2</h2>
<p>Mesmas 11 páginas, mesmo método da análise. Menor par de texto visível: 5,62:1 (antes 4,92:1). Nenhum par "justo".</p>
{tabela(pairs2[:12])}

<h2>7. Em aberto, para o Gustavo decidir</h2>
<ul>
<li><b>Os tons do quadro mudaram de valor.</b> Petróleo <code>#315b6f</code> → <code>#006683</code>, areia <code>#aa9c87</code> → ocre <code>#daa75d</code>. A paleta de apoio foi aprovada em 04/10 com os valores amostrados do quadro; aqui eles ficam mais saturados que a amostra. É mudança de cor de marca e precisa do seu aval.</li>
<li><b>Ardósia, marrom e ferrugem saem.</b> O <code>PRODUCT.md</code> diz que "o que funciona no quadro é a variedade de cores". Na prática essas três nunca chegaram à página (tokens sem uso ou em 5 bordas). A variedade agora vem de quatro famílias vivas em vez de sete apagadas.</li>
<li><b>Texto secundário azul</b> (<code>#284d83</code>): é onde a página de leitura mais ganha cor (927 nós medidos). Se parecer colorido demais para texto corrido, o recuo é <code>#304d78</code> (croma 0,08).</li>
<li><b>Pêssego fundido no laranja-claro:</b> a segunda linha do título da home ficou mais viva (<code>#fb923c</code>).</li>
<li><b>Critérios do artigo não seguidos, de propósito:</b> escala de 10 passos (crit. 5; deixaria a paleta maior), laranja só para o clicável (crit. 7; contraria a marca) e nomes de função (crit. 6; os nomes continuam os da casa).</li>
<li>19 hex literais em componentes, 23 tamanhos de fonte arbitrários e o código morto (<code>globals.css</code>, <code>components/ui/</code>) não foram tocados. <code>DESIGN.md</code>, <code>PRODUCT.md</code> e o Design System publicado ainda descrevem a paleta antiga.</li>
</ul>"""
open('system-design-v2.html','w').write(page('site-paleta — design system v2 (proposta)',v2))
open('index.html','w').write(page('site-paleta — revisão visual do gusflopes.dev',f"""<h1>site-paleta</h1><p>Revisão visual do gusflopes.dev, 10/12/2026, branch <code>design/paleta</code>. Começou como revisão de paleta pelo artigo <a href="{ART}">"Color for Designers"</a> e terminou numa direção nova, depois do retorno do Gustavo.</p>
<h2>Estado atual da branch</h2><ul><li><a href="design-system-cidade.html"><b>Design system v2 "Cidade"</b></a>: painel visual (camadas, cor, tipografia, componentes) e o antigo lado a lado com o v2</li><li><a href="/site-paleta-decisoes/">As três decisões visuais</a> (fechadas em 11/12: índigo, vidro a 88%, recortes no celular)</li><li><a href="direcao-cidade.html"><b>Direção "cidade"</b></a>: o quadro original inteiro atrás da página, seções em vidro e folhas claras. Aplicada no site.</li><li><a href="site/">Site com a direção aplicada</a>: 11 páginas do build (formulário e links para fora desse conjunto não funcionam aqui)</li></ul>
<h2>Histórico</h2><ul><li><a href="analise.html">Análise do design system anterior (Pincelada)</a>: paleta, problemas, contraste WCAG medido</li><li><a href="system-design-v2.html">Paleta v2</a>: proposta intermediária sobre o Pincelada, substituída pela direção "cidade"</li><li><a href="capturas/atual-home.jpg">Captura da home antes de tudo</a></li></ul>"""))
print(len(analise),len(v2))
