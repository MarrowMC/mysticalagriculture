#!/usr/bin/env python3
"""Preview or generate a Marrow crop addon or server data for an existing pack."""
import argparse
import json
import re
import sys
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


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f'duplicate field: {key}')
        fields[key] = value
    return fields


def seed_rule(name, crop, data_only):
    fields = {'tier', 'ingredient'}
    if not data_only:
        fields.update(('result', 'yield', 'model'))
    if not isinstance(crop, dict) or set(crop) - fields:
        raise ValueError(f'{name}: unexpected crop fields; allowed: {sorted(fields)}')
    tier = crop.get('tier')
    if type(tier) is not int or not 1 <= tier <= 5:
        raise ValueError(f'{name}: tier must be an integer from 1 to 5')
    ingredient = crop.get('ingredient')
    if not isinstance(ingredient, str):
        raise ValueError(f'{name}: missing ingredient')
    item(ingredient.removeprefix('#'))
    rule = {'tier': tier, 'ingredient': ingredient}
    if data_only:
        return rule
    count = crop.get('yield', 1)
    if type(count) is not int or not 1 <= count <= 64:
        raise ValueError(f'{name}: yield must be an integer from 1 to 64')
    if ingredient.startswith('#') and 'result' not in crop:
        raise ValueError(f'{name}: a tagged ingredient needs a concrete result item')
    rule['conversion'] = {'id': item(crop.get('result', ingredient)), 'count': count}
    model = identifier(crop.get('model', 'diamond'))
    for path in [f'block/{model}_crop', f'item/{model}_seeds', f'item/{model}_essence']:
        if not (ROOT / f'assets/{MA}/models/{path}.json').is_file():
            raise ValueError(f'{name}: no built-in model {path}')
    rule['model'] = model
    return rule


def plan(spec, data_only=False):
    if not isinstance(spec, dict) or 'mod' not in spec or set(spec) - {'mod', 'crops', 'plants', 'prefer'}:
        raise ValueError('expected mod and one or more of crops, plants, prefer')
    mod = identifier(spec['mod'])
    if mod in (MA, 'minecraft', 'marrow', 'content', 'std'):
        raise ValueError(f'reserved namespace: {mod}')
    crops, plants, prefer = (spec.get(k, {}) for k in ('crops', 'plants', 'prefer'))
    if not all(isinstance(group, dict) for group in (crops, plants, prefer)) or not any((crops, plants, prefer)):
        raise ValueError('supply at least one rule in crops, plants or prefer')
    if not data_only and (plants or not crops):
        raise ValueError('use --data-only for registered plants or preferences without new crops')
    for tag, output in prefer.items():
        item(tag)
        item(output)
    for name, plant in plants.items():
        identifier(name)
        if not isinstance(plant, dict) or set(plant) != {'seed', 'property', 'max_age'}:
            raise ValueError(f'{name}: expected seed, property and max_age')
        item(plant['seed'])
        identifier(plant['property'])
        if type(plant['max_age']) is not int or not 1 <= plant['max_age'] <= 1000:
            raise ValueError(f'{name}: max_age must be an integer from 1 to 1000')
    seeds, claims, warnings = {}, {}, []
    for name in sorted(crops):
        seed = f'{mod}:{identifier(name)}_seeds'
        if name + '_crop' in plants:
            raise ValueError(f'{name}_crop: choose either a plant adapter or a resource crop')
        rule = seed_rule(name, crops[name], data_only)
        key = rule['tier'], rule['ingredient']
        if key in claims:
            warnings.append(f'{seed} shares a tier and ingredient with {claims[key]}; the first recipe wins')
        claims.setdefault(key, seed)
        seeds[seed] = rule
    return {'mod': mod, 'rebuild': not data_only, 'seeds': seeds, 'plants': plants,
            'prefer': prefer, 'warnings': warnings}


