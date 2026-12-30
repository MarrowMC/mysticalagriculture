import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CropAddon(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name) / "garden"
        self.source = Path(temp.name) / "input.json"
        self.spec = json.loads((ROOT / "examples/garden.json").read_text())

    def generate(self):
        self.source.write_text(json.dumps(self.spec))
        return subprocess.run([sys.executable, ROOT / "host/crop_addon.py", self.source, self.out],
                              capture_output=True, text=True)

    def read(self, path):
        return json.loads((self.out / path).read_text())

    def test_generates_both_crops_in_the_addons_namespace(self):
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"mysticalagriculture"', (self.out / 'marrow.blood').read_text())
        for name, spec in self.spec['crops'].items():
            rule = self.read(f'data/garden/mysticalagriculture/crops/{name}.json')
            self.assertEqual(rule, {k: spec[k] for k in ('tier', 'ingredient')})
            recipe = self.read(f'data/garden/recipe/{name}.json')
            self.assertEqual(recipe['result'], {'id': spec.get('result', spec['ingredient']), 'count': spec['yield']})
            self.assertEqual(recipe['key'], {'E': f'garden:{name}_essence'})
            loot = self.read(f'data/garden/loot_table/blocks/{name}_crop.json')['pools']
            self.assertEqual([p['entries'][0]['name'] for p in loot], [f'garden:{name}_seeds', f'garden:{name}_essence'])
            self.assertEqual(loot[1]['condition']['blocks'], f'garden:{name}_crop')
            self.assertEqual(loot[1]['condition']['state'], {'age': '7'})
            variants = self.read(f'assets/garden/blockstates/{name}_crop.json')['variants']
            self.assertEqual(set(variants), {f'age={i}' for i in range(8)})
        self.assertNotEqual(self.generate().returncode, 0, 'must not overwrite an existing mod')

    def test_invalid_definitions_leave_no_output(self):
        for key, value in [('tier', True), ('tier', 0), ('tier', 6), ('yield', 65),
                           ('ingredient', '#c:gems/ruby'), ('ingredient', '../bad'),
                           ('result', 'minecraft:air'), ('teir', 1)]:
            with self.subTest(key=key, value=value):
                self.spec['crops']['honey'] = dict({'tier': 2, 'ingredient': 'garden:gold'}, **{key: value})
                self.assertNotEqual(self.generate().returncode, 0)
                self.assertFalse(self.out.exists())
        self.spec['crops'] = {'../outside': {'tier': 2, 'ingredient': 'garden:gold'}}
        self.assertNotEqual(self.generate().returncode, 0)
        self.assertFalse(self.out.exists())
