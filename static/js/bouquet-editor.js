const ASSETS={
flowers:[['Pink Rose','pink-rose.svg'],['Blue Rose','blue-rose.svg'],['Pink Tulip','pink-tulip.svg'],['Yellow Tulip','yellow-tulip.svg'],['Daisy','daisy.svg'],['Sunflower','sunflower.svg'],['Baby Breath','baby-breath.svg'],['Lavender','lavender.svg']],
wrappers:[['Blue Wrapper','blue-wrapper.svg'],['Pink Wrapper','pink-wrapper.svg'],['Cream Wrapper','cream-wrapper.svg'],['Kraft Wrapper','kraft-wrapper.svg']],
ribbons:[['Blue Ribbon','blue-ribbon.svg'],['Pink Ribbon','pink-ribbon.svg'],['White Ribbon','white-ribbon.svg'],['Lavender Ribbon','lavender-ribbon.svg']],
decorations:[['Heart','heart.svg'],['Star','star.svg'],['Sparkle','sparkle.svg'],['Cloud','cloud.svg'],['Butterfly','butterfly.svg']],
backgrounds:[['Soft Blue','#EAF6FF'],['Cloud Blue','#DCEEFF'],['Soft Pink','#FFF0F6'],['Cream','#FFF8E9'],['Lavender','#F1ECFF']]
};
const canvas=document.getElementById('bouquetCanvas'),grid=document.getElementById('assetGrid'),label=document.getElementById('selectionLabel');
let selected=null,zTop=20;
function assetUrl(category,file){return `/static/assets/${category}/${file}`}
function renderAssets(category){
 grid.innerHTML='';
 ASSETS[category].forEach(([name,value])=>{
  const button=document.createElement('button');button.className='asset-item';
  if(category==='backgrounds')button.innerHTML=`<div style="height:75px;border-radius:12px;background:${value}"></div><small>${name}</small>`;
  else button.innerHTML=`<img src="${assetUrl(category,value)}" alt="${name}"><small>${name}</small>`;
  button.onclick=()=>category==='backgrounds'?canvas.style.background=value:addElement(category,value,name);
  grid.appendChild(button);
 });
}
function addElement(category,file,name){
 const img=document.createElement('img');img.src=assetUrl(category,file);img.className='canvas-element';img.alt=name;
 img.dataset.scale='1';img.dataset.rotation='0';img.dataset.name=name;img.style.left='40%';img.style.top='35%';img.style.zIndex=++zTop;
 canvas.appendChild(img);enableDrag(img);select(img);
}
function select(el){document.querySelectorAll('.canvas-element').forEach(x=>x.classList.remove('selected'));selected=el;if(el){el.classList.add('selected');label.textContent=el.dataset.name}}
function transform(){if(selected)selected.style.transform=`rotate(${selected.dataset.rotation}deg) scale(${selected.dataset.scale})`}
function enableDrag(el){
 el.addEventListener('pointerdown',e=>{e.preventDefault();select(el);el.setPointerCapture(e.pointerId);const rect=canvas.getBoundingClientRect();const startX=e.clientX,startY=e.clientY,startL=el.offsetLeft,startT=el.offsetTop;
 const move=ev=>{let x=startL+ev.clientX-startX,y=startT+ev.clientY-startY;x=Math.max(-el.offsetWidth/2,Math.min(rect.width-el.offsetWidth/2,x));y=Math.max(-el.offsetHeight/2,Math.min(rect.height-el.offsetHeight/2,y));el.style.left=x+'px';el.style.top=y+'px'};
 const up=()=>{el.removeEventListener('pointermove',move);el.removeEventListener('pointerup',up)};el.addEventListener('pointermove',move);el.addEventListener('pointerup',up);
 });
}
document.querySelectorAll('.asset-tabs button').forEach(btn=>btn.onclick=()=>{document.querySelectorAll('.asset-tabs button').forEach(x=>x.classList.remove('active'));btn.classList.add('active');renderAssets(btn.dataset.tab)});
document.querySelectorAll('[data-action]').forEach(btn=>btn.onclick=()=>{if(!selected)return;const a=btn.dataset.action;
 if(a==='bigger')selected.dataset.scale=Math.min(2.5,+selected.dataset.scale+.1);
 if(a==='smaller')selected.dataset.scale=Math.max(.3,+selected.dataset.scale-.1);
 if(a==='left')selected.dataset.rotation=+selected.dataset.rotation-15;
 if(a==='right')selected.dataset.rotation=+selected.dataset.rotation+15;
 if(a==='forward')selected.style.zIndex=++zTop;
 if(a==='backward')selected.style.zIndex=Math.max(1,+selected.style.zIndex-1);
 if(a==='delete'){selected.remove();selected=null;label.textContent='Select an element on the canvas.'} transform();
});
canvas.addEventListener('pointerdown',e=>{if(e.target===canvas)select(null)});
[['recipient','previewRecipient','For someone special'],['message','previewMessage','A little bloom, just for you.'],['sender','previewSender','Bloomora']].forEach(([input,out,fallback])=>document.getElementById(input).addEventListener('input',e=>document.getElementById(out).textContent=(input==='sender'?'— ':'')+(e.target.value||fallback)));
renderAssets('flowers');