def generate(spec, out, data_only=False):
    pack = plan(spec, data_only)
    mod = pack['mod']
    for warning in pack['warnings']:
        print(f'warning: {warning}', file=sys.stderr)
    crops = {name: pack['seeds'][f'{mod}:{name}_seeds'] for name in sorted(spec.get('crops', {}))}
    out.mkdir(parents=True, exist_ok=False)

    def write(path, data):
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if not isinstance(data, str):
            data = json.dumps(data, indent=2) + '\n'
        target.write_text(data, encoding='utf-8')

    for name, crop in crops.items():
        write(f'data/{mod}/{MA}/crops/{name}.json', {k: crop[k] for k in ('ingredient', 'tier')})
    for name, plant in pack['plants'].items():
        write(f'data/{mod}/{MA}/plants/{name}.json', plant)
    if pack['prefer']:
        write(f'data/{mod}/{MA}/outputs/preferences.json', {'version': 1, 'prefer': pack['prefer']})
    if data_only:
        return

    # Both the main mod and generated addons compile the same registration code.
    sources = [(ROOT / 'src' / path).read_text(encoding='utf-8')
               for path in ('catalog/content_types.blood', 'catalog/crop_registration.blood')]
    sdk = re.search(r'sdk: "([^"]+)"', (ROOT / 'marrow.blood').read_text()).group(1)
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
    for name, crop in crops.items():
        lines.append(f'    register_resource_crop(mut b, "{mod}", "{name}")')
        key = f'{mod}:{name}'
        model = crop['model']
        display = name.replace('_', ' ').title()
        labels[f'block.{mod}.{name}_crop'] = f'{display} Crop'
        for suffix in ('seeds', 'essence'):
            labels[f'item.{mod}.{name}_{suffix}'] = f'{display} {suffix.title()}'
            write(f'assets/{mod}/items/{name}_{suffix}.json', {
                'model': {'type': 'minecraft:model', 'model': f'{MA}:item/{model}_{suffix}'}})
        variants = {f'age={i}': {'model': f'{MA}:block/mystical_resource_crop_{i}'} for i in range(7)}
        variants['age=7'] = {'model': f'{MA}:block/{model}_crop'}
        write(f'assets/{mod}/blockstates/{name}_crop.json', {'variants': variants})
        write(f'data/{mod}/recipe/{name}.json', {
            'type': 'minecraft:crafting_shaped', 'pattern': ['EEE', 'E E', 'EEE'], 'key': {'E': key + '_essence'},
            'result': crop['conversion']})
        write(f'data/{mod}/loot_table/blocks/{name}_crop.json', {
            'type': 'minecraft:block', 'pools': [
                {'rolls': 1, 'entries': [{'type': 'minecraft:item', 'name': key + '_seeds'}]},
                {'rolls': 1, 'condition': {'type': 'minecraft:match_block', 'blocks': key + '_crop', 'state': {'age': '7'}},
                 'entries': [{'type': 'minecraft:item', 'name': key + '_essence'}]}]})
    write('crops.blood', '\n'.join(lines + ['}', '']))
    write(f'assets/{mod}/lang/en_us.json', labels)
    for tag, suffix in [('block/crops', 'crop'), ('item/seeds', 'seeds'), ('item/essences', 'essence')]:
        write(f'data/{MA}/tags/{tag}.json', {'replace': False, 'values': [f'{mod}:{n}_{suffix}' for n in crops]})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', help='JSON file, or - to read from stdin')
    parser.add_argument('output', nargs='?', type=Path, help='new directory outside the main mod')
    parser.add_argument('--preview', action='store_true', help='print the validated plan as JSON, without writing')
    parser.add_argument('--data-only', action='store_true', help='emit only server rules for existing registrations')
    args = parser.parse_intermixed_args()
    if args.preview == (args.output is not None):
        parser.error('choose either --preview or an output directory')
    try:
        text = sys.stdin.read() if args.spec == '-' else Path(args.spec).read_text(encoding='utf-8')
        spec = json.loads(text, object_pairs_hook=unique_fields)
        if args.preview:
            print(json.dumps(plan(spec, args.data_only), indent=2, sort_keys=True))
        else:
            generate(spec, args.output, args.data_only)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
