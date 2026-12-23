"""Regression checks for protected URLs, city membership and future publication."""
import hashlib,json,subprocess,sys,copy
from pathlib import Path
from lxml import html
import update_memory_cities as m

ROOT=Path(__file__).resolve().parents[1]
BASE='3c6e736195d28c0a53ea6df6d11ae7125d73a2df'

# Only the six approved section indexes may change their historical canonical.
# Never apply this mapping by prefix to an article or a test mirror.
SECTION_MOVES={
    'auvergne-rhone-alpes/drome/index.html':'Auvergne-Rhone-Alpes/Drome/index.html',
    'auvergne-rhone-alpes/rhone/index.html':'Auvergne-Rhone-Alpes/Rhone/index.html',
    'histoire-de-nyons-en-video/index.html':'video-nyons/index.html',
    'histoire-geo/index.html':'Histoire-Geo/index.html',
    'que-faire-autour-de-nyons/index.html':'a-faire-autour-de-Nyons/index.html',
    'provence-alpes-cote-dazur/index.html':'Provence-Alpes-Cote-dAzur/index.html',
}

def check_historical_canonical(path,old_canonical,page):
    current=page.xpath('//link[@rel="canonical"]/@href')
    if path in SECTION_MOVES:
        target=m.SITE+m.url(SECTION_MOVES[path])
        assert old_canonical==[m.SITE+m.url(path)],'Unexpected former section URL: '+path
        assert current==[target],'Wrong canonical for moved section: '+path
        assert page.xpath('//meta[@http-equiv="refresh"]/@content')==['0;url='+target],path
        assert page.xpath('//main//a/@href')==[target],path
    else:
        assert current==old_canonical,'An old canonical changed: '+path

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)

def inventory():
    return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in git('ls-files','-z').decode().split('\0') if p and (ROOT/p).is_file()}

