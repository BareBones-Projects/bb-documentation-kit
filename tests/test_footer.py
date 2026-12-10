# BAREBONES PROJECTS® | CULTURE BY CONCEPT
# © 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
import unittest, json, re
from pathlib import Path
from PIL import Image, ImageChops
import generate_footer as g
R=Path(__file__).resolve().parents[1]
class FooterTests(unittest.TestCase):
 def test_unknown_profiles_omitted(self):
  links=g.enabled_links(g.load_config()); self.assertEqual([x['id'] for x in links],['github','developer'])
 def test_reject_unsafe_url(self):
  for u in ['javascript:alert(1)','http://example.com','https://','https://user:pass@example.com','https://example.com/\n']:
   with self.assertRaises(ValueError):g.validate_url(u)
 def test_nested_paths(self):
  s=g.markdown(g.load_config(),'../assets');self.assertIn('../assets/footers/FOOTER.gif',s);self.assertIn('https://github.com/BareBones-Projects',s);self.assertNotIn('instagram.com',s)
 def test_generated_assets(self):
  with Image.open(R/'assets/footers/FOOTER.gif') as im:
   self.assertEqual(im.size,(1200,240));self.assertEqual(im.n_frames,24);self.assertEqual(im.info['loop'],0)
   a=im.convert('RGB');im.seek(12);b=im.convert('RGB');bbox=ImageChops.difference(a,b).getbbox();self.assertIsNotNone(bbox);self.assertGreaterEqual(bbox[1],208)
  with Image.open(R/'assets/footers/FOOTER.png') as im:self.assertEqual(im.info['Brand'],'BAREBONES PROJECTS®')
 def test_all_templates(self):
  for d in g.DOCS:
   s=(R/'snippets'/f'{d}.md').read_text();self.assertIn(f'assets/banners/{d}.gif',s);self.assertIn('assets/footers/FOOTER.gif',s)
 def test_web_accessibility(self):
  s=(R/'web/footer-demo.html').read_text();self.assertIn(':focus-visible',s);self.assertIn('prefers-reduced-motion',s);self.assertIn(':hover',s);self.assertNotIn('href="#"',s)
if __name__=='__main__':unittest.main()
