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

    def run_spec(self, *args, text=None):
        return subprocess.run([sys.executable, ROOT / 'host/crop_addon.py', '-', *args],
                              input=text or json.dumps(self.spec), capture_output=True, text=True)

    def test_preview_uses_the_same_defaults_as_generation_without_writing(self):
        self.spec['crops']['wax'] = {'tier': 2, 'ingredient': 'minecraft:honeycomb'}
        self.spec['prefer'] = {'c:ingots/tin': 'alloys:tin_ingot'}
        result = self.run_spec('--preview')
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertTrue(plan['rebuild'])
        self.assertIn('garden:honey_seeds', plan['warnings'][0])
        self.assertIn('garden:wax_seeds', plan['warnings'][0])
        self.assertFalse(self.out.exists())
        result = self.run_spec(self.out)
        self.assertEqual(result.returncode, 0, result.stderr)
        for seed, rule in plan['seeds'].items():
            name = seed.split(':')[1].removesuffix('_seeds')
            self.assertEqual(rule['conversion'], self.read(f'data/garden/recipe/{name}.json')['result'])
        self.assertEqual(self.read('data/garden/mysticalagriculture/outputs/preferences.json'),
                         {'version': 1, 'prefer': self.spec['prefer']})

    def test_existing_provider_needs_no_companion_or_conversion_recipe(self):
        plant = {'seed': 'orchard:kernel', 'property': 'stage', 'max_age': 3}
        self.spec = {'mod': 'orchard', 'plants': {'shrub': plant},
                     'crops': {'ruby': {'tier': 4, 'ingredient': '#c:gems/ruby'}}}
        result = self.run_spec('--data-only', self.out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.read('data/orchard/mysticalagriculture/plants/shrub.json'), plant)
        self.assertEqual(self.read('data/orchard/mysticalagriculture/crops/ruby.json'), self.spec['crops']['ruby'])
        self.assertEqual(len([p for p in self.out.rglob('*') if p.is_file()]), 2)
        self.assertFalse(json.loads(self.run_spec('--data-only', '--preview').stdout)['rebuild'])

    def test_duplicate_or_unsafe_rules_never_write(self):
        for text in ['{"mod":"test","mod":"other","prefer":{"c:x":"mod:x"}}',
                     '{"mod":"test","prefer":{"c:x":"mod:x","c:x":"mod:y"}}',
                     '{"mod":"test","prefer":{"#c:x":"mod:x"}}',
                     '{"mod":"test","prefer":{"c:x":"minecraft:air"}}',
                     '{"mod":"test","plants":{"../shrub":{"seed":"a:s","property":"stage","max_age":3}}}',
                     '{"mod":"test","plants":{"shrub":{"seed":"a:s","property":"stage","max_age":true}}}']:
            with self.subTest(text=text):
                self.assertNotEqual(self.run_spec('--data-only', self.out, text=text).returncode, 0)
                self.assertFalse(self.out.exists())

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
