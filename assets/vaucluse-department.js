(()=>{
  'use strict';
  const root=document.querySelector('[data-vaucluse-browser]');
  if(!root)return;
  const grid=root.querySelector('.vaucluse-grid'),form=root.querySelector('form'),query=root.querySelector('input'),city=root.querySelector('select'),reset=root.querySelector('[data-vaucluse-reset]'),more=root.querySelector('[data-vaucluse-more]'),status=root.querySelector('[data-vaucluse-results]'),empty=root.querySelector('[data-vaucluse-empty]');
  const normalize=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  let cards=[...grid.querySelectorAll('.vaucluse-card')],limit=12;
  const base=cards.map(card=>({path:card.dataset.path,city_id:card.dataset.city,city:card.querySelector('.vaucluse-city').textContent,datePublished:card.dataset.date,title:card.querySelector('h3').textContent,summary:card.querySelector('.vaucluse-card-body>p').textContent,image:card.querySelector('img')?Object.fromEntries(['src','alt','width','height'].map(k=>[k,card.querySelector('img').getAttribute(k)])):null}));
  const initialOrder=new Map(base.map((r,i)=>[r.path,i]));
  const refreshSearch=()=>cards.forEach(card=>card._search=normalize(card.textContent));
  function render(){
    const terms=normalize(query.value).trim().split(/\s+/).filter(Boolean);
    const matches=cards.filter(card=>(!city.value||card.dataset.city===city.value)&&terms.every(term=>card._search.includes(term)));
    const shown=matches.slice(0,limit),visible=new Set(shown);
    cards.forEach(card=>card.hidden=!visible.has(card));
    more.hidden=matches.length<=limit;
    empty.hidden=matches.length!==0;
    status.textContent=matches.length===0?'Aucun récit ne correspond à cette recherche.':matches.length+' récit'+(matches.length>1?'s':'')+' trouvé'+(matches.length>1?'s':'')+' · '+shown.length+' affiché'+(shown.length>1?'s':'');
    reset.disabled=!query.value&&!city.value;
  }
  const element=(tag,className,text)=>{const el=document.createElement(tag);if(className)el.className=className;if(text!==undefined)el.textContent=text;return el;};
  function makeCard(r){
    const card=element('article','vaucluse-card');card.dataset.path=r.path;card.dataset.city=r.city_id;card.dataset.date=r.datePublished||'';
    const link=element('a');link.href='/'+r.path.replace(/index\.html$/,'');
    const imageBox=element('div','vaucluse-card-image');
    if(r.image&&/^\/(?!\/)/.test(r.image.src||'')){
      const image=element('img');for(const key of ['src','alt','width','height'])if(r.image[key])image.setAttribute(key,r.image[key]);image.loading='lazy';image.decoding='async';imageBox.append(image);
    }else imageBox.append(element('span','vaucluse-placeholder','84'));
    const body=element('div','vaucluse-card-body'),meta=element('div','vaucluse-card-meta');meta.append(element('span','vaucluse-city',r.city));
    const date=new Date(r.datePublished||'');
    if(!Number.isNaN(date.getTime())){const time=element('time','',new Intl.DateTimeFormat('fr-FR',{day:'numeric',month:'short',year:'numeric',timeZone:'Europe/Paris'}).format(date));time.dateTime=r.datePublished;meta.append(time);}
    body.append(meta,element('h3','',r.title),element('p','',r.summary),element('span','vaucluse-read','Lire l’histoire →'));
    link.append(imageBox,body);card.append(link);return card;
  }
  refreshSearch();form.hidden=false;more.hidden=false;
  form.addEventListener('submit',e=>e.preventDefault());
  for(const control of [query,city])control.addEventListener(control===query?'input':'change',()=>{limit=12;render();});
  reset.addEventListener('click',()=>{form.reset();limit=12;render();query.focus();});
  more.addEventListener('click',()=>{limit+=12;render();});
  render();
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),6000);
  fetch('/tools/memory-recent.json',{cache:'no-cache',signal:controller.signal}).then(response=>{if(!response.ok)throw Error('catalogue');return response.json();}).then(data=>{
    if(data.version!==1||!Array.isArray(data.articles))return;
    const records=new Map(base.map(r=>[r.path,r]));
    const now=Date.now();
    for(const r of data.articles){
      if(r.department!=='Vaucluse'||typeof r.path!=='string'||!r.path.startsWith('Provence-Alpes-Cote-dAzur/Vaucluse/')||r.path.includes('..')||r.path.includes('\\')||!r.path.endsWith('/index.html')||typeof r.title!=='string'||!Number.isFinite(Date.parse(r.datePublished))||Date.parse(r.datePublished)>now)continue;
      records.set(r.path,r);
    }
    const sorted=[...records.values()].sort((a,b)=>(Date.parse(b.datePublished)||0)-(Date.parse(a.datePublished)||0)||(initialOrder.get(a.path)??-1)-(initialOrder.get(b.path)??-1)||a.path.localeCompare(b.path));
    if(JSON.stringify(sorted)===JSON.stringify(base))return;
    const fragment=document.createDocumentFragment();for(const r of sorted)fragment.append(makeCard(r));grid.replaceChildren(fragment);cards=[...grid.children];refreshSearch();render();
  }).catch(()=>{}).finally(()=>clearTimeout(timer));
})();
