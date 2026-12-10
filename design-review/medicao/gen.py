import json,re,html
css=open('../src/index.css').read().split('\n')
toks=[]
for i,l in enumerate(css,1):
    m=re.match(r'\s*--color-([a-z0-9-]+):\s*(#[0-9a-fA-F]{6});\s*(?:/\*\s*(.*?)\s*\*/)?',l)
    if m: toks.append((m.group(1),m.group(2).lower(),i,m.group(3) or ''))
uso={'noite':'bg×16, text×6','noite-2':'bg×1','linha':'border×6','quadro':'sem uso','ceu':'sem uso','petroleo':'text×26, bg×7, border×5','petroleo-claro':'sem uso','ardosia':'border×5','ardosia-clara':'sem uso','areia':'text×5','marrom':'sem uso','marrom-escuro':'sem uso','ferrugem':'sem uso','campo':'bg×5','nevoa':'text×22 + body','bruma':'text×15','papel':'bg×27','papel-tom':'sem uso (só hex literal)','papel-2':'bg×1 + code','regua':'border×30','tinta':'text×75','tinta-2':'text×66','laranja':'border×41, bg×15, 13 regras CSS','laranja-claro':'text×15','pessego':'text×9','laranja-fundo':'text×49','laranja-tinta':'sem uso'}
def L(h):
    f=lambda v:(v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4)
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)];return .2126*f(r)+.7152*f(g)+.0722*f(b)
ink=lambda h:'#0b1a33' if L(h)>0.3 else '#fff'
sw=''.join(f'<div class="sw{" dead" if "sem uso" in uso[n] else ""}"><div class="chip" style="background:{h};color:{ink(h)}">{h}</div><b>{n}</b><span>index.css:{i}</span><span>{uso[n]}</span></div>' for n,h,i,c in toks)
pairs=json.load(open('medicao/pairs.json'))

rows=''
for o in pairs:
    if 'sr-only' in o['samples'][0]['cls'] and o['cr']<3: continue
    need=3 if o['large'] else 4.5
    st='ok' if o['cr']>=need+0.5 else ('justo' if o['cr']>=need else 'falha')
    rows+=f'<tr class="{st}"><td><span class="ab" style="background:{o["bg"]};color:{o["fg"]}">Aa</span></td><td>{o["fgName"]}<br><code>{o["fg"]}</code></td><td>{o["bgName"]}<br><code>{o["bg"]}</code></td><td class="n">{o["cr"]:.2f}:1</td><td>{"≥3 (grande)" if o["large"] else "≥4,5"}</td><td>{st}</td><td class="n">{o["n"]}</td><td class="n">{o["minPx"]:.0f}px</td><td class="s">{html.escape(o["samples"][0]["t"][:34])}</td></tr>'
T={n:h for n,h,_,_ in toks}
cr=lambda a,b:(max(L(a),L(b))+.05)/(min(L(a),L(b))+.05)
nt=[('regua','papel','borda de input claro','InscricaoForm.tsx:154',3),('linha','noite','borda de input escuro','InscricaoForm.tsx:154',3),('regua','campo','fio sobre creme','index.css:41',3),('ardosia','papel','régua forte','index.css:28',3),('laranja','papel','filete/marca (não-texto)','index.css:128',3),('laranja','campo','filete em-tres-linhas','index.css:376',3),('laranja-claro','noite','anel de foco','index.css:100',3),('laranja-fundo','papel','anel de foco no papel','index.css:105',3),('laranja-fundo','campo','link sobre creme','index.css:324',4.5),('laranja-fundo','papel-2','link dentro de code','index.css:40',4.5),('bruma','noite-2','placeholder em tela','index.css:109',4.5),('papel-tom','papel','degrau de superfície','index.css:39',None),('campo','papel','degrau de superfície','index.css:34',None),('noite-2','noite','degrau de superfície','index.css:20',None)]
nrows=''
for a,b,what,ev,need in nt:
    c=cr(T[a],T[b]);st='—' if need is None else ('ok' if c>=need else 'falha')
    nrows+=f'<tr class="{st if st!="—" else ""}"><td><span class="ab" style="background:{T[b]};border:3px solid {T[a]}">&nbsp;&nbsp;</span></td><td>{a} <code>{T[a]}</code></td><td>{b} <code>{T[b]}</code></td><td class="n">{c:.2f}:1</td><td>{"—" if need is None else "≥"+str(need).replace(".",",")}</td><td>{st}</td><td>{what}</td><td><code>{ev}</code></td></tr>'
