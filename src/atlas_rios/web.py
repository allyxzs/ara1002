"""Trilingual page for ARA 1002 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1002 — River Atlas</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 10% -10%,#14532d,transparent),radial-gradient(800px 500px at 110% 110%,#134e4a,transparent),#05130c;color:#ecfdf5}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#d1fae5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#a3e635,#2dd4bf);color:#052e16}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#a7d7c0;max-width:720px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.25fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.place{cursor:pointer}.place circle{fill:#a3e635;stroke:#fff;stroke-width:2}.place text{fill:#ecfdf5;font:600 13px system-ui}
.place.sel circle{fill:#2dd4bf;r:13}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px}
.kpi b{font-size:28px;display:block}.kpi span{color:#a7d7c0;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.ficha{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:12px 15px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px;cursor:pointer;border:1px solid transparent}
.ficha.sel{border-color:#a3e635}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#04120a;color:#ecfdf5;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#a3e635,#2dd4bf);color:#052e16;cursor:pointer;margin-top:12px}
.note{color:#93c5ab;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1002</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="map"></h2>
<svg viewBox="0 0 640 460" style="width:100%;height:auto" role="img">
<path d="M70 400 C180 340,220 370,300 290 S470 180,560 70" fill="none" stroke="#2dd4bf" stroke-width="15" stroke-linecap="round" opacity=".85"/>
<path d="M300 290 C330 360,430 390,540 400" fill="none" stroke="#a3e635" stroke-width="9" stroke-linecap="round" opacity=".8"/>
<g id="points"></g></svg>
<p class="note" data-i18n="maphint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="places"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="length"></span><b id="k-length">–</b></div>
<div class="kpi"><span data-i18n="drop"></span><b id="k-drop">–</b></div>
<div class="kpi"><span data-i18n="gradient"></span><b id="k-grad">–</b></div></div>
<h2 data-i18n="cards"></h2><div id="cards"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"River Atlas",subtitle:"A dark cartographic atlas of your river places — source, mouth, bridges and stations along the basin, private and offline.",map:"Basin map",maphint:"Click a point or a card to highlight the place.",indicators:"Basin indicators",places:"Places",length:"Length km",drop:"Elevation drop m",gradient:"Gradient m/km",cards:"Place cards",try:"Map your places",tryhint:"Paste JSON like the example ({\"places\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: a local atlas of places you provide, with illustrative coordinates. It does not replace official cartography, navigation charts or environmental agencies.",source:"source",mouth:"mouth",bridge:"bridge",station:"station",waterfall:"waterfall",confluence:"confluence",dam:"dam",port:"port",ok:"Atlas updated.",err:"Invalid JSON or places."},
pt:{title:"Atlas de Rios",subtitle:"Atlas cartográfico escuro dos lugares do seu rio — nascente, foz, pontes e estações ao longo da bacia, privado e offline.",map:"Mapa da bacia",maphint:"Clique num ponto ou cartão para destacar o lugar.",indicators:"Indicadores da bacia",places:"Lugares",length:"Extensão km",drop:"Desnível m",gradient:"Gradiente m/km",cards:"Fichas de lugares",try:"Mapeie seus lugares",tryhint:"Cole JSON como o exemplo ({\"places\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: atlas local dos lugares que você fornece, com coordenadas ilustrativas. Não substitui cartografia oficial, cartas de navegação nem órgãos ambientais.",source:"nascente",mouth:"foz",bridge:"ponte",station:"estação",waterfall:"cachoeira",confluence:"confluência",dam:"barragem",port:"porto",ok:"Atlas atualizado.",err:"JSON ou lugares inválidos."},
es:{title:"Atlas de Ríos",subtitle:"Atlas cartográfico oscuro de los lugares de tu río — nacimiento, desembocadura, puentes y estaciones a lo largo de la cuenca, privado y sin conexión.",map:"Mapa de la cuenca",maphint:"Haz clic en un punto o una ficha para resaltar el lugar.",indicators:"Indicadores de la cuenca",places:"Lugares",length:"Longitud km",drop:"Desnivel m",gradient:"Gradiente m/km",cards:"Fichas de lugares",try:"Mapea tus lugares",tryhint:"Pega JSON como el ejemplo ({\"places\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: atlas local de los lugares que aportas, con coordenadas ilustrativas. No sustituye la cartografía oficial, las cartas de navegación ni los organismos ambientales.",source:"nacimiento",mouth:"desembocadura",bridge:"puente",station:"estación",waterfall:"cascada",confluence:"confluencia",dam:"presa",port:"puerto",ok:"Atlas actualizado.",err:"JSON o lugares no válidos."}};
let lang=localStorage.getItem("ara1002-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const XY=[[70,400],[190,352],[225,338],[395,205],[560,70],[330,330]];
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-length").textContent=d.length_km;
 document.getElementById("k-drop").textContent=d.elevation_drop_m;
 document.getElementById("k-grad").textContent=d.gradient_m_per_km;
 document.getElementById("points").innerHTML=d.places.map((p,i)=>{const xy=XY[i%XY.length];
  return '<g class="place'+(i===sel?" sel":"")+'" data-i="'+i+'"><circle cx="'+xy[0]+'" cy="'+xy[1]+'" r="10"/><text x="'+(xy[0]+16)+'" y="'+(xy[1]+4)+'">'+p.name+'</text></g>';}).join("");
 document.getElementById("cards").innerHTML=d.places.map((p,i)=>'<div class="ficha'+(i===sel?" sel":"")+'" data-i="'+i+'"><strong>'+p.name+'</strong><span>'+t[p.type]+' · '+p.km+' km · '+p.elevation_m+' m</span></div>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1002-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/atlas",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({places:[{name:"Foz Serena",type:"mouth",river:"Verde",km:0,lat:-22.1,lon:-43.2,elevation_m:4}]},null,2);
apply();
</script></body></html>
"""
