# Material crops for Blood mods

A material crop uses **an item tag, not a mod ID**, for seed infusion and essence conversion. A mod supplies its own items. A pack decides which crops to enable. Mystical Agriculture owns its seed recipes and yields. Nothing scans installed mods to create seeds, replaces inventory stacks or requires a Java mod.

The standalone profile is unchanged: 55 active crops and 87 off. Of the 87, 24 use shared tags directly, 60 use [editable material files](../data/mysticalagriculture/mysticalagriculture/materials/), and three use pack-defined mob bindings. None requires a particular mod ID. Stable crop registration and default tiers stay in Blood. The material files do not register new IDs.

## Supply osmium without depending on Mystical Agriculture

A Blood mod that already registers `foundry:cast_osmium_ingot` and `foundry:refined_osmium_ingot` can publish `data/c/tags/item/ingots/osmium.json`:

~~~json
{"replace":false,"values":["foundry:cast_osmium_ingot","foundry:refined_osmium_ingot"]}
~~~

The pack author [starts from the base profile](CROP_ADDONS.md#start-from-the-shipped-profile), adds `"osmium"` to `integrations.crops` and optionally sets `"prefer":{"c:ingots/osmium":"foundry:refined_osmium_ingot"}` at the top level. The [sample override](../examples/materials.json) illustrates the tag and preference syntax; it deliberately leaves activation to the pack-wide file. Substitute an actual tag member. [Output preferences](CROP_ADDONS.md#choose-a-tagged-output) affect MA’s tagged essence and ore outputs, not the shared tag, seed inputs, other mods or existing stacks.

Either ingot works in any of the four material slots, including a mix. Eight Osmium Essence around an empty center yield four ingots. If neither an exact preference nor a provider order breaks a tie, the conversion pauses and the server lists the valid item IDs. Removed members are never forced back into a tag. Missing input or all ordinary outputs missing? The server skips that crop on reload and logs a warning. A failed tag transfer retries the revision instead of publishing a partial selection.

## Override a recipe without changing providers

Put a complete replacement at `data/mysticalagriculture/mysticalagriculture/materials/osmium.json`, or supply the same object under `materials.osmium` in a Blood pack spec. For example:

~~~json
{
  "tag": "c:ingots/osmium",
  "recipes": [
    {"count": 4},
    {"shape": "row", "output": "c:dusts/osmium", "count": 3}
  ]
}
~~~

- `tag` is a bare item tag ID. Every seed ingredient is taken from it. `output` is also a bare item tag and defaults to `tag`. These are not individual item IDs.
- Each file holds up to 16 ordered recipes. `count` is 1–64. The first matching recipe with a resolved output wins. `row` uses three horizontal essence, `ring` (default) uses eight, and `full` uses nine. A ring may require a `center` item ID or `#tag`. For `shape: "pattern"`, supply `pattern` as one to three equally wide rows, each one to three characters. Use `E` for essence, spaces for empty cells and a single `M` for the optional `center` ingredient. Trim empty outer rows and columns. At least one recipe must work without an extra ingredient, except that a crux crop can require a Nether Star. An empty recipe list explicitly disables the binding.
- Awakened Draconium, Neutronium, Gaia Spirit and Nitro Crystal also require Agradditions, a matching crux, and `crux.top`, `crux.side` and `crux.bottom` item tags. The side tag applies to both left and right. See [Awakened Draconium](../data/mysticalagriculture/mysticalagriculture/materials/awakened_draconium.json). Draconium ore infusion uses `c:ores/draconium`, independently of its ingot tag.
- Higher-priority replacements shadow the whole file. Invalid files never partially apply. Use `/reload` for server rules. The offline tool shows selected bundled rules under `material_preview` and writes only explicit `materials` overrides. It cannot prove which tags are populated in a running world.
- Tags like `c:stones/marble` and `c:presses/logic` are contracts for providers or pack authors to populate, not claims about which tags a particular mod supplies. The older MA marble, limestone and neutronium tags forward to the common tags. For older packs, publish the common tag or point the binding at your own tag.

## Bind a mob crop

Blizz, Blitz and Basalz keep their existing seed, essence and Soul Jar IDs. The pack supplies a registered entity, a usable output tag and recipes. For example, select `blizz` in the pack profile, then supply this object under `materials.blizz` or in `materials/blizz.json`:

~~~json
{"entity":"foundry:blizz","extraction":"#c:rods/blizz","tag":"c:rods/blizz","recipes":[{"count":1}]}
~~~

The seed still takes full jars, not rods. Optional `extraction` accepts a concrete item ID or `#tag` and supplies half a soul per item. Omit it to rely on entity capture alone. The server validates entity IDs and replaces the capture and extraction mappings together on reload. A mob cannot be bound twice.

## Example material mappings

For every bundled mapping and its precise grid layout, see [the material files](../data/mysticalagriculture/mysticalagriculture/materials/).

The right column lists essence spent and result count. Unmarked outputs reuse the seed tag. **Basalt** had no conversion from Basalt Essence: the existing vanilla basalt recipe uses Nether and Ice Essence. Its binding stays off until a pack supplies a recipe, rather than assigning a new yield.

| Crop | Input tag | Essence → output |
|---|---|---|
| `signalum` | `c:ingots/signalum` | 8 → 4 |
| `lumium` | `c:ingots/lumium` | 8 → 4 |
| `enderium` | `c:ingots/enderium` | 8 → 2 |
| `hop_graphite` | `c:ingots/hop_graphite` | 8 → 3 |
| `amethyst_bronze` | `c:ingots/amethyst_bronze` | 8 → 4 |
| `slimesteel` | `c:ingots/slimesteel` | 8 → 4 |
| `pig_iron` | `c:ingots/pig_iron` | 8 → 4 |
| `cobalt` | `c:ingots/cobalt` | 8 → 3 |
| `rose_gold` | `c:ingots/rose_gold` | 8 → 3 |
| `manyullyn` | `c:ingots/manyullyn` | 8 → 2 |
| `queens_slime` | `c:ingots/queens_slime` | 8 → 2 |
| `hepatizon` | `c:ingots/hepatizon` | 8 → 2 |
| `osmium` | `c:ingots/osmium` | 8 → 4 |
| `fluorite` | `c:gems/fluorite` | 8 → 8 |
| `refined_glowstone` | `c:ingots/refined_glowstone` | 8 → 3 |
| `refined_obsidian` | `c:ingots/refined_obsidian` | 8 → 2 |
| `marble` | `c:stones/marble` | 3 → 6; 8 + `mysticalagriculture:aquamarine_essence` → 16 |
| `limestone` | `c:stones/limestone` | 3 → 6; 8 → 16 |
| `basalt` | `c:stones/basalt` | Pack recipe required |
| `compressed_iron` | `c:ingots/compressed_iron` | 8 → 6 |
| `draconium` | `c:ingots/draconium` | 8 → 1 |
| `yellorium` | `c:ingots/yellorium` | 8 → 4 |
| `cyanite` | `c:ingots/cyanite` | 8 → 3 |
| `certus_quartz` | `c:gems/certus_quartz` | 8 → 6; 3 → 3 `c:dusts/certus_quartz`; 8 + `#c:gems/certus_quartz` → 1 `c:presses/calculation`; 8 + `#c:gems/diamond` → 1 `c:presses/engineering`; 8 + `#c:ingots/gold` → 1 `c:presses/logic`; 8 + `#c:silicon` → 1 `c:presses/silicon` |
| `fluix` | `c:gems/fluix` | 8 → 6; 3 → 3 `c:dusts/fluix` |
| `awakened_draconium` | `c:ingots/draconium_awakened` | 9 → 3 `c:nuggets/draconium_awakened` |
| `neutronium` | `c:ingots/neutronium` | 9 → 3 `c:nuggets/neutronium` |

## Verification

[Native tests](../tests/native/material_tests.blood) exercise opt-in, live preference fallback, input/output remapping, missing outputs, invalid files and crux requirements. [Pack tests](../.packtools/materials_tests.blood) validate the shipped mappings and generated overrides. For the [live osmium scenario](../tests/addons/neutral_osmium.json), fuse MA with a test mod named `foundry` registering the two ingots shown above, select osmium, and prefer the refined ingot. No other provider is needed. The driver checks both ingots were consumed, one seed was created and eight essence made four refined ingots.

## Marrow material ownership

**Decision: provider mods own the items. The shared core resolves tags and pack preferences.**

- Providers register their own items and publish tag membership. Their IDs and existing inventory stacks stay intact.
- The core answers whether an item belongs to a tag and which current member the pack prefers for output. It does not register canonical or fallback items. An empty tag has no output.
- Consumers such as Mystical Agriculture own recipes, quantities and activation. A preference never narrows the set of valid inputs or enables a crop.

For example, two osmium ingots can both satisfy `c:ingots/osmium` while the pack chooses one for newly crafted outputs. Neither ingot is converted in storage.

**Shared core output rule:** Count distinct eligible items, not provider mods. With no candidates, there is no output. With one, use it automatically. With multiple candidates, use the pack's preferences. If they do not select one current member, report the ambiguity rather than choosing by registry order.

**Pack preferences:** Support both a global provider priority and individual material preferences. A valid individual preference wins. If the preferred item is no longer eligible, warn with the tag and unavailable item ID, then fall back to the pack’s provider priority. If that still leaves multiple choices unresolved, apply the ambiguity rule below. Both are optional and set by the pack author; the core ships no default provider order.

**Unresolved choices do not block pack startup.** Disable only recipes that need the ambiguous output. The startup warning must name the tag and list the valid item IDs so the pack author can choose one. Recipes that only accept the tag as an input remain usable.

MA implements this policy locally in [output rules](../src/compat/output_rules.blood). The shared Marrow core is a separate follow-up; it is not a dependency of MA.
