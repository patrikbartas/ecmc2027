# Z docs/09-texty-web-v1.md vyrobí sandbox.html. Texty sa upravujú v .md, nie v HTML.
# Spustenie: python3 tools/texty-do-sandboxu.py
import re,html,pathlib
R=str(pathlib.Path(__file__).resolve().parent.parent)+'/'
md=open(R+'docs/09-texty-web-v1.md').read()
def inl(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'[🔴🟡]\s*\*\*\[(TEAM|CHECK)(?::\s*(.*?))?\]\*\*',lambda m:f'<mark class="{m[1].lower()}"><b>{"Tím" if m[1]=="TEAM" else "Overiť"}</b> {m[2] or "EuroVelo 6"}</mark>',t,flags=re.S)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t,flags=re.S)
    return re.sub(r'\[([^\]]+)\]\((http[^)]+)\)',r'<a href="\2">\1</a>',t)
def blocks(s):
    o=[]
    for b in re.split(r'\n\s*\n',s.strip()):
        L=b.split('\n')
        if L[0].startswith('|'):
            rows=[[c.strip() for c in l.strip('|').split('|')] for l in L if not re.match(r'^\|[-| ]+\|$',l)]
            o.append('<dl>'+''.join(f'<div><dt>{inl(a)}</dt><dd>{inl(c)}</dd></div>' for a,c in rows[1:])+'</dl>')
        elif L[0].startswith('- '):
            o.append('<ul>'+''.join(f'<li>{inl(x)}</li>' for x in re.split(r'\n?^- ',b,flags=re.M) if x)+'</ul>')
        elif re.match(r'^\*\*[^*]+\?\*\*\n',b):
            q,a=b.split('\n',1); o.append(f'<h3>{inl(q[2:-2])}</h3><p>{inl(a)}</p>')
        elif re.match(r'^\*\*Headquarters.*\n',b):
            q,a=b.split('\n',1); o.append(f'<p>{inl(q)}</p><p>{inl(a)}</p>')
        else: o.append(f'<p>{inl(b)}</p>')
    return '\n'.join(o)
body,rest=md.split('\n---\n')[1:3]
secs=re.split(r'^## \d+\. (.+)$',body,flags=re.M)[1:]
secs=list(zip(secs[::2],secs[1::2]))
intro=secs[0][1].strip().split('\n\n',1)[1]
foot=secs[-1][1]
sid=lambda t:re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
nav=''.join(f'<a href="#{sid(t)}">{t}</a>' for t,_ in secs[1:-1])
main=''.join(f'<section id="{sid(t)}"><h2>{t}</h2><div>{blocks(s)}</div></section>' for t,s in secs[1:-1])
def zoznam(nadpis):
    cast=rest.split('## '+nadpis)[1].split('\n## ')[0]
    return ''.join(f'<li>{html.escape(x)}</li>' for x in re.findall(r'^\d+\. (.+)$',cast,flags=re.M))
