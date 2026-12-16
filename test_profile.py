import unittest
from unittest.mock import patch
import build as b

class Profile(unittest.TestCase):
    def setUp(self):
        self.index,self.days=[b.json.loads(b.Path(f'data/{k}.json').read_text()) for k in ('repositories','contributions')]
    def test_assets(self):
        for path,value in b.render(self.index,self.days).items():
            self.assertEqual(b.Path(path).read_text(),value)
            self.assertNotIn('<script',value)
    def test_links(self):
        md=b.Path('README.md').read_text()
        for slug,*_ in b.projects + b.more:
            self.assertIn(slug,self.index)
            self.assertIn('('+b.ROOT+'/'+slug+')',md)
        for path in b.re.findall(r'\]\((?!https:|mailto:)([^)]+)\)',md):
            self.assertTrue(b.Path(path).is_file())
    def test_missing(self):
        with self.assertRaises(ValueError):
            b.render({},self.days)
        with self.assertRaises(ValueError):
            b.calendar('<html>unavailable</html>')
    def test_failure_preserves_snapshot(self):
        with patch.object(b.sys,'argv',['build.py','--refresh']), patch.object(b,'discover',return_value=self.index),patch.object(b,'get',side_effect=TimeoutError),patch.object(b.Path,'write_text') as write:
            with self.assertRaises(TimeoutError):
                b.main()
            write.assert_not_called()
    def test_motion(self):
        self.assertIn('prefers-reduced-motion:no-preference',b.hero())
        self.assertIn("@keyframes ride",b.hero())
    def test_real_calendar(self):
        svg=b.history(self.days)
        self.assertEqual(svg.count('<title>'),len(self.days)+1)
        for day,n in self.days.items():
            self.assertIn(f'<title>{day} · {n}</title>',svg)
    def test_all_motion(self):
        for svg in [b.hero(),b.history(self.days)]:
            self.assertIn('@media(prefers-reduced-motion:no-preference)',svg)
            self.assertIn('@keyframes',svg)
    def test_project_art(self):
        for slug,title,*_ in b.projects:
            art=b.project(slug,title)
            self.assertIn('@keyframes',art)
            self.assertIn('prefers-reduced-motion:no-preference',art)
            self.assertIn(f'(assets/{slug}.svg)]({b.ROOT}/{slug})',b.Path('README.md').read_text())
    def test_sections(self):
        md=b.Path('README.md').read_text()
        for heading in ['Let’s connect','Education','Experience','Highlights','About me','Currently exploring','Skills & tech stack','Featured projects']:
            self.assertIn('## '+heading,md)
        self.assertIn('mailto:',md)
        self.assertIn("## More projects",md)
    def test_statistics(self):
        chart,best,counts=b.stats({'a':'Python','b':None,'c':'Python'},dict(enumerate([1,3,0,2,2,1,0])))
        self.assertEqual(best,3)
        self.assertEqual(counts,{'Python':2})
        self.assertIn('Python 2',chart)
    def test_self_contained(self):
        for asset in b.Path('assets').glob('*.svg'):
            root=b.ET.parse(asset).getroot()
            self.assertLess(asset.stat().st_size,1000000)
            for node in root.iter():
                for key,val in node.attrib.items():
                    if key.endswith('href'):
                        self.assertTrue(val.startswith(('data:image/','#')))
    def test_calendar_sunday(self):
        sample={'2026-12-12':1,'2026-12-13':2}
        root=b.ET.fromstring(b.history(sample))
        actual=[(n.get('x'),n.get('y')) for n in root if n.get('height')=='15' and len(n)]
        self.assertEqual(actual,[('24','151'),('42','43')])
    def test_metadata(self):
        for asset in b.Path('assets').glob('*.svg'):
            root=b.ET.parse(asset).getroot()
            self.assertTrue(root.get('viewBox'))
            for tag in ['title','desc']:
                self.assertTrue(root.findtext('{*}'+tag))
            self.assertIn('prefers-color-scheme',asset.read_text())
        self.assertNotIn('![](',b.Path('README.md').read_text())
    def test_claims(self):
        md=b.Path('README.md').read_text()
        for phrase in ['B.Tech','93.41%','0.627 macro-F1','47,550','21 unseen patients','13.13%','1.77%','15.29-cycle','five seeds','100 NASA C-MAPSS','262 held-out','27 automated tests']:
            self.assertIn(phrase,md)
        self.assertNotIn('B.'+'E.',md)
    def test_full_motion(self):
        expected={'signature':['skywind','ride','flap','dawn','ripple'],'agentbreak':['trial'],'aeropulse':['jet'],'aresatlas':['orbit'],'ResQGrid':['dispatch'],'rhythmscope':['beats'],'pulsedesk-ai':['search'],'dns-resolution-tracer':['query'],'footer':['vinyl','mix']}
        if b.json.loads(b.Path('data/settings.json').read_text())['show_analytics']:
            expected['history']=['rail']
        for slug,loops in expected.items():
            source=b.Path(f'assets/{slug}.svg').read_text()
            for name in loops:
                self.assertRegex(source,rf'animation:{name} [^;}}]*infinite',slug)
