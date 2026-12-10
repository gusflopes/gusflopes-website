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
analise=cab+f'''<h1>Design system atual do gusflopes.dev: paleta, contraste e os 15 critérios do artigo</h1>
<p>O site passa no contraste de texto e na dosagem de cor, e falha em três pontos de sistema: o laranja faz o papel de ação e de enfeite ao mesmo tempo, os controles não têm todos os estados, e a paleta tem tons avulsos em vez de escalas. A proposta de correção está em <a href="system-design-v2.html">system-design-v2.html</a>.</p>{fonte}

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
{P('a','Alta','O laranja é a cor de ação e também a cor de enfeite',
'''<ul><li>Laranja 500 aparece em 13 regras de <code>index.css</code>. Quatro são ação ou foco (<code>.botao</code> :235, <code>.pular</code> :197, seleção :91, cursor :110). Nove são enfeite: <code>.marca</code> :130, <code>.capitulo</code> :141, <code>.fio</code> :146, <code>.fio-vivo</code> :154, filete do h2 :307, marca da fonte :349, topo do resumo :376, citação :425, topo do código :448.</li><li>Nos componentes, <code>border-laranja</code> aparece 41 vezes e <code>border-t-laranja</code> 10.</li><li>Os marcadores de lista usam <code>laranja-fundo</code> (:404), a mesma cor dos links do texto (:324).</li><li>A segunda linha do título da home é laranja (<code>text-pessego</code>, <code>Hero.tsx:30</code>) e não é clicável.</li></ul>Resultado: a cor não diz ao leitor o que é clicável.''','7 (uma cor só para o que é clicável) e 3 (cada cor com um motivo).')}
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
O={50:'#fff7ed',100:'#ffedd5',200:'#fed7aa',300:'#fdba74',400:'#fb923c',500:'#f97316',600:'#ea580c',700:'#c2410c',800:'#9a3412',900:'#7c2d12'}
A={50:'#f3f7fc',100:'#e5ecf6',200:'#c9d6e6',300:'#9fb0c6',400:'#7f94b1',500:'#5f7698',600:'#3d4e68',700:'#22385c',800:'#13284d',900:'#0b1a33'}
R={50:'#fff8f2',100:'#f9f2ec',200:'#eee7e1',300:'#e6d9c8',400:'#cbbba5',500:'#aa9c87',600:'#907a5f',700:'#67553c',800:'#50372a',900:'#291d0b'}
old={v:k for k,v in T.items()}
def esc(S,novo): return '<div class="esc">'+''.join(chip(v,f'<b>{k}</b>{v}<span>{("novo" if k in novo else old.get(v,""))}</span>') for k,v in S.items())+'</div>'
PAPEL,CAMPO,NOITE=R[50],'#fdeed9',A[900]
def c(a,b): return f'{cr(a,b):.1f}'.replace('.',',')
sem=[('Superfície base (escuro)','noite','azul-900',A[900],'—'),('Superfície elevada (escuro)','noite-2','azul-800',A[800],'—'),('Superfície base (claro)','papel','areia-50',R[50],'—'),('Superfície aninhada (claro)','papel-tom','areia-100',R[100],'—'),('Superfície rebaixada (código)','papel-2','areia-200',R[200],'—'),('Superfície de destaque','campo','fora das escalas','#fdeed9','—'),
('Título sobre claro','tinta','azul-900',A[900],f'{c(A[900],PAPEL)}:1 papel'),('Corpo de leitura','corpo (novo token)','entre azul-800 e 900','#1a2740',f'{c("#1a2740",PAPEL)}:1 papel'),('Texto secundário sobre claro','tinta-2','azul-600',A[600],f'{c(A[600],PAPEL)}:1 papel · {c(A[600],CAMPO)}:1 campo'),('Texto sobre escuro','nevoa','azul-200',A[200],f'{c(A[200],NOITE)}:1'),('Metadado sobre escuro','bruma','azul-300',A[300],f'{c(A[300],NOITE)}:1'),('Metadado quente sobre escuro','areia','areia-500',R[500],f'{c(R[500],NOITE)}:1'),
('Fio decorativo (claro)','regua','areia-300',R[300],'decorativo'),('Fio decorativo (escuro)','linha','azul-700',A[700],'decorativo'),('Borda de controle','controle (novo token)','areia-600',R[600],f'{c(R[600],PAPEL)}:1 papel · {c(R[600],CAMPO)}:1 campo · {c(R[600],NOITE)}:1 noite'),('Régua forte','ardosia','azul-500',A[500],f'{c(A[500],PAPEL)}:1 papel'),
('Apoio (rótulo, metadado, marca)','petroleo','fora das escalas','#315b6f',f'{c("#315b6f",PAPEL)}:1 papel'),
('Ação: fundo do botão','laranja','laranja-500',O[500],f'texto azul-900 {c(A[900],O[500])}:1'),('Ação: hover','laranja-claro','laranja-400',O[400],f'texto azul-900 {c(A[900],O[400])}:1'),('Ação: pressed','(novo)','laranja-600',O[600],f'texto azul-900 {c(A[900],O[600])}:1'),('Ação: inativo','(novo)','areia-400 + areia-700',R[400],f'{c(R[700],R[400])}:1'),('Ação: link e foco sobre escuro','laranja-claro','laranja-400',O[400],f'{c(O[400],NOITE)}:1'),('Ação: link e foco sobre claro','laranja-fundo','laranja-800 (era 700)',O[800],f'{c(O[800],PAPEL)}:1 papel · {c(O[800],CAMPO)}:1 campo · {c(O[800],R[200])}:1 papel-2'),('Ação: link em hover sobre claro','(novo)','laranja-900',O[900],f'{c(O[900],PAPEL)}:1 papel'),
('Erro sobre claro','erro (novo token)','fora das escalas','#a3123a',f'{c("#a3123a",PAPEL)}:1 papel · {c("#a3123a",CAMPO)}:1 campo'),('Erro sobre escuro','erro-claro (novo token)','fora das escalas','#ffa3b1',f'{c("#ffa3b1",NOITE)}:1')]
semr=''.join(f'<tr><td><span class="ab" style="background:{h};border:1px solid var(--line)">&nbsp;&nbsp;</span></td><td>{f}</td><td><code>{n}</code></td><td>{s}</td><td><code>{h}</code></td><td>{k}</td></tr>' for f,n,s,h,k in sem)
ad=[('Marca decorativa (quadrado, filete de capítulo e de h2, citação, marcador de lista)','laranja-500 <code>#f97316</code>; marcador em <code>#c2410c</code>','petróleo sobre claro, areia-500 sobre escuro (variável <code>--marca</code>)','Laranja como enfeite','7, 3'),
('Link e foco sobre claro (<code>laranja-fundo</code>)','<code>#c2410c</code>: 4,9 / 4,5 / 4,2:1','laranja-800 <code>#9a3412</code>: 6,9 / 6,4 / 6,0:1','Laranja de texto sem folga','10'),
('Borda do campo de formulário','<code>regua</code> 1,32:1 · <code>linha</code> 1,48:1','<code>controle</code> (areia-600): 3,9:1 papel · 4,2:1 noite','Borda quase invisível','8, WCAG 1.4.11'),
('Foco do campo','anel removido, borda laranja-500 (2,66:1)','anel global: laranja-800 sobre claro, laranja-400 sobre escuro','Estados incompletos','8'),
('Placeholder em campo claro','<code>bruma</code> 2,10:1','azul-600: 8,0:1','Estados incompletos','8, 10'),
('Botão pressionado','não existia','laranja-600','Estados incompletos','8'),
('Botão inativo','não existia','areia-400 com texto areia-700','Estados incompletos','8'),
('Link do texto em hover e ativo','só engrossa o sublinhado','laranja-900 no hover, azul-900 no clique','Estados incompletos','8'),
('Mensagem de erro','cor de link (<code>laranja-fundo</code> / <code>laranja-claro</code>)','<code>erro</code> <code>#a3123a</code> / <code>erro-claro</code> <code>#ffa3b1</code>','Erro com a cor de link','6, 11'),
('Corpo de leitura','<code>#1a2740</code> literal','token <code>corpo</code>, mesmo valor','Tons avulsos','5'),
('Tokens sem uso','9 de 27','6 removidos (<code>quadro</code>, <code>ceu</code>, <code>petroleo-claro</code>, <code>ardosia-clara</code>, <code>ferrugem</code>, <code>laranja-tinta</code>); <code>marrom</code>, <code>marrom-escuro</code> e <code>papel-tom</code> viram passos da escala areia','Tons avulsos','3, 5'),
('Escalas','nenhuma','laranja, azul e areia com 10 passos; os nomes antigos apontam para um passo','Tons avulsos','5')]
adr=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{d}</td><td>{p}</td><td class="n">{k}</td></tr>' for a,b,d,p,k in ad)
caps=''.join(f'<div class="par"><figure><div class="rec" style="height:{h}px"><img src="capturas/atual-{n}.jpg" alt="{n} antes"></div><figcaption>Antes: {t} (<a href="capturas/atual-{n}.jpg">inteira</a>)</figcaption></figure><figure><div class="rec" style="height:{h}px"><img src="capturas/v2-{n}.jpg" alt="{n} depois"></div><figcaption>Depois: {t} (<a href="capturas/v2-{n}.jpg">inteira</a>)</figcaption></figure></div>' for n,t,h in [('newsletter','newsletter: borda do campo, placeholder, marca da edição',340),('home','home: filetes de capítulo, marcas e links',700),('artigo','artigo: links, filetes de h2 e marcadores',700),('analise','análise da semana',600),('noticias','notícias',500)])
v2=cab+f'''<h1>Design system v2 do gusflopes.dev: proposta para avaliar</h1>
<p>O v2 mantém a identidade (azul-escuro, papel quente, laranja, Literata e Hanken) e muda o que a <a href="analise.html">análise</a> apontou: o laranja passa a ser só ação, os controles ganham todos os estados e os tons passam a sair de três escalas. Está aplicado no worktree <code>design/paleta</code> em dois arquivos (<code>src/index.css</code> e <code>src/components/InscricaoForm.tsx</code>), sem mudar estrutura nem texto. Dá para navegar em <a href="site/">site/</a> (11 páginas).</p>{fonte}