ds=[('Laranja de marca','#f97316 (index.css:44)','#fe8c00 (orange-500)'),('Chão escuro','#0b1a33 noite','#0f2541 / #020617 (slate)'),('Claro','#fff8f2 papel + #fdeed9 campo, em todo o site','#f5f5f0, só em /insights'),('Serifa','Literata 600','Cormorant Garamond 700'),('Sans','Hanken Grotesk','Plus Jakarta Sans'),('Raio','0 em tudo (1 rounded-full)','12px cards, 8px botões, pílulas'),('Cartão','campo chapado, fio laranja 3px no topo','translúcido + blur + borda laranja 2px + glow'),('Sombra','nenhuma','glow laranja em 3 níveis'),('Tokens shadcn','código morto (styles/globals.css não é importado)','publicados como tokens vivos (~70)'),('Espaçamento','gutter 16/24, seção 64/96 (DESIGN.md)','vazio (spacing.tokens = [])')]
dsr=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in ds)
page=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>site-paleta — análise do design system atual (parcial)</title>
<style>
:root{{--bg:#fbfaf8;--fg:#16202e;--mut:#56627a;--line:#d9d4cc;--card:#fff;--ok:#1a6b3c;--warn:#8a5a00;--bad:#a3201a}}
@media(prefers-color-scheme:dark){{:root{{--bg:#10151d;--fg:#e6eaf0;--mut:#9aa6ba;--line:#2c3644;--card:#171e29;--ok:#6fcf97;--warn:#e8b64c;--bad:#ff8a80}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}}
main{{max-width:1080px;margin:0 auto;padding:40px 20px 80px}}h1{{font-size:2rem;line-height:1.2;margin:0 0 8px;text-wrap:balance}}h2{{margin:56px 0 12px;font-size:1.35rem}}h3{{margin:0 0 4px;font-size:1.05rem}}
p{{max-width:70ch}}.mut{{color:var(--mut)}}code{{font:0.85em ui-monospace,monospace}}
.aviso{{border:2px solid var(--bad);padding:16px 20px;background:var(--card);margin:24px 0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}
.sw{{background:var(--card);border:1px solid var(--line);font-size:.8rem;display:flex;flex-direction:column}}.sw b,.sw span{{padding:0 8px}}.sw span{{color:var(--mut)}}.sw span:last-child{{padding-bottom:8px}}
.chip{{height:64px;display:flex;align-items:flex-end;padding:6px 8px;font:0.75rem ui-monospace,monospace}}.sw.dead{{border:2px dashed var(--bad)}}.sw.dead span:last-child{{color:var(--bad);font-weight:700}}a{{color:inherit}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:.85rem;font-variant-numeric:tabular-nums}}th,td{{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line);vertical-align:top}}th{{color:var(--mut);font-weight:600}}
td.n{{text-align:right;white-space:nowrap}}td.s{{color:var(--mut)}}.ab{{display:inline-block;padding:4px 10px;font:700 1rem Georgia,serif}}
tr.ok td:nth-child(6){{color:var(--ok)}}tr.justo td:nth-child(6){{color:var(--warn);font-weight:700}}tr.falha td:nth-child(6){{color:var(--bad);font-weight:700}}
.p{{background:var(--card);border:1px solid var(--line);padding:14px 18px;margin:10px 0}}.g{{font-size:.75rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase}}.g.a{{color:var(--bad)}}.g.m{{color:var(--warn)}}.g.b{{color:var(--mut)}}
.shots{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}}.shots img{{width:100%;height:320px;object-fit:cover;object-position:top;border:1px solid var(--line)}}
</style></head><body><main>
<p class="mut"><a href="index.html">site-paleta</a> · 10/12/2026 · branch <code>design/paleta</code> @ <code>2cd8ef7</code></p>
<h1>Design system atual do gusflopes.dev: paleta extraída e contraste medido</h1>
<div class="aviso"><b>Análise parcial.</b> O artigo de referência (post 2130374365435060500 no X) não pôde ser lido: a API do X respondeu <code>402 credits depleted</code> e a página pública também devolveu 402. Nada aqui usa os critérios do artigo. Esta página traz só o que é medido: tokens, uso, contraste WCAG e divergência com o Design System publicado. A crítica pelos critérios do artigo e o <code>system-design-v2.html</code> ficam para depois da leitura.</div>

<h2>1. Paleta real ({len(toks)} tokens de cor, <code>src/index.css:19-49</code>)</h2>
<p class="mut">Tracejado = token declarado e sem nenhum uso em <code>src/</code>. O site tem um tema só: chão azul-escuro (<code>noite</code>) alternando com seções claras (<code>papel</code>, <code>campo</code>). Não há alternância claro/escuro: <code>.dark</code> só existe em <code>src/styles/globals.css</code>, que nenhum arquivo importa.</p>
<div class="grid">{sw}</div>
<p class="mut">Fora dos tokens: <code>#1a2740</code> é a cor do corpo de leitura, literal em <code>index.css:277</code> (o DESIGN.md chama de <code>corpo-papel</code>, mas o token não existe). <code>tinta</code> e <code>noite</code> têm o mesmo valor (<code>#0b1a33</code>).</p>

<h2>2. Tipografia, espaço e forma</h2>
<div class="tw"><table><tr><th>Item</th><th>Valor no site</th><th>Evidência</th></tr>
<tr><td>Serifa (títulos e leitura)</td><td>Literata Variable, 600 em h1–h3; leitura 1,0625→1,125rem / 1,72</td><td><code>index.css:15, 69-73, 273</code></td></tr>
<tr><td>Sans (UI)</td><td>Hanken Grotesk Variable; rótulo 0,75rem / 700 / 0,12em caixa alta</td><td><code>index.css:14, 119</code></td></tr>
<tr><td>Mono</td><td>JetBrains Mono Variable; código 0,82rem</td><td><code>index.css:16</code></td></tr>
<tr><td>Escala de tamanhos</td><td>23 tamanhos arbitrários distintos em <code>text-[…]</code> (de 0,8rem a 3,1rem), além da escala do Tailwind; ex.: 2rem, 2,1rem, 2,15rem, 2,2rem, 2,25rem, 2,3rem, 2,4rem convivem</td><td>grep em <code>src/components</code>, <code>src/pages</code></td></tr>
<tr><td>Raio</td><td>0 em tudo; 2px no code inline; 1 <code>rounded-full</code></td><td><code>DESIGN.md</code> (rounded), grep</td></tr>
<tr><td>Espaçamento</td><td>gutter 16/24px, seção 64/96px, coluna de leitura 40rem, container 80rem. Só documentado, sem token</td><td><code>DESIGN.md</code> (spacing)</td></tr>
<tr><td>Componentes próprios</td><td>.botao, .acao, .rotulo, .marca, .capitulo, .fio, .fio-vivo, .cartao, .tela, .margem, .leitura, .pular</td><td><code>index.css:116-500</code></td></tr>
<tr><td>Componentes mortos</td><td>46 arquivos em <code>src/components/ui/</code> (shadcn) sem nenhum import no site</td><td>grep de imports</td></tr></table></div>

<h2>3. Contraste WCAG de texto, medido no site buildado</h2>
<p class="mut">Método: build de produção, Chrome headless a 1440px, script que percorre todo nó de texto visível, compõe a cor sobre o primeiro fundo opaco dos ancestrais e calcula a razão WCAG 2.x. 12 páginas (home, notícias, 1 notícia, análise, 1 análise, artigos, 1 artigo, radar, ferramentas, sobre, newsletter). "Justo" = passa com menos de 0,5 de folga. Não cobre hover, foco, placeholder, blocos <code>pre</code> nem texto sobre imagem.</p>
<div class="tw"><table><tr><th></th><th>Texto</th><th>Fundo</th><th>Razão</th><th>Mínimo AA</th><th>Estado</th><th>Nós</th><th>Menor</th><th>Exemplo</th></tr>{rows}</table></div>
<p><b>Resultado:</b> nenhum par de texto visível falha AA. O mais apertado é <code>laranja-fundo</code> sobre <code>papel</code> (4,92:1), usado em 86+ nós, alguns a 12px.</p>

<h2>4. Não-texto, estados e degraus de superfície (calculado dos tokens)</h2>
<div class="tw"><table><tr><th></th><th>Frente</th><th>Fundo</th><th>Razão</th><th>Mínimo</th><th>Estado</th><th>Onde</th><th>Evidência</th></tr>{nrows}</table></div>

<h2>5. Problemas medidos, por gravidade</h2>
<p class="mut">Sem o critério do artigo: cada item cita só o que foi medido e, quando há, o critério WCAG.</p>
<div class="p"><span class="g a">Alta</span><h3>O Design System publicado descreve outro site</h3>O artifact "Gusflopes.dev Design System" documenta a versão anterior (React/Vite, slate, glow). Fontes, laranja, azul, raios, cartões e sombras divergem do que o site faz hoje (tabela na seção 6). Quem construir a partir dele gera peças fora da marca atual.</div>
<div class="p"><span class="g a">Alta</span><h3>Borda dos campos de formulário abaixo de 3:1 (WCAG 1.4.11)</h3><code>src/components/InscricaoForm.tsx:154</code>: <code>border-regua</code> sobre <code>bg-papel</code> = 1,32:1; <code>border-linha</code> sobre noite (fundo transparente) = 1,48:1. O limite do campo de e-mail é quase invisível nos dois contextos.</div>
<div class="p"><span class="g m">Média</span><h3>9 de 27 tokens de cor nunca são usados</h3><code>quadro</code>, <code>ceu</code>, <code>petroleo-claro</code>, <code>ardosia-clara</code>, <code>marrom</code>, <code>marrom-escuro</code>, <code>ferrugem</code>, <code>papel-tom</code>, <code>laranja-tinta</code> (<code>index.css:23-49</code>). A "paleta de apoio do quadro" existe no arquivo, não na página. <code>tinta</code> duplica <code>noite</code>.</div>
<div class="p"><span class="g m">Média</span><h3>Laranja de texto sem folga nos claros secundários</h3><code>laranja-fundo</code> (#c2410c): 4,92 no papel, 4,67 no papel-tom, 4,54 no campo, 4,23 no papel-2 (falha). O substituto previsto, <code>laranja-tinta</code>, nunca é aplicado. Um link dentro de <code>code</code> inline ou sobre creme fica no limite ou abaixo.</div>
<div class="p"><span class="g m">Média</span><h3>Valores fora do sistema</h3>19 hex literais em componentes (<code>TechRadarPage.tsx:84,142-149</code>, <code>DiagnosticoPerfil.tsx:128</code>, <code>NewsletterCta.tsx:12</code>, <code>Themes.tsx:6</code>, <code>ArtigoPage.tsx:37</code>), incluindo <code>#f3ece6</code>, que não é token; a cor do corpo de leitura <code>#1a2740</code> é literal (<code>index.css:277</code>); 23 tamanhos de fonte arbitrários.</div>
<div class="p"><span class="g b">Baixa</span><h3>Código morto com tokens de outra paleta</h3><code>src/styles/globals.css</code> (198 linhas, tokens shadcn em oklch, <code>.dark</code>) não é importado; 46 componentes em <code>src/components/ui/</code> também não. O Design System publicado ainda lista esses ~70 tokens como vivos.</div>
<div class="p"><span class="g b">Baixa</span><h3>Degraus de superfície quase iguais e comentários desatualizados</h3>papel-tom/papel 1,05; campo/papel 1,08; noite-2/noite 1,19. Comentários do CSS com razão diferente da medida: petróleo sobre papel "6,4" (medido 6,99), névoa "11" (11,77), bruma "7,4" (7,85), ardósia-clara "5,8" (5,67).</div>

<h2>6. Site × Design System publicado</h2>
<div class="tw"><table><tr><th>Aspecto</th><th>Site hoje (código)</th><th>Design System publicado (tokens.json / README)</th></tr>{dsr}</table></div>
<p class="mut">O <code>DESIGN.md</code> do repositório ("Pincelada") bate com o código; o artifact do Design System é que ficou para trás (migrado em 19/09/2026 da versão anterior).</p>

<h2>7. Capturas do estado atual</h2>
<div class="shots"><a href="capturas/atual-home.jpg"><img src="capturas/atual-home.jpg" alt="Home atual"></a><a href="capturas/atual-noticias.jpg"><img src="capturas/atual-noticias.jpg" alt="Notícias atual"></a><a href="capturas/atual-artigo.jpg"><img src="capturas/atual-artigo.jpg" alt="Artigo atual"></a><a href="capturas/atual-analise.jpg"><img src="capturas/atual-analise.jpg" alt="Análise da semana atual"></a></div>
</main></body></html>'''
open('analise.html','w').write(page)
open('index.html','w').write('''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>site-paleta — revisão da paleta do gusflopes.dev</title><style>body{font:17px/1.6 system-ui,sans-serif;max-width:680px;margin:48px auto;padding:0 20px;background:#fbfaf8;color:#16202e}@media(prefers-color-scheme:dark){body{background:#10151d;color:#e6eaf0}a{color:#fb923c}}li{margin:8px 0}.b{border:2px solid #a3201a;padding:12px 16px}</style></head><body><h1>site-paleta</h1><p>Revisão da paleta e do design system do gusflopes.dev. 10/12/2026, branch <code>design/paleta</code>.</p><p class="b"><b>Parcial:</b> o artigo de referência não pôde ser lido (X API: 402, créditos esgotados). O v2 e o site revisado não foram feitos.</p><ul><li><a href="analise.html">Análise do design system atual</a> (paleta, uso, contraste WCAG medido, divergência com o Design System publicado)</li><li>system-design-v2.html: pendente da leitura do artigo</li><li>Capturas do estado atual: <a href="capturas/atual-home.jpg">home</a>, <a href="capturas/atual-noticias.jpg">notícias</a>, <a href="capturas/atual-artigo.jpg">artigo</a>, <a href="capturas/atual-analise.jpg">análise</a></li></ul></body></html>''')
print(len(page))
