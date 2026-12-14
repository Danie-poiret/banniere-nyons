(()=>{
 'use strict';
 const root=document.querySelector('[data-memory-directory]');if(!root)return;
 const grid=root.querySelector('.directory-grid'),form=root.querySelector('form'),query=form.querySelector('input'),city=form.querySelector('[data-directory-city]'),department=form.querySelector('[data-directory-department]'),reset=form.querySelector('button'),more=root.querySelector('[data-directory-more]'),status=root.querySelector('[data-directory-results]'),empty=root.querySelector('[data-directory-empty]');
 const normalize=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 let cards=[...grid.children],limit=12;
 const base=cards.map(card=>({path:card.dataset.path,city_id:card.dataset.city,city:card.querySelector('.directory-city').textContent,department:card.dataset.department,datePublished:card.dataset.date,title:card.querySelector('h3').textContent,summary:card.querySelector('.directory-card-body>p').textContent,image:card.querySelector('img')?Object.fromEntries(['src','alt','width','height'].map(k=>[k,card.querySelector('img').getAttribute(k)])):null}));
 const initialOrder=new Map(base.map((r,i)=>[r.path,i]));
 const refreshSearch=()=>cards.forEach(card=>card._search=normalize(card.textContent));
 function updateCities(){for(const option of city.options)if(option.value)option.hidden=!!(department&&department.value&&option.dataset.department!==department.value);if(city.selectedOptions[0]?.hidden)city.value='';}
 function render(){
  const terms=normalize(query.value).trim().split(/\s+/).filter(Boolean);
  const matches=cards.filter(card=>(!city.value||card.dataset.city===city.value)&&(!department||!department.value||card.dataset.department===department.value)&&terms.every(term=>card._search.includes(term)));
  const shown=matches.slice(0,limit),visible=new Set(shown);cards.forEach(card=>card.hidden=!visible.has(card));more.hidden=matches.length<=limit;empty.hidden=matches.length!==0;
  status.textContent=matches.length?matches.length+' récit'+(matches.length>1?'s':'')+' trouvé'+(matches.length>1?'s':'')+' · '+shown.length+' affiché'+(shown.length>1?'s':''):'Aucun récit ne correspond à cette recherche.';
  reset.disabled=!query.value&&!city.value&&(!department||!department.value);
  return shown;
 }
 const element=(tag,className,text)=>{const el=document.createElement(tag);if(className)el.className=className;if(text!==undefined)el.textContent=text;return el;};
 function makeCard(r){
  const card=element('article','directory-card');Object.assign(card.dataset,{path:r.path,city:r.city_id,department:r.department,date:r.datePublished||''});
  const link=element('a');link.href='/'+r.path.replace(/index\.html$/,'');const imageBox=element('div','directory-card-image');
  if(r.image&&/^\/(?!\/)/.test(r.image.src||'')){const image=element('img');for(const key of ['src','alt','width','height'])if(r.image[key])image.setAttribute(key,r.image[key]);image.loading='lazy';image.decoding='async';imageBox.append(image);}else imageBox.append(element('span','directory-placeholder',root.dataset.placeholder));
  const body=element('div','directory-card-body'),meta=element('div','directory-card-meta');meta.append(element('span','directory-city',r.city));
  if(department)meta.append(element('span','directory-department',r.department));
  const date=new Date(r.datePublished||'');if(!Number.isNaN(date.getTime())){const time=element('time','',new Intl.DateTimeFormat('fr-FR',{day:'numeric',month:'short',year:'numeric',timeZone:'Europe/Paris'}).format(date));time.dateTime=r.datePublished;meta.append(time);}
  body.append(meta,element('h3','',r.title),element('p','',r.summary),element('span','directory-read','Lire l’histoire →'));link.append(imageBox,body);card.append(link);return card;
 }
 refreshSearch();form.hidden=false;form.addEventListener('submit',e=>e.preventDefault());
 query.addEventListener('input',()=>{limit=12;render();});
 city.addEventListener('change',()=>{if(department&&city.value)department.value=city.selectedOptions[0].dataset.department;updateCities();limit=12;render();});
 if(department)department.addEventListener('change',()=>{updateCities();limit=12;render();});
 reset.addEventListener('click',()=>{form.reset();updateCities();limit=12;render();query.focus();});
 more.addEventListener('click',()=>{const previous=limit;limit+=12;const shown=render();shown[previous]?.querySelector('a').focus();});render();
 const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),6000);
 fetch('/tools/memory-recent.json',{cache:'no-cache',signal:controller.signal}).then(response=>{if(!response.ok)throw Error('catalogue');return response.json();}).then(data=>{
  if(data.version!==1||!Array.isArray(data.articles))return;
  const records=new Map(base.map(r=>[r.path,r]));
  for(const r of data.articles){
   if(typeof r.path!=='string'||!r.path.startsWith(root.dataset.prefix)||r.path.includes('..')||r.path.includes('\\')||!/^Hauts-de-France\/[^/]+\/[^/]+\/[^/]+\/index\.html$/.test(r.path)||typeof r.title!=='string'||typeof r.city_id!=='string'||typeof r.city!=='string'||!Number.isFinite(Date.parse(r.datePublished))||Date.parse(r.datePublished)>Date.now())continue;
   records.set(r.path,{...r,department:r.path.split('/')[1]});
  }
  const sorted=[...records.values()].sort((a,b)=>(Date.parse(b.datePublished)||0)-(Date.parse(a.datePublished)||0)||(initialOrder.get(a.path)??-1)-(initialOrder.get(b.path)??-1)||a.path.localeCompare(b.path));
  if(JSON.stringify(sorted)===JSON.stringify(base))return;
  const known=new Set([...city.options].map(o=>o.value));for(const r of sorted)if(!known.has(r.city_id)){const option=element('option','',r.city);option.value=r.city_id;option.dataset.department=r.department;city.append(option);known.add(r.city_id);}
  if(department){const knownDepartments=new Set([...department.options].map(o=>o.value));for(const r of sorted)if(!knownDepartments.has(r.department)){const option=element('option','',r.department);option.value=r.department;department.append(option);knownDepartments.add(r.department);}}
  const fragment=document.createDocumentFragment();for(const r of sorted)fragment.append(makeCard(r));grid.replaceChildren(fragment);cards=[...grid.children];refreshSearch();updateCities();render();
  document.querySelector('[data-directory-total]').textContent=String(sorted.length);document.querySelector('[data-directory-cities]').textContent=String(new Set(sorted.map(r=>r.city_id)).size);const departmentCount=document.querySelector('[data-directory-departments]');if(departmentCount)departmentCount.textContent=String(new Set(sorted.map(r=>r.department)).size);
 }).catch(()=>{}).finally(()=>clearTimeout(timer));
})();
