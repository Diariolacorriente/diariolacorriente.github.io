import re, os, shutil, html, unicodedata
from notas import NOTAS
OUT=os.environ.get('OUT','/home/claude/web')
IMG=os.environ.get('IMG','img'); FONTS=os.environ.get('FONTS','fonts')
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
shutil.copytree(FONTS, OUT+'/fonts'); shutil.copytree(IMG, OUT+'/img')
src=open('build.py').read()
css=re.search(r'<style>(.*?)</style>', src, re.S).group(1).replace('{{','{').replace('}}','}')
css=css.replace('url(fonts/','url(/fonts/')
open(OUT+'/estilo.css','w').write(css)
SECC=['Tarapacá','Trabajo','Educación','Feminismo','Política','Debate','Memoria','Internacional','A fondo','Opinión']
def slug(s): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')
E=html.escape
def page(title, desc, body, cur, path, img=None):
    nav=''.join(f'<a href="{h}" class="{"on" if t==cur else ""}">{E(t)}</a>' for h,t in [('/','Portada')]+[(f'/seccion/{slug(s)}/',s) for s in SECC]+[('/nosotros/','Quiénes somos')])
    og=f'<meta property="og:image" content="https://diariolacorriente.github.io/img/{img}">' if img else ''
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="article">{og}
<link rel="stylesheet" href="/estilo.css"></head><body>
<header class="wrap"><div class="top"><span>IQUIQUE · TARAPACÁ</span><span>DICIEMBRE DE 2026</span></div>
<a href="/" class="mast"><span class="logo">LA CORRIENTE<small>DE TARAPACÁ</small></span><span class="lema">Periodismo crítico desde y para la clase trabajadora del norte</span></a>
<nav>{nav}</nav></header>
<main class="wrap">{body}</main>
<footer><div class="wrap"><div class="logo" style="color:#fff">LA CORRIENTE</div>
<p>Diario digital de Tarapacá. Periodismo crítico desde la clase trabajadora: independencia de clase, internacionalismo y organización desde abajo.</p>
<p>Instagram: <a href="https://www.instagram.com/diariolacorrientedetarapaca" target="_blank" rel="noopener">@diariolacorrientedetarapaca</a> · Contacto: <a href="mailto:diariolacorrientetarapaca@gmail.com">diariolacorrientetarapaca@gmail.com</a> · <a href="/nosotros/">Quiénes somos</a></p></div></footer>
<script data-goatcounter="https://lacorriente.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body></html>'''
def write(path, s):
    p=OUT+path; os.makedirs(p, exist_ok=True); open(p+'index.html','w').write(s)
kick=lambda n: f'<span class="kicker {"af" if n["seccion"]=="A fondo" else ""}">{E(n["seccion"])} · {E(n["region"])}</span>'
card=lambda n: f'<a class="card" href="/nota/{n["slug"]}/"><img src="/img/{n["img"]}" alt="" loading="lazy">{kick(n)}<h3 class="t">{E(n["titulo"])}</h3><p>{E(n["bajada"])}</p></a>'
lead=NOTAS[0]; af=next(n for n in NOTAS if n['seccion']=='A fondo'); rest=[n for n in NOTAS if n not in (lead,af)]
home=f'''<section class="lead"><a href="/nota/{lead["slug"]}/"><img src="/img/{lead["img"]}" alt="{E(lead["credito"])}"></a>
<div>{kick(lead)}<a href="/nota/{lead["slug"]}/"><h2 class="t">{E(lead["titulo"])}</h2></a><p>{E(lead["bajada"])}</p><span class="meta">{E(lead["fecha"])} · {E(lead.get("autor","Redacción La Corriente"))}</span></div></section>
<section class="afondo"><div class="wrap in"><div><div class="lbl">A FONDO</div><a href="/nota/{af["slug"]}/"><h2>{E(af["titulo"])}</h2></a><p>{E(af["bajada"])}</p><span class="meta" style="color:var(--burg)">Análisis · {E(af["fecha"])}</span></div>
<a href="/nota/{af["slug"]}/"><img src="/img/{af["img"]}" alt="{E(af["credito"])}"></a></div></section>
<div class="secthead">Últimas notas</div><section class="grid">{"".join(card(n) for n in rest)}</section>'''
write('/', page('La Corriente de Tarapacá','Diario digital de Tarapacá: periodismo crítico desde la clase trabajadora del norte.',home,'Portada','/',lead['img']))
for s in SECC:
    l=[n for n in NOTAS if n['seccion']==s or n['region']==s]
    b=f'<div class="secthead" style="margin-top:26px">{E(s)}</div>'+(f'<section class="grid">{"".join(card(n) for n in l)}</section>' if l else '<p>Pronto publicaremos notas en esta sección.</p>')
    write(f'/seccion/{slug(s)}/', page(f'{s} · La Corriente de Tarapacá', f'Notas de la sección {s}.', b, s, ''))
for n in NOTAS:
    fu=''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' if u else f'<li>{E(t)}</li>' for t,u in n['fuentes'])
    fig='' if n['img'] in n['laminas'] else f'<figure><img src="/img/{n["img"]}" alt=""><figcaption>{E(n["credito"])}</figcaption></figure>'
    tipo='' if n['tipo']==n['seccion'] else f'<span class="tipo">{E(n["tipo"])}</span>'
    cuerpo=n['cuerpo'].replace('src="img/','src="/img/')
    rel=[x for x in NOTAS if x is not n][:3]
    b=f'''<article class="art {"afd" if n["seccion"]=="A fondo" else ""}">{kick(n)}{tipo}<h1>{E(n["titulo"])}</h1><p class="bajada">{E(n["bajada"])}</p>
<div class="byline"><span class="meta">{E(n.get("autor","Redacción La Corriente"))} · {E(n["fecha"])}</span></div>{fig}{cuerpo}
<div class="secthead">En Instagram</div><div class="laminas">{"".join(f'<img src="/img/{l}" alt="Lámina publicada en Instagram" loading="lazy">' for l in n["laminas"])}</div>
<details class="fuentes"><summary>Fuentes consultadas</summary><ul>{fu}</ul></details></article>
<div class="secthead">Más notas</div><section class="grid">{"".join(card(x) for x in rel)}</section>'''
    write(f'/nota/{n["slug"]}/', page(f'{n["titulo"]} · La Corriente', n['bajada'], b, n['seccion'], '', n['img']))
ab=re.search(r"app.innerHTML = `(<article class=\"about\">.*?</article>)`;", src, re.S).group(1)
write('/nosotros/', page('Quiénes somos · La Corriente de Tarapacá','Línea editorial y forma de trabajo de La Corriente de Tarapacá.',ab,'Quiénes somos',''))
open(OUT+'/404.html','w').write(page('Página no encontrada · La Corriente','', '<p style="padding:40px 0">Esta página no existe. <a href="/" style="color:var(--red)">Volver a la portada</a>.</p>','',''))
open(OUT+'/.nojekyll','w').write('')
print(sorted(os.popen(f'cd {OUT} && find . -name index.html').read().split()))

import ig
ig.generar(NOTAS, IMG, OUT)
