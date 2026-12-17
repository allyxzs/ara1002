import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from atlas_rios.core import analyze, chart_svg, demo_places, filter_places, haversine_km, nearest
from atlas_rios.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestAtlas(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_places())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["length_km"], 128)
        self.assertEqual(s["elevation_drop_m"], 976)
        self.assertEqual(s["places"][0]["name"], "Foz Serena")
    def test_haversine(self):
        self.assertAlmostEqual(haversine_km(0, 0, 0, 1), 111.19, places=1)
        self.assertEqual(haversine_km(-22.1, -43.2, -22.1, -43.2), 0)
    def test_nearest_and_filter(self):
        self.assertEqual(nearest(demo_places(), -22.10, -43.20)["place"], "Foz Serena")
        self.assertEqual(len(filter_places(demo_places(), type_="bridge")), 1)
        self.assertEqual(len(filter_places(demo_places(), river="Azul")), 1)
    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        bad = [dict(demo_places()[0], type="castle")]
        with self.assertRaises(ValueError): analyze(bad)
        bad2 = [dict(demo_places()[0], lat=999)]
        with self.assertRaises(ValueError): analyze(bad2)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_places()), chart_svg(demo_places()))
        self.assertIn("Nascente do Verde", chart_svg(demo_places()))
    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1002-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "map", "indicators", "cards", "analyze", "limits"]:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z])' + key + r':"', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/lugares.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["places"])["count"], 6)

if __name__ == "__main__":
    unittest.main()