<h2>1. Três escalas e uma cor de apoio</h2>
<p class="mut">Cada passo mostra o nome antigo que hoje tem aquele valor; "novo" é passo que não existia. Dos 30 passos, 9 são novos.</p>
<h3>Laranja: marca e ação</h3>{esc(O,{50,100,200,600,900})}<p class="mut">É a escala orange do Tailwind, de onde o site já tirava 5 passos.</p>
<h3>Azul: neutro frio</h3>{esc(A,{50,100,400,500})}<p class="mut">Passos 400 e 500 calculados em OKLCH no matiz 258 para preencher o salto entre <code>bruma</code> (L 0,75) e <code>tinta-2</code> (L 0,42).</p>
<h3>Areia: neutro quente</h3>{esc(R,{400,700,900})}
<h3>Fora das escalas</h3><div class="esc" style="grid-template-columns:repeat(5,1fr)">{chip('#315b6f','<b>petróleo</b>#315b6f<span>apoio</span>')}{chip('#fdeed9','<b>campo</b>#fdeed9<span>destaque</span>')}{chip('#1a2740','<b>corpo</b>#1a2740<span>leitura</span>')}{chip('#a3123a','<b>erro</b>#a3123a<span>novo</span>')}{chip('#ffa3b1','<b>erro-claro</b>#ffa3b1<span>novo</span>')}</div>
<p class="mut">O vermelho de erro fica no matiz 14 (o laranja-800 está no 37) para não se confundir com link. Mesmo assim o erro sempre leva texto.</p>