q,over=zoznam('Čo potrebujeme od tímu'),zoznam('Čo ešte overíme my')
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>ECMC 2027 – návrh textov</title>
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#000);--ink:light-dark(#000,#fff);--line:light-dark(#ccc,#444)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:48px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 ui-sans-serif,system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;overflow-x:clip}}
header,section,aside>div,footer{{max-width:1080px;margin:auto;padding:clamp(36px,6vw,72px) max(5vw,20px)}}
header{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:32px;align-items:center}}
.logo{{width:min(100%,240px);aspect-ratio:91.99/117.42;background:var(--ink);-webkit-mask:var(--l) center/contain no-repeat;mask:var(--l) center/contain no-repeat;--l:url(logo.svg)}}
h1,h2{{font-size:clamp(30px,4.6vw,44px);line-height:1.08;margin:0;font-weight:700;letter-spacing:-.02em;text-wrap:balance}}
h3{{font-size:17px;margin:28px 0 4px}}h3+p{{margin-top:0}}p,ul,dl{{margin:0 0 16px;max-width:64ch}}header p{{margin:16px 0 0}}
ul{{padding-left:1.1em}}a{{color:inherit;text-underline-offset:.18em}}
section{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:16px 32px;border-top:1px solid var(--line)}}
section h3:first-child{{margin-top:0}}
nav{{position:sticky;top:0;z-index:1;background:var(--bg);border-block:1px solid var(--line)}}
nav div{{display:flex;gap:20px;overflow-x:auto;scrollbar-width:none;max-width:1080px;margin:auto;padding:0 max(5vw,20px)}}nav div::-webkit-scrollbar{{display:none}}
nav a{{flex:none;padding:11px 0;font-size:15px;text-decoration:none;border-bottom:3px solid transparent}}nav a:hover,nav a[aria-current]{{border-color:var(--ink)}}
main section:first-child{{border-top:0}}
dl div{{display:grid;grid-template-columns:9.5em minmax(0,1fr);gap:16px;padding:10px 0;border-top:1px solid var(--line)}}dd{{margin:0}}
mark{{font-size:15px;line-height:1.45;padding:2px 7px;border-radius:3px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.team{{background:#b2000e;color:#fff}}.check{{background:#fece00;color:#000}}
.leg{{font-size:15px}}.leg mark{{margin-right:4px}}
aside p{{margin:16px 0 0}}nav a.team{{padding-inline:10px}}aside ol{{margin:20px 0 0;padding-left:1.4em}}aside li{{padding:4px 0}}
footer{{border-top:1px solid var(--line)}}
@media(max-width:640px){{header,section{{grid-template-columns:minmax(0,1fr)}}.logo{{width:150px}}dl div{{grid-template-columns:minmax(0,1fr);gap:0}}}}
</style></head><body>
<header><div class="logo" role="img" aria-label="ECMC 2027 Bratislava"></div><div>
<h1>European Cycle Messenger Championships 2027</h1><p><strong>Bratislava, 1–4 July 2027</strong></p>{blocks(intro)}
<p class="leg" lang="sk">Návrh textov, nie dizajn. <mark class="team"><b>Tím</b></mark> musí dodať tím. <mark class="check"><b>Overiť</b></mark> treba skontrolovať.</p></div></header>
<nav aria-label="Sections"><div>{nav}<a class="team" href="#otazky" lang="sk">Otázky pre tím</a></div></nav>
<main>{main}</main>
<footer>{blocks(foot)}</footer>
<aside id="otazky" class="team" lang="sk"><div><h2>Čo potrebujeme od tímu</h2><p><strong>Interná poznámka, na web nepôjde.</strong> Bez prvých štyroch vecí to nemôže ísť sponzorom.</p><ol>{q}</ol></div></aside>
<aside class="check" lang="sk"><div><h2>Čo ešte overíme my</h2><p><strong>Interná poznámka, na web nepôjde.</strong> Od tímu tu netreba nič, ale ak niekto odpoveď vie, napíšte.</p><ol>{over}</ol></div></aside>
<script>
// Podčiarkne v lište sekciu, v ktorej práve si, a na telefóne ju posunie do záberu
const bar=document.querySelector('nav div'),links=[...bar.children],parts=links.map(a=>document.querySelector(a.hash));
let now;
function mark(){{
  const end=innerHeight+scrollY>=document.documentElement.scrollHeight-2;
  let i=-1; parts.forEach((p,k)=>{{if(p.getBoundingClientRect().top<80)i=k}}); if(end)i=parts.length-1;
  if(i===now)return; now=i;
  links.forEach((a,k)=>k===i?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));
  bar.scrollTo({{left:i<0?0:links[i].offsetLeft-bar.offsetLeft-20}});
}}
addEventListener('scroll',mark,{{passive:true}});addEventListener('resize',mark);mark();
</script>
</body></html>'''
open(R+'sandbox.html','w').write(page)
print(page.count('<mark class="team"')-1,page.count('<mark class="check"')-1,q.count('<li>'),over.count('<li>'),[t for t,_ in secs],'**' in page.split('</style>')[1])
