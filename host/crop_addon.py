#!/usr/bin/env python3
"""Create a standalone Marrow source mod from a resource crop list. No dependencies."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MA = 'mysticalagriculture'


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r'[a-z][a-z0-9_]{0,47}', value):
        raise ValueError(f'invalid mod or crop name: {value!r}')
    return value


def item(value):
    if not isinstance(value, str) or not re.fullmatch(r'[a-z0-9_.-]+:[a-z0-9_./-]+', value):
        raise ValueError(f'expected namespace:item, got {value!r}')
    owner, path = value.split(':')
    if (value == 'minecraft:air' or max(len(owner), len(path)) > 128
            or any(p in ('', '.', '..') for p in path.split('/'))):
        raise ValueError(f'invalid resource: {value}')
    return value


def validate(spec):
    if not isinstance(spec, dict) or set(spec) != {'mod', 'crops'}:
        raise ValueError('expected mod and crops')
    mod = identifier(spec['mod'])
    if mod in (MA, 'minecraft', 'marrow', 'content', 'std'):
        raise ValueError(f'reserved namespace: {mod}')
    crops = spec['crops']
    if not isinstance(crops, dict) or not crops:
        raise ValueError('crops must be a nonempty object')
    for name, crop in crops.items():
        identifier(name)
        if not isinstance(crop, dict) or set(crop) - {'tier', 'ingredient', 'result', 'yield', 'model'}:
            raise ValueError(f'{name}: unexpected crop fields')
        for field, number, maximum in [('tier', crop.get('tier'), 5), ('yield', crop.get('yield', 1), 64)]:
            if type(number) is not int or not 1 <= number <= maximum:
                raise ValueError(f'{name}: {field} must be an integer from 1 to {maximum}')
        ingredient = crop.get('ingredient')
        if not isinstance(ingredient, str):
            raise ValueError(f'{name}: missing ingredient')
        item(ingredient.removeprefix('#'))
        item(crop.get('result', ingredient))  # A tag cannot be a crafting output.
        model = identifier(crop.get('model', 'diamond'))
        for path in [f'block/{model}_crop', f'item/{model}_seeds', f'item/{model}_essence']:
            if not (ROOT / f'assets/{MA}/models/{path}.json').is_file():
                raise ValueError(f'{name}: no built-in model {path}')
    return mod, crops


def generate(spec, out):
    mod, crops = validate(spec)
    # Both the main mod and generated addons compile the same registration code.
    sources = [(ROOT / 'src' / path).read_text(encoding='utf-8')
               for path in ('catalog/content_types.blood', 'catalog/crop_registration.blood')]
    sdk = re.search(r'sdk: "([^"]+)"', (ROOT / 'marrow.blood').read_text()).group(1)
    out.mkdir(parents=True, exist_ok=False)

    def write(path, data):
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if not isinstance(data, str):
            data = json.dumps(data, indent=2) + '\n'
        target.write_text(data, encoding='utf-8')

    write('marrow.blood', f'''Mod {{
    id: "{mod}"
    name: "{mod} resource crops"
    version: "0.1.0"
    side: .Both
    sdk: "{sdk}"
    mc: ["26.4.1"]
    namespaces: ["{mod}"]
    caps: []
    hooks: []
    deps: ["{MA}"]
}}
''')
    write('package.blood', f'''Package {{
    name: "{mod}"
    caps: []
    unloaded: ["marrow.blood", "mods/{mod}/marrow.blood"]
    deps: [Dep {{ name: "content", caps: [] }}]
}}
''')
    lines = [f'namespace {mod}', '']
    for source in sources:
        lines.append(source.removeprefix(f'namespace {MA}\n\n'))
    lines += ['pub fn register_content(mut b: content.ContentPackBuilder) {',
              f'    register_crop_age(mut b, "{mod}")']
    labels = {}
    for name, crop in sorted(crops.items()):
        lines.append(f'    register_resource_crop(mut b, "{mod}", "{name}")')
        key = f'{mod}:{name}'
        model = crop.get('model', 'diamond')
        display = name.replace('_', ' ').title()
        labels[f'block.{mod}.{name}_crop'] = f'{display} Crop'
        for suffix in ('seeds', 'essence'):
            labels[f'item.{mod}.{name}_{suffix}'] = f'{display} {suffix.title()}'
            write(f'assets/{mod}/items/{name}_{suffix}.json', {
                'model': {'type': 'minecraft:model', 'model': f'{MA}:item/{model}_{suffix}'}})
        variants = {f'age={i}': {'model': f'{MA}:block/mystical_resource_crop_{i}'} for i in range(7)}
        variants['age=7'] = {'model': f'{MA}:block/{model}_crop'}
        write(f'assets/{mod}/blockstates/{name}_crop.json', {'variants': variants})
        write(f'data/{mod}/{MA}/crops/{name}.json', {k: crop[k] for k in ('ingredient', 'tier')})
        write(f'data/{mod}/recipe/{name}.json', {
            'type': 'minecraft:crafting_shaped', 'pattern': ['EEE', 'E E', 'EEE'], 'key': {'E': key + '_essence'},
            'result': {'id': crop.get('result', crop['ingredient']), 'count': crop.get('yield', 1)}})
        write(f'data/{mod}/loot_table/blocks/{name}_crop.json', {
            'type': 'minecraft:block', 'pools': [
                {'rolls': 1, 'entries': [{'type': 'minecraft:item', 'name': key + '_seeds'}]},
                {'rolls': 1, 'condition': {'type': 'minecraft:match_block', 'blocks': key + '_crop', 'state': {'age': '7'}},
                 'entries': [{'type': 'minecraft:item', 'name': key + '_essence'}]}]})
    write('crops.blood', '\n'.join(lines + ['}', '']))
    write(f'assets/{mod}/lang/en_us.json', labels)
    for tag, suffix in [('block/crops', 'crop'), ('item/seeds', 'seeds'), ('item/essences', 'essence')]:
        write(f'data/{MA}/tags/{tag}.json', {'replace': False, 'values': [f'{mod}:{n}_{suffix}' for n in sorted(crops)]})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('output', type=Path, help='new directory outside the main mod')
    args = parser.parse_args()
    try:
        generate(json.loads(args.spec.read_text(encoding='utf-8')), args.output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