<h2>2. Papéis: qual tom faz o quê</h2>
<div class="tw"><table><tr><th></th><th>Função</th><th>Token no site</th><th>Passo</th><th>Valor</th><th>Contraste medido</th></tr>{semr}</table></div>
<p class="mut">Os nomes das classes continuam os de hoje (<code>text-tinta-2</code>, <code>bg-papel</code>…) para não mexer em mais de 400 usos. Renomear para nomes de função é um passo seguinte, descrito em "Em aberto".</p>

<h2>3. Estados do botão</h2>
<div class="demo" style="background:{A[900]}"><span class="bt" style="background:{O[500]}">Default</span><span class="bt" style="background:{O[400]}">Hover</span><span class="bt" style="background:{O[600]}">Pressed</span><span class="bt" style="background:{O[500]};outline:2px solid {O[400]};outline-offset:3px">Focus</span><span class="bt" style="background:{R[400]};color:{R[700]}">Inativo</span></div>
<div class="demo" style="background:{R[50]}"><span class="bt" style="background:{O[500]}">Default</span><span class="bt" style="background:{O[400]}">Hover</span><span class="bt" style="background:{O[600]}">Pressed</span><span class="bt" style="background:{O[500]};outline:2px solid {O[800]};outline-offset:3px">Focus</span><span class="bt" style="background:{R[400]};color:{R[700]}">Inativo</span><span style="color:{O[800]};font-weight:700;text-decoration:underline">Link</span><span style="color:{O[900]};font-weight:700;text-decoration:underline;text-decoration-thickness:2px">Link hover</span><span style="color:#a3123a;font-weight:600">Não deu certo. Tente de novo.</span></div>
<p class="mut">Cada estado está um passo acima ou abaixo na escala laranja (crit. 8).</p>