def test():
    config=json.loads((ROOT/m.CONFIG).read_text(encoding='utf-8'))
    before=inventory();runs=[]
    for i in (1,2):
        changes,records=m.plan(ROOT);runs.append({'generation':i,'changes':sorted(changes)})
        assert not changes,'Committed city indexes differ from generator plan: '+', '.join(sorted(changes))
    assert inventory()==before
    nav={
        'memoire-de-france/index.html','Auvergne-Rhone-Alpes/index.html','Auvergne-Rhone-Alpes/Drome/index.html','Auvergne-Rhone-Alpes/Rhone/index.html',
        'Provence-Alpes-Cote-dAzur/index.html','Provence-Alpes-Cote-dAzur/Vaucluse/index.html','Provence-Alpes-Cote-dAzur/Bouches-du-Rhone/index.html',
        'Hauts-de-France/index.html','Hauts-de-France/Nord/index.html'}
    oldpaths=git('ls-tree','-r','--name-only',BASE).decode().splitlines()
    assert set(SECTION_MOVES)<=set(oldpaths),'Unknown historical section index'
    protected=[p for p in oldpaths if p.endswith('.html') and p not in nav]
    changed=set(git('diff','--name-only',BASE,'HEAD').decode().splitlines())
    # Check URL/canonical permanence, while allowing later, explicitly edited
    # article bodies. Generator immutability is checked by inventory() above.
    modified_protected=changed.intersection(protected)
    batch=subprocess.Popen(['git','cat-file','--batch'],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    for path in (p for p in oldpaths if p.endswith('.html')):
        assert (ROOT/path).is_file(), 'An old URL disappeared: '+path
        batch.stdin.write((BASE+':'+path+'\n').encode());batch.stdin.flush()
        header=batch.stdout.readline();size=int(header.split()[2]);original=batch.stdout.read(size).decode('utf-8');batch.stdout.read(1)
        old_canonical=html.fromstring(original).xpath('//link[@rel="canonical"]/@href')
        page=html.fromstring((ROOT/path).read_text(encoding='utf-8'))
        check_historical_canonical(path,old_canonical,page)
    batch.stdin.close();assert batch.wait()==0
    expected_cities={c['path']+'/index.html' for c in config['cities'] if not c['existing']}
    historical_regions={c['path'].split('/')[0] for c in config['cities']}|{'Histoire-Geo'}
    def is_memory_page(path):
        if path in expected_cities:return True
        if path.split('/')[0] not in historical_regions:return False
        page=html.fromstring((ROOT/path).read_text(encoding='utf-8'))
        return any(n.get('@type')=='Article' or isinstance(n.get('@type'),list) and 'Article' in n['@type']
                   for script in page.xpath('//script[@type="application/ld+json"]/text()') for n in m.schema_nodes(json.loads(script)))
    new_html=[p for p in changed if p.endswith('.html') and p not in oldpaths and is_memory_page(p)]
    def classify_new(paths):
        assert expected_cities<=set(paths), 'A required city index is missing'
        articles=set(paths)-expected_cities
        for path in articles:
            assert path in config.get('legacy_allowed_paths',[]) or path in {r['path'] for c in config['cities'] for r in c['legacy']} or any(path.startswith(c['path']+'/') and len(path.split('/'))==5 for c in config['cities']), 'New HTML outside a city: '+path
        return articles
    new_articles=classify_new(new_html)
    counts=[]
    for c in config['cities']:
        page=html.fromstring((ROOT/(c['path']+'/index.html')).read_text(encoding='utf-8'))
        assert len(page.xpath('//h1'))==1
        canonical=page.xpath('//link[@rel="canonical"]/@href')
        assert canonical==[m.SITE+'/'+c['path']+'/']
        refs=set(page.xpath('//main//article[contains(concat(" ",normalize-space(@class)," ")," card ")]//a/@href'))
        expected={m.url(p['path']) for p in c['legacy']}
        assert expected<=refs,(c['name'],expected-refs)
        counts.append({'name':c['name'],'path':'/'+c['path']+'/','existing':c['existing'],'legacy_articles':len(c['legacy'])})
    image='/assets/photos/dames-souvenirs-20261016.webp'
    def fixture(path):
        address=m.SITE+'/'+path.removesuffix('index.html')
        return '<!doctype html><html lang="fr"><head><title>Essai technique non publié</title><meta name="description" content="Récit technique réservé à la simulation."><link rel="canonical" href="'+address+'"><script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'Article','headline':'Essai technique non publié','datePublished':'2026-10-18','url':address})+'</script></head><body><h1>Essai technique non publié</h1><main><img src="'+image+'" alt="Photographie existante utilisée pour le test" width="100" height="100"><p>Récit réservé au test local.</p></main></body></html>'
    # Registered legacy URLs remain accepted, but future stray Articles do not.
    unregistered='Histoire-Geo/article-hors-ville-essai/index.html'
    try:
        m.plan(ROOT,config,{unregistered:fixture(unregistered)})
        raise AssertionError('Unregistered historical Article accepted')
    except AssertionError as error:
        assert 'New historical article outside registered city: '+unregistered in str(error)
    target='Provence-Alpes-Cote-dAzur/Vaucluse/Avignon/place-de-l-horloge-essai/index.html'
    updates,future=m.prepare_article(ROOT,config,'avignon','place-de-l-horloge-essai',fixture(target))
    assert classify_new(new_html+[target])==new_articles|{target}
    assert updates[target]==m.memory_crumbs.apply(fixture(target),target,config)
    assert not m.memory_crumbs.validate(updates[target],target,config)
    assert m.url(target) in updates['Provence-Alpes-Cote-dAzur/Vaucluse/Avignon/index.html']
    assert m.SITE+m.url(target) in updates['sitemap.xml']
    assert not set(updates).intersection(protected)
    c={'id':'ville-essai','name':'Ville essai','path':'Provence-Alpes-Cote-dAzur/Vaucluse/Ville-Essai','department':'Vaucluse','region':'Provence-Alpes-Côte d’Azur',
       'title':'Ville essai : carnet technique','description':'Une description réservée au test.','intro':'Introduction réservée au test et jamais publiée.'}
    target2=c['path']+'/premier-recit/index.html'
    updates2,records2=m.prepare_article(ROOT,config,c['id'],'premier-recit',fixture(target2),c)
    assert c['path']+'/index.html' in updates2 and m.CONFIG in updates2
    assert all(m.url(c['path']+'/index.html') in updates2[p] for p in ('memoire-de-france/index.html','Provence-Alpes-Cote-dAzur/index.html','Provence-Alpes-Cote-dAzur/Vaucluse/index.html'))
    assert not set(updates2).intersection(protected)
    try:m.prepare_article(ROOT,config,'avignon','../ancien',fixture(target));raise AssertionError('Traversal accepted')
    except AssertionError as error:assert 'Use a lowercase' in str(error)
    try:m.prepare_article(ROOT,config,'avignon','nouvel-article',fixture(target));raise AssertionError('Canonical mismatch accepted')
    except AssertionError as error:assert 'Canonical mismatch' in str(error)
    # Future Lille stories join its single grid, ahead of the final links.
    lille_target='Hauts-de-France/Nord/Lille/prochaine-histoire-essai/index.html'
    lille_updates,_=m.prepare_article(ROOT,config,'lille','prochaine-histoire-essai',fixture(lille_target))
    lille=html.fromstring(lille_updates['Hauts-de-France/Nord/Lille/index.html'])
    grids=lille.xpath('//main//div[contains(concat(" ",normalize-space(@class)," ")," memory-grid ")]')
    assert len(grids)==1
    assert grids[0].xpath('./article//a/@href')[0]==m.url(lille_target)
    old_lille=html.fromstring((ROOT/'Hauts-de-France/Nord/Lille/index.html').read_text(encoding='utf-8'))
    assert len(grids[0].xpath('./article'))==len(old_lille.xpath('//main//article'))+1
    assert lille.xpath('//main//section')[-1].get('class')=='region-end'
    assert not lille.xpath('//h2[starts-with(.,"Autres histoires de Lille")]')
    assert inventory()==before,'In-memory future-publication tests wrote files'
    report={'base':BASE,'protected_html_unchanged':len(protected)-len(modified_protected),'protected_html_modified_since_reference':sorted(modified_protected),'navigation_pages_changed':len(nav),'new_city_pages':len(expected_cities),'new_article_pages':len(new_articles),
            'runs':runs,'cities':counts,'future_article_routing':True,'future_city_first_article':True,'canonical_mismatch_refused':True,'path_traversal_refused':True,
            'public_deployment':False,'note':'Future articles are tested in memory only, not written or published.'}
    from test_memory_breadcrumbs import test as test_breadcrumbs
    report['breadcrumbs']=test_breadcrumbs(ROOT)
    out=ROOT/'memory-city-evidence';out.mkdir(exist_ok=True)
    (out/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':test()
