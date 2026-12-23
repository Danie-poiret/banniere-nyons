"""Reported legacy addresses must not become visible article copies after regeneration."""
import json,sys,unittest
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import consolidate_duplicate_urls as c

class DuplicateForwardTests(unittest.TestCase):
    def setUp(self):
        self.aliases=c.mapping(ROOT);self.forwards=c.forwarding(ROOT)
        self.files={}
        for source,target in self.aliases.items():
            for url in (c.SITE+source,target):
                path=urlsplit(url).path.lstrip('/')+'index.html'
                self.files[path]='<html><head><title>Souvenirs &amp; photographies</title><link rel="canonical" href="'+target+'"></head><body><article><p>Texte complet à conserver.</p><img src="/assets/photo.webp"></article></body></html>'
        self.files['sitemap.xml']='<urlset>'+''.join('<url><loc>'+u+'</loc></url>' for u in self.aliases.values())+'</urlset>'

    def test_imported_copies_are_forwarded_without_changing_primary_articles(self):
        updated=c.transform(self.files,self.aliases,self.forwards)
        for route,target in self.aliases.items():
            primary=urlsplit(target).path.lstrip('/')+'index.html'
            self.assertEqual(updated[primary],self.files[primary])
            secondary=route.lstrip('/')+'index.html'
            if route in self.forwards:
                self.assertIn('content="0;url='+target+'"',updated[secondary])
                self.assertIn('content="noindex,follow"',updated[secondary])
                self.assertNotIn('<article>',updated[secondary])
            else:self.assertEqual(updated[secondary],self.files[secondary])
        c.validate(updated,self.aliases)

    def test_second_generation_stays_stable_and_keeps_canonical_sitemap(self):
        first=c.transform(self.files,self.aliases,self.forwards)
        self.assertEqual(c.transform(first,self.aliases,self.forwards),first)
        self.assertEqual(first['sitemap.xml'],self.files['sitemap.xml'])

    def test_section_indexes_only(self):
        sections=c.forwarding(ROOT,kind='section')
        self.assertEqual(len(sections),6)
        for route,target in sections.items():
            self.assertEqual(self.forwards[route],target)
            self.assertNotIn(urlsplit(target).path,self.aliases)
            self.assertEqual(c.remap(route+'index.html?src=a#plan',c.SITE+'/',self.aliases),
                             urlsplit(target).path+'?src=a#plan')
            child=route+'autre-page/'
            self.assertEqual(c.remap(child,c.SITE+'/',self.aliases),child)
        original=self.files['sitemap.xml']
        self.files['sitemap.xml']=original.replace('</urlset>',''.join(
            '<url><loc>'+c.SITE+r+'</loc></url>' for r in sections)+'</urlset>')
        updated=c.transform(self.files,self.aliases,self.forwards,sections=sections)
        self.assertEqual(updated['sitemap.xml'],original)
        for route,target in sections.items():
            page=updated[route.lstrip('/')+'index.html']
            self.assertIn('content="0;url='+target+'"',page)
            self.assertEqual(c.Signals(page).links,[target])
            self.assertIn('Ouvrir la rubrique',page)
            self.assertIn('+location.search+location.hash',page)
        c.validate(updated,self.aliases)
        self.assertEqual(updated,c.transform(updated,self.aliases,self.forwards,sections=sections))

    def test_unregistered_forward_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'outside canonical map'):
            c.transform(self.files,self.aliases,{'/unrelated/':'https://www.vivreanyons.fr/other/'})

if __name__=='__main__':unittest.main()