<h2>4. Antes e depois, com o problema que cada mudança resolve</h2>
<div class="tw"><table><tr><th>O que muda</th><th>Antes</th><th>Depois</th><th>Problema da análise</th><th>Crit.</th></tr>{adr}</table></div>

<h2>5. No lugar: capturas antes e depois</h2>
<p class="mut">Mesma página, mesma largura (1440px). A mudança é discreta de propósito: os pontos a olhar estão na legenda.</p>
{caps}

<h2>6. Contraste de texto depois do v2</h2>
<p>Mesmas 11 páginas, mesmo método. O par mais apertado passou de 4,92:1 para 6,19:1 (texto escuro sobre o botão laranja); nenhum par fica "justo".</p>
{tabela(pairs2[:12])}

<h2>7. Em aberto, para o Gustavo decidir</h2>
<ul>
<li><b>Tirar o laranja dos enfeites é a mudança mais visível e a mais discutível.</b> O <code>DESIGN.md</code> diz "laranja em detalhes por toda a página". Se preferir manter, basta trocar <code>--marca</code> de volta para laranja em <code>index.css</code>; o resto do v2 não depende disso.</li>
<li><b>Fios laranja dos cartões e seções</b> (<code>.fio</code>, <code>border-laranja</code>, 51 usos) ficaram como estão: são a assinatura da Pincelada e a maioria está em cartões clicáveis. Pelo critério 7, os que não são clicáveis deveriam mudar também.</li>
<li><b>Segunda linha do título da home em pêssego</b> (<code>Hero.tsx:30</code>): é laranja num título, contra o critério 7. Não mexi porque é direção de marca.</li>
<li><b>Nomes de função</b> (crit. 6): o v2 acrescenta <code>controle</code>, <code>corpo</code>, <code>erro</code> e <code>--marca</code>, mas mantém <code>noite</code>, <code>bruma</code> etc. Renomear tudo (<code>superficie-base</code>, <code>texto-secundario</code>…) é mecânico e toca todos os componentes.</li>
<li><b>Link laranja-800</b> é mais escuro e menos vivo que o 700. Se parecer apagado no lugar, a alternativa é manter o 700 no papel e usar o 800 só sobre campo e papel-2.</li>
<li><b>19 hex literais</b> em componentes, os 23 tamanhos de fonte arbitrários e o código morto (<code>globals.css</code>, <code>components/ui/</code>) não foram tocados.</li>
<li><b>O Design System publicado</b> continua descrevendo o site antigo; atualizar o artifact é um trabalho à parte.</li>
</ul>'''
open('system-design-v2.html','w').write(page('site-paleta — design system v2 (proposta)',v2))
open('index.html','w').write(page('site-paleta — revisão da paleta do gusflopes.dev',f'''<h1>site-paleta</h1><p>Revisão da paleta e do design system do gusflopes.dev pelos critérios do artigo <a href="{ART}">"Color for Designers"</a> (Isaac, @isaacdsign). 10/12/2026, branch <code>design/paleta</code>.</p>
<ul><li><a href="analise.html">Análise do design system atual</a>: paleta real, problemas por gravidade, contraste WCAG medido</li><li><a href="system-design-v2.html">Design system v2</a>: tokens novos, antes e depois, justificativa</li><li><a href="site/">Site revisado</a>: 11 páginas do build com o v2 aplicado (formulário e links para fora desse conjunto não funcionam aqui)</li>
<li>Capturas: {" · ".join(f'<a href="capturas/atual-{n}.jpg">{n} antes</a> / <a href="capturas/v2-{n}.jpg">depois</a>' for n in ["home","noticias","artigo","analise","newsletter"])} · <a href="capturas/atual-home-cinza.jpg">home em cinza</a></li></ul>'''))
print(len(analise),len(v2))
