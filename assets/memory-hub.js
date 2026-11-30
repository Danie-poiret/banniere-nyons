/* Progressive enhancement: all cities and stories remain ordinary HTML links. */
(() => {
  'use strict';
  const directory = document.querySelector('.memory-directory');
  if (!directory) return;
  const list = directory.querySelector('.memory-cities-nav ul');
  const form = directory.querySelector('form');
  const search = directory.querySelector('input[type="search"]');
  const region = directory.querySelector('select');
  const reset = directory.querySelector('#memory-city-reset');
  const status = directory.querySelector('[role="status"]');
  const empty = directory.querySelector('.memory-empty');
  if (!list || !form || !search || !region || !reset || !status || !empty) return;
  list.id = 'memory-city-directory';
  const normalize = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('fr').replace(/[’'\-]/g, ' ').replace(/\s+/g, ' ').trim();
  const regions = new Map();
  document.querySelectorAll('[data-memory-region-card] a').forEach(link => {
    const heading = link.querySelector('h3');
    if (heading) regions.set(new URL(link.href).pathname.split('/')[1], heading.textContent.trim());
  });
  const collator = new Intl.Collator('fr', {sensitivity: 'base'});
  [...regions].sort((a, b) => collator.compare(a[1], b[1])).forEach(([path, label]) => {
    const option = document.createElement('option');
    option.value = path; option.textContent = label; region.append(option);
  });
  const cities = [...list.children].map(item => {
    const link = item.querySelector('a');
    const parts = new URL(link.href).pathname.split('/').filter(Boolean);
    const name = link.textContent.trim();
    const count = item.querySelector('span');
    if (count) {
      const number = Number(count.textContent.replace(/\D/g, ''));
      count.textContent = String(number);
      count.setAttribute('aria-label', `${number} ${number === 1 ? 'récit' : 'récits'}`);
      if (number === 1) item.classList.add('memory-single-story');
    }
    return {item, name, region: parts[0], text: normalize([name, parts[1] || '', regions.get(parts[0]) || ''].join(' '))};
  }).sort((a, b) => collator.compare(a.name, b.name));
  cities.forEach(city => list.append(city.item));
  function filter() {
    const terms = normalize(search.value).split(' ').filter(Boolean);
    let found = 0;
    cities.forEach(city => {
      const visible = (!region.value || city.region === region.value) && terms.every(term => city.text.includes(term));
      city.item.hidden = !visible;
      if (visible) found++;
    });
    empty.hidden = found !== 0;
    status.textContent = found === cities.length ? `${found} villes à explorer` : `${found} ${found === 1 ? 'ville trouvée' : 'villes trouvées'} sur ${cities.length}`;
  }
  form.addEventListener('submit', event => event.preventDefault());
  search.addEventListener('input', filter);
  region.addEventListener('change', filter);
  reset.addEventListener('click', () => {search.value = ''; region.value = ''; filter(); search.focus();});
  form.hidden = false;
  filter();
})();
