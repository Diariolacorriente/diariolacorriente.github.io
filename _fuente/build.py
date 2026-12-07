import json
from notas import NOTAS
data = json.dumps(NOTAS, ensure_ascii=False).replace('<', '\\u003c')
html = r'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>La Corriente de Tarapacá</title>
<style>
@font-face{font-family:Anton;src:url(fonts/anton-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Oswald;font-weight:500;src:url(fonts/oswald-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:Oswald;font-weight:700;src:url(fonts/oswald-latin-700-normal.woff2) format("woff2")}
@font-face{font-family:Serif4;font-weight:400;src:url(fonts/source-serif-4-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Serif4;font-weight:600;src:url(fonts/source-serif-4-latin-600-normal.woff2) format("woff2")}
@font-face{font-family:Serif4;font-weight:700;src:url(fonts/source-serif-4-latin-700-normal.woff2) format("woff2")}
@font-face{font-family:Serif4;font-style:italic;src:url(fonts/source-serif-4-latin-400-italic.woff2) format("woff2")}
:root{--red:#C8102E;--green:#157A3C;--ink:#111;--gray:#5a5a5a;--line:#ddd;--cream:#EFE6D6;--burg:#7B1E2B}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:var(--ink);font:18px/1.6 Serif4, Georgia, serif}
a{color:inherit;text-decoration:none}
.wrap{max-width:1140px;margin:0 auto;padding:0 20px}
.top{display:flex;justify-content:space-between;font:500 13px Oswald, Arial, sans-serif;letter-spacing:2px;padding:10px 0;color:var(--gray)}
.mast{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;padding:8px 0 12px;border-bottom:6px solid var(--red)}
.logo{font:64px/0.95 Anton, Impact, sans-serif;color:var(--green)}
.logo small{font:500 18px Oswald, sans-serif;letter-spacing:4px;color:var(--ink);margin-left:8px}
.lema{font:italic 16px Serif4, Georgia, serif;color:var(--gray);text-align:right;max-width:280px;line-height:1.35}
nav{display:flex;gap:4px;overflow-x:auto;border-bottom:1px solid var(--ink);scrollbar-width:none}
nav a{font:500 14px Oswald, sans-serif;letter-spacing:2px;text-transform:uppercase;padding:12px 12px;white-space:nowrap}
nav a.on,nav a:hover{color:var(--red);box-shadow:inset 0 -3px var(--red)}
.kicker{font:500 14px Oswald, sans-serif;letter-spacing:2.5px;text-transform:uppercase;color:var(--red)}
.kicker.af{color:var(--burg)}
h1,h2.t,h3.t{font-family:Anton, Impact, sans-serif;font-weight:400;letter-spacing:.3px;margin:6px 0 10px;line-height:1.08}
.meta{font:13px Oswald, sans-serif;letter-spacing:1px;color:var(--gray);text-transform:uppercase}
/* portada */
.lead{display:grid;grid-template-columns:1.6fr 1fr;gap:28px;padding:26px 0;border-bottom:1px solid var(--line)}
.lead img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}
.lead h2.t{font-size:52px}
.lead p{margin:0 0 10px}
.side .item{padding:0 0 16px;margin-bottom:16px;border-bottom:1px solid var(--line)}
.side h3.t{font-size:28px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;padding:26px 0}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;border:1px solid var(--line)}
.card h3.t{font-size:26px}
.card p{font-size:16px;color:#333;margin:0}
.afondo{background:var(--cream);color:var(--burg);margin:10px calc(50% - 50vw);padding:34px 0}
.afondo .in{display:grid;grid-template-columns:1fr 1.2fr;gap:30px;align-items:center}
.afondo .lbl{font:900 56px/1 Serif4, Georgia, serif;font-weight:700}
.afondo h2{font:700 38px/1.15 Serif4, Georgia, serif;margin:10px 0}
.afondo img{width:100%;display:block;filter:grayscale(1) sepia(.35) contrast(1.1)}
.secthead{font:500 15px Oswald, sans-serif;letter-spacing:3px;border-top:3px solid var(--ink);padding-top:8px;margin-top:20px;text-transform:uppercase}
/* nota */
.art{max-width:760px;margin:0 auto;padding:30px 0 50px}
.art h1{font-size:58px}
.art .bajada{font-size:23px;line-height:1.45;color:#333;margin:0 0 16px}
.byline{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;border-top:1px solid var(--ink);border-bottom:1px solid var(--line);padding:10px 0;margin-bottom:22px}
figure{margin:0 0 26px}
figure img{width:100%;display:block}
figcaption{font-size:14px;color:var(--gray);padding-top:6px}
.art.afd h1{font:700 56px/1.1 Serif4, Georgia, serif;color:var(--burg)}
.art h2{font:400 32px/1.15 Anton, Impact, sans-serif;margin:34px 0 8px}
.art.afd h2{font:700 30px Serif4, Georgia, serif;color:var(--burg)}
.art li{margin-bottom:8px}
.posicion{border-left:6px solid var(--red);background:#FBF7F2;padding:18px 22px;margin:30px 0}
.afd .posicion{border-color:var(--burg);background:var(--cream)}
.posicion h3{font:500 15px Oswald, sans-serif;letter-spacing:3px;text-transform:uppercase;color:var(--red);margin:0 0 6px}
.afd .posicion h3{color:var(--burg)}
.nota-ed{font-size:15px;color:var(--gray);font-style:italic}
.fuentes{font-size:15px;border-top:1px solid var(--ink);margin-top:30px;padding-top:10px}
.fuentes a{color:var(--gray);text-decoration:underline}.fuentes summary{cursor:pointer;font:500 14px Oswald, sans-serif;letter-spacing:2px;text-transform:uppercase}
.laminas{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px}
.laminas img{height:220px;border:1px solid var(--line)}
.tipo{display:inline-block;background:var(--ink);color:#fff;font:500 12px Oswald, sans-serif;letter-spacing:2px;padding:3px 8px;margin-left:8px;text-transform:uppercase;vertical-align:middle}
.share{font:500 14px Oswald, sans-serif;letter-spacing:1.5px;background:var(--red);color:#fff;border:0;padding:10px 16px;cursor:pointer;text-transform:uppercase}
/* nosotros */
.about{max-width:760px;margin:0 auto;padding:30px 0 50px}
.about h1{font-size:54px}
.about h2{font:400 28px Anton, Impact, sans-serif;margin:28px 0 6px}
footer{background:var(--ink);color:#ddd;margin-top:30px;padding:30px 0;font-size:15px}
footer .logo{font-size:40px}
footer a{color:#fff;text-decoration:underline}
.banner{background:#FFF4D6;font:14px Arial, sans-serif;text-align:center;padding:6px}
@media(max-width:820px){
 .logo{font-size:44px}.logo small{display:block;margin:6px 0 0;font-size:15px}.lema{display:none}
 .lead{grid-template-columns:1fr}.lead h2.t{font-size:38px}
 .grid{grid-template-columns:1fr 1fr;gap:16px}.card h3.t{font-size:21px}.card p{display:none}
 .afondo .in{grid-template-columns:1fr}.afondo .lbl{font-size:42px}.afondo h2{font-size:30px}
 .art h1,.art.afd h1{font-size:38px}.art .bajada{font-size:19px}
 body{font-size:17px}
}
</style></head><body>
<div class="banner">Prototipo del sitio de La Corriente · no publicado</div>
<header class="wrap">
 <div class="top"><span>IQUIQUE · TARAPACÁ</span><span id="hoy"></span></div>
 <a href="#/" class="mast"><span class="logo">LA CORRIENTE<small>DE TARAPACÁ</small></span><span class="lema">Periodismo crítico desde y para la clase trabajadora del norte</span></a>
 <nav id="nav"></nav>
</header>
<main id="app" class="wrap"></main>
<footer><div class="wrap">
 <div class="logo" style="color:#fff">LA CORRIENTE</div>
 <p>Diario digital de Tarapacá. Periodismo crítico desde la clase trabajadora: independencia de clase, internacionalismo y organización desde abajo.</p>
 <p>Instagram: <a href="https://www.instagram.com/diariolacorrientedetarapaca" target="_blank" rel="noopener">@diariolacorrientedetarapaca</a> · Contacto: <a href="mailto:diariolacorrientetarapaca@gmail.com">diariolacorrientetarapaca@gmail.com</a> · <a href="#/nosotros">Quiénes somos</a></p>
</div></footer>
<script>
const NOTAS = __DATA__;
const SECC = ['Tarapacá','Trabajo','Educación','Feminismo','Internacional','A fondo'];
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const app = document.getElementById('app');
document.getElementById('hoy').textContent = 'DICIEMBRE DE 2026';
function nav(cur){
  const items = [['#/','Portada']].concat(SECC.map(s=>['#/seccion/'+encodeURIComponent(s),s]),[['#/nosotros','Quiénes somos']]);
  document.getElementById('nav').innerHTML = items.map(([h,t])=>`<a href="${h}" class="${cur===t?'on':''}">${esc(t)}</a>`).join('');
}
const kick = n => `<span class="kicker ${n.seccion==='A fondo'?'af':''}">${esc(n.seccion)} · ${esc(n.region)}</span>`;
function card(n){
  return `<a class="card" href="#/nota/${n.slug}"><img src="img/${n.img}" alt="" loading="lazy">${kick(n)}<h3 class="t">${esc(n.titulo)}</h3><p>${esc(n.bajada)}</p></a>`;
}
function portada(){
  nav('Portada');
  const lead = NOTAS[0], side = [NOTAS[1], NOTAS[3]], af = NOTAS.find(n=>n.seccion==='A fondo');
  const rest = NOTAS.filter(n=>n!==lead && n!==af);
  app.innerHTML = `
  <section class="lead">
    <a href="#/nota/${lead.slug}"><img src="img/${lead.img}" alt="${esc(lead.credito)}"></a>
    <div>${kick(lead)}<a href="#/nota/${lead.slug}"><h2 class="t">${esc(lead.titulo)}</h2></a><p>${esc(lead.bajada)}</p><span class="meta">${esc(lead.fecha)} · Redacción La Corriente</span></div>
  </section>
  <section class="afondo"><div class="wrap in">
    <div><div class="lbl">A FONDO</div><a href="#/nota/${af.slug}"><h2>${esc(af.titulo)}</h2></a><p>${esc(af.bajada)}</p><span class="meta" style="color:var(--burg)">Análisis · ${esc(af.fecha)}</span></div>
    <a href="#/nota/${af.slug}"><img src="img/${af.img}" alt="${esc(af.credito)}"></a>
  </div></section>
  <div class="secthead">Últimas notas</div>
  <section class="grid">${rest.map(card).join('')}</section>`;
}
function seccion(s){
  nav(s);
  const list = NOTAS.filter(n=>n.seccion===s || n.region===s);
  app.innerHTML = `<div class="secthead" style="margin-top:26px">${esc(s)}</div>` + (list.length? `<section class="grid">${list.map(card).join('')}</section>` : '<p>Pronto publicaremos notas en esta sección.</p>');
}
function nota(slug){
  const n = NOTAS.find(x=>x.slug===slug); if(!n){portada();return}
  nav(n.seccion);
  const af = n.seccion==='A fondo';
  const fu = n.fuentes.map(([t,u])=> u? `<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>` : `<li>${esc(t)}</li>`).join('');
  const rel = NOTAS.filter(x=>x!==n).slice(0,3);
  app.innerHTML = `<article class="art ${af?'afd':''}">
    ${kick(n)}${n.tipo!==n.seccion?`<span class="tipo">${esc(n.tipo)}</span>`:""}
    <h1>${esc(n.titulo)}</h1><p class="bajada">${esc(n.bajada)}</p>
    <div class="byline"><span class="meta">Redacción La Corriente · ${esc(n.fecha)}</span><button class="share" id="sh">Compartir</button></div>
    ${n.laminas.includes(n.img)?'':`<figure><img src="img/${n.img}" alt=""><figcaption>${esc(n.credito)}</figcaption></figure>`}
    ${n.cuerpo}
    <div class="secthead">En Instagram</div><div class="laminas">${n.laminas.map(l=>`<img src="img/${l}" alt="Lámina publicada en Instagram" loading="lazy">`).join('')}</div>
    <details class="fuentes"><summary>Fuentes consultadas</summary><ul>${fu}</ul></details>
  </article>
  <div class="secthead">Más notas</div><section class="grid">${rel.map(card).join('')}</section>`;
  document.getElementById('sh').onclick = async e => { try{ await navigator.clipboard.writeText(n.titulo+' — La Corriente de Tarapacá'); e.target.textContent='Título copiado' }catch(_){ e.target.textContent='No se pudo copiar' } };
  scrollTo(0,0);
}
function nosotros(){
  nav('Quiénes somos');
  app.innerHTML = `<article class="about"><span class="kicker">Quiénes somos</span><h1>Un diario para las luchas del norte</h1>
  <p class="bajada" style="font-size:22px">La Corriente de Tarapacá es un medio digital independiente que informa sobre los conflictos sociales y laborales de la región, de Chile y del mundo, desde la perspectiva de la clase trabajadora.</p>
  <h2>Línea editorial</h2>
  <p><b>Tomamos partido.</b> No creemos en un periodismo neutral frente a la explotación. Escribimos desde y para la clase trabajadora, sus organizaciones y sus luchas: en los puertos, el comercio, la minería, las aulas, los hospitales y los barrios.</p>
  <p><b>Independencia de clase.</b> Defendemos la independencia política de las y los trabajadores frente a los partidos y gobiernos de los empresarios, sean de derecha o progresistas. Las conquistas no se esperan desde arriba: se arrancan con organización y movilización.</p>
  <p><b>Internacionalismo.</b> Chilenos, migrantes y trabajadores de todo el mundo somos una misma clase. Lo que pasa en Iquique se entiende mejor mirando lo que pasa en el mundo.</p>
  <p><b>Contra toda opresión.</b> La lucha contra el machismo, el racismo y la depredación del territorio es parte de la misma pelea.</p>
  <p><b>Un horizonte socialista.</b> Creemos que la crisis que viven nuestras regiones no es un error de gestión sino del sistema capitalista, y que la salida es una sociedad gobernada por quienes la hacen funcionar.</p>
  <h2>Cómo trabajamos</h2><ul>
   <li><b>Hechos y análisis.</b> Distinguimos lo verificado de nuestra lectura crítica. No buscamos decirle al lector qué pensar, sino abrir preguntas que la información oficial deja cerradas.</li>
   <li><b>Rigor.</b> Contrastamos cada dato con documentos oficiales, organizaciones y fuentes directas, y las fuentes consultadas quedan al pie de cada nota.</li>
   <li><b>Protección de fuentes.</b> Publicamos testimonios sin nombre cuando quien denuncia lo pide.</li></ul>
  <h2>Escríbenos</h2><p>Denuncias, testimonios y convocatorias al correo <a style="color:var(--red);text-decoration:underline" href="mailto:diariolacorrientetarapaca@gmail.com">diariolacorrientetarapaca@gmail.com</a> o por mensaje directo en Instagram: <a style="color:var(--red);text-decoration:underline" href="https://www.instagram.com/diariolacorrientedetarapaca" target="_blank" rel="noopener">@diariolacorrientedetarapaca</a>.</p>
  </article>`;
}
function route(){
  const h = location.hash.replace(/^#\/?/,'').split('/');
  if(h[0]==='nota') nota(h[1]); else if(h[0]==='seccion') seccion(decodeURIComponent(h[1]||'')); else if(h[0]==='nosotros') nosotros(); else portada();
}
addEventListener('hashchange', route); route();
</script></body></html>'''
open('index.html','w').write(html.replace('__DATA__', data))
print('ok')
