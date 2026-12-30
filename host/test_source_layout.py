"""Guard Blood source layout in one shared namespace, not compiler-level imports."""
import re
import unittest
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / 'src'
DECLARATION = re.compile(r'^(?:pub|priv)\s+(fn|struct|enum|const|layer)\s+(\w+)\b(?!\.)', re.M)
REFERENCE = re.compile(r'(?<![\w.])(\w+)\b(\s*\()?')
NON_CODE = re.compile(r'//[^\n]*|"(?:[^"\\]|\\.)*"')


def dependencies(files):
    # Count direct calls and named types/constants, not receiver methods or SDK
    # members. Keep references in interpolated text, but not literal item IDs.
    sources = {}
    owners = {}
    for path in files:
        text = NON_CODE.sub(lambda m: ' '.join(re.findall(r'\$\{([^}]+)\}', m[0]))
                            if m[0].startswith('"') else '', path.read_text(encoding='utf-8'))
        sources[path] = text
        for kind, name in DECLARATION.findall(text):
            owners[name] = (path, kind)
    for path, text in sources.items():
        for name, call in REFERENCE.findall(text):
            if name not in owners:
                continue
            target, kind = owners[name]
            if target != path and (kind != 'fn' or call):
                yield path, target, name


class SourceLayout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = sorted(SRC.rglob('*.blood'))
        cls.links = set(dependencies(cls.files))

    def test_release_includes_production_files(self):
        self.assertTrue(self.files, 'No production sources found')
        for path in self.files:
            self.assertFalse(path.name == 'tests.blood' or path.name.endswith(
                ('_test.blood', '_tests.blood', '_spec.blood')), f'Marrow excludes {path} during fusion')

    def test_direct_dependencies_are_acyclic(self):
        self.assertTrue(any(name == 'MaLiveState' for _, _, name in self.links),
                        'No live-state references detected; check the Blood scanner')
        for level in ('file', 'domain'):
            with self.subTest(level=level):
                graph = TopologicalSorter()
                reasons = {}
                for source, target, name in sorted(self.links):
                    a, b = source.relative_to(SRC), target.relative_to(SRC)
                    if level == 'domain':
                        a, b = a.parts[0], b.parts[0]
                    if a != b:
                        graph.add(a, b)
                        reasons[b, a] = name
                try:
                    graph.prepare()
                except CycleError as error:
                    cycle = error.args[1]
                    self.fail('; '.join(f'{b} uses {reasons[a, b]} from {a}'
                                        for a, b in zip(cycle, cycle[1:])))
