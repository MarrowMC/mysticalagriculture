# Crop addons

Choose the integration that matches what your mod already owns:

- **My Blood mod supplies a material.** [Publish a common item tag](MATERIALS.md) and let the pack select the crop. No bundled crop requires a particular provider mod.
- **Two mods supply the same material.** Keep the shared tag and [choose the output](#choose-a-tagged-output). No new crop or rebuild is needed.
- **I have a resource, but no plant.** Generate a companion source mod below.
- **I already register a seed, crop and essence.** Ship one [resource crop rule](#resource-crop-rule) with your mod.
- **I want to customize the Ore Infuser.** [Define recipes per crop](#ore-infuser-recipes) without editing the mod.
- **My plant drops its own produce.** Use the [farming adapter](#farming-adapter). No essence or seed recipe is required.

## Start from the shipped profile

An explicit `integrations` object replaces the entire standalone selection. To add a crop without dropping the defaults, start with the actual [base profile](../data/mysticalagriculture/mysticalagriculture/base_progression.json). From the repository root:

~~~sh
cd .packtools
blood run -- --init my_pack > ../my_pack.json
# Edit ../my_pack.json, e.g. append "tin" to integrations.crops.
blood run -- --data-only --preview ../my_pack.json
blood run -- --data-only ../my_pack.json ../../my_pack-rules
~~~

Use a new filename for the redirected output. `--init` prints an editable spec to stdout, not a datapack. It validates the pack name and the shipped selection and never changes the base file. Copy the generated `data/` directory into your server datapack.

Read `profile` in the preview before generating. It lists enabled and disabled modules, selected crop names and tier overrides. A selected crop still needs any required provider and ingredients. The selection source is:

- `base`: no `integrations` field. The preview uses the local standalone defaults for cost estimates. No selection file is written, so an existing server selection is left alone.
- `replacement`: the spec provides a complete selection, including when it is `{}`. For example, selecting only tin leaves all four optional modules off. A starter exported by `--init` is also a replacement: it copies today's defaults, not future changes.
- `unavailable`: the spec omits the selection and the local base file could not be read. Module lists and cost estimates are empty, not a claim that all modules are disabled.

Neither `profile` nor `inferium_costs` is written into server rules. The offline preview cannot inspect an installed server or its pack priorities.

## Select bundled integrations

**Migration:** Packs that used optional crops should explicitly select them before opening an existing world. Registry IDs stay in place, but unselected integrations no longer provide usable seeds, infusion, reprocessing or essence conversions. Installing a provider, adding an item tag or choosing a preferred output does not activate a crop. The server updates Creative search and the mod tab on join and reload. Existing stacks keep their IDs. A [third-party registry browser](MARROW_UPSTREAM.md#open-item-visibility-in-registry-based-browsers) can still list inactive items.

To retain the standalone ladder, start with [the base profile](../data/mysticalagriculture/mysticalagriculture/base_progression.json) and append your crop names. Put the complete selection here and run `/reload`. The minimal example below deliberately opts out of native modules:

`data/mysticalagriculture/mysticalagriculture/integrations.json`

```json
{"crops": ["tin", "osmium"]}
```

- Use short names from the [bundled declarations](../src/catalog/builtin_crops.blood). Tin accepts a shared tag. [Mapped crops](MATERIALS.md) such as osmium also require a usable tag-based essence output. Sky Stone works through material tags. For Blizz, Blitz and Basalz, [bind an entity and output](MATERIALS.md#bind-a-mob-crop) in your pack. Listing osmium selects no other crop.
- For an integration recipe based on a **base crop**, select its exact result under `conversions`. For example, `{"conversions":["quarry:crimsite"]}` enables that stone-essence recipe if the named item is registered. Recipes that need an extra optional essence still require that crop.
- The highest-priority file replaces the whole selection. With no explicit selection the standalone profile applies. `{}` and malformed explicit selections enable no bundled integrations. A transfer interrupted by reload is retried without changing the current selection. Base crops do not need to be listed.
- With the Blood tool, put this same object under `integrations` in **one** pack input. This differs from top-level `crops`, which defines new resource crops owned by the named mod. Explicit addon and plant files continue to work without a second opt-in. A companion should leave pack-wide choices to the pack author.

For the standalone economy, configurable crafting stone durability, tier overrides and boss-drop settings, see [Seed progression](PROGRESSION.md). The [endgame example](../examples/endgame.json) is a data-only input, not a default selection.

## Choose a tagged output

After you select tin, if two Blood mods put ingots in `#c:ingots/tin`, both work in the same tier-3 tin seed recipe. To choose which ingot comes back from **eight tin essence**, put this file in an enabled server datapack and run `/reload`. No companion mod is needed.

`data/kitchen/mysticalagriculture/outputs/metals.json`

```json
{
  "version": 1,
  "providers": ["foundry", "alloys"],
  "prefer": {"c:ingots/tin": "alloys:tin_ingot"}
}
```

Replace the example item with a real member of your tag. Keys are tag IDs **without** `#`; values are concrete item IDs. One file can cover several tags. The example returns four ingots; it changes neither the yield nor the accepted seed ingredients. Both tagged essence conversions and Ore Infuser outputs follow this policy. Fixed outputs, generated vanilla recipes, other mods and existing stacks are unchanged.

- A single eligible item wins automatically. An empty tag produces nothing. A valid exact choice wins over the provider list **for that tag only**. In this example, tin ingots come from `alloys` even when `foundry` supplies them. Dust and ore can have different choices.
- If the preferred item disappears, the server warns and tries the first listed namespace with an eligible item. Two items from that namespace are a tie, not permission to try another namespace. If multiple items remain unresolved, only those outputs pause. The warning lists the tag and eligible IDs. Inputs still accept every member. No registry-order fallback.
- In the Blood tool put `providers`, `prefer` or both at the top level. A provider list contains unique namespaces, not individual item IDs.
- For the same resource ID, higher layers override individual `prefer` entries. The highest `providers` list replaces the entire lower list; `[]` clears it, omission inherits it. Across different resource IDs, the first file in resource-ID order claims each tag and the first explicit list wins. To change a choice, replace that file rather than adding a competing one.
- Invalid JSON, duplicate keys, unknown fields, unsupported versions or malformed IDs reject that output file. Unknown conversion tags and absent members warn per entry. A failed resource transfer retries without publishing partial changes.

## Preview or script a pack

The [kitchen example](../examples/kitchen.json) combines an explicit tin selection, an existing shrub adapter and an output rule. The IDs are illustrative. Use the namespace of the mod that owns the blocks; use a separate input per namespace. For preferences alone, choose your pack namespace and omit both `plants` and `crops`.

```sh
cd .packtools
blood run -- --data-only --preview ../examples/kitchen.json
blood run -- --data-only ../examples/kitchen.json ../../kitchen-rules
```

Copy the generated `data/` into an existing server datapack. This is not a standalone pack: it adds no manifest, items, assets, loot or conversion recipes. In this mode each `crops` entry names an existing registration and accepts `tier`, `ingredient` and optional `crux` and `reprocess`. Each `plants` entry names a block and uses the [adapter fields](#farming-adapter).

Use `--preview` instead of a destination to get JSON without writing files. `material_preview` shows shipped rules for selected material crops; `materials` contains only explicit file replacements. It shows the seed IDs, tier, ingredient, conversion where generated, preferences and whether new registrations require rebuilding. It catches identical tier/ingredient pairs **within the input**. Only the running server knows installed IDs, active recipes and live tag membership. Check its log after reload for counts and up to 12 warnings per revision. Overlap checks compare identical items or identical tags, not the intersections of different tags.

Scripts can pipe JSON to the same Blood tool. Run from `.packtools/` so it can find the parent manifest and models:

```sh
blood run -- --preview - < ../examples/garden.json
```

Replace `--preview -` with `- ../../garden` to generate it. Only the offline tool reads stdin; datapacks never execute code.

## Generate a companion

From the repository root, save this as `crystals.json` or use [garden.json](../examples/garden.json). The Blood tool inherits the parent manifest’s compatibility settings.

```json
{
  "mod": "crystalgarden",
  "crops": {
    "ruby": {"tier": 3, "ingredient": "#c:gems/ruby", "result": "gemworks:ruby", "yield": 2, "model": "diamond"},
    "amber": {"tier": 2, "ingredient": "gemworks:amber"}
  }
}
```

```sh
(cd .packtools && blood run -- ../crystals.json ../../crystalgarden)
```

The output directory must be new. Place it alongside the Mystical Agriculture source mod and any mods supplying the resources in a clean mods directory, not inside this repository. With `MARROW_SDK` pointing to the matching SDK checkout and `MC` set to the target in the manifest:

```sh
marrow fuse --compile ../mods -o crops.clot --mc "$MC" --sdk "$MARROW_SDK" --db ../crop-fuse-db --release
```

Use matching builds on server and clients. The generated mod depends on Mystical Agriculture. Include all direct item providers in the pack; the generator does not install dependencies or invent a missing result item.

- `mod` and crop names use lowercase letters, digits and underscores, starting with a letter. Choose a unique mod ID, not the ID of an already installed provider.
- `tier` is 1–7. Tier 6 requires the pack-wide `agradditions` module. Tier 7 requires both `agradditions` and `bloodium`. Providers can declare a high tier without selecting any module; the server skips unavailable tiers with a warning. Optional `crux` names a registered non-air block two blocks below the crop (not a tag); this works at every tier. `ingredient` is a registered item or `#namespace:tag`. A tagged ingredient requires a concrete `result`; for an exact item the result defaults to that item.
- `reprocess` is the number of matching essence returned by the Seed Reprocessor for one seed (integer 1–64, default 2). This is independent of crafting yield.
- Eight essence around an empty center yield `yield` items (default 1, range 1–64). Respect the item's own stack limit. Change the generated vanilla recipe for other shapes.
- `model` borrows the seed, essence and mature plant models of a built-in crop (default `diamond`). Replace the generated item and blockstate references to ship custom art. The generator does not copy textures.

For a self-contained test use `examples/garden.json`, which needs only vanilla items. [The live scenario](../tests/addons/garden.json) uses a prosperity seed base, four honeycombs and four Prudentium Essence. It checks the **garden** seeds, not the built-in honey crop, then reprocesses two seeds and infuses one clay block with the four resulting essence. Run it with `marrow mc-driver --scenario tests/addons/garden.json` and your normal driver options against the two-mod fusion.

## Resource crop rule

A mod registering `gemworks:ruby_crop`, `gemworks:ruby_seeds` and `gemworks:ruby_essence` can ship `data/gemworks/mysticalagriculture/crops/ruby.json`:

```json
{"tier": 3, "ingredient": "#c:gems/ruby", "reprocess": 3}
```

The filename supplies the stem and the data namespace owns all three IDs. The crop must expose `age=0` through `age=7`, accept random ticks, and use a seed block item. For an existing Blood mod, the generated `crops.blood` shows the two registration calls: `register_crop_age` once per namespace, then `register_resource_crop` per crop. Merge those calls into the existing content exporter, not a second manifest. If you already define the same age property, reuse it. Supply models, names, tags, loot and an essence conversion recipe as in the generated example. Base block loot must return a seed and, at age 7, one essence; MA adds only bonus drops on ordinary breaks.

The server derives infusion, optional seed crafting, tier checks, fertilizer, scythe harvest and reprocessing from the rule. Infusion uses four material and four tier essence pedestals with a prosperity seed base. The crafting grid, when enabled, requires materials in the corners and tier essence on the edges. This example returns three essence per reprocessed seed; omit `reprocess` for two. Include your crop in `#mysticalagriculture:crops` for effects gated by `#minecraft:crops` and your seed/essence in the corresponding item tags.

Matching is deterministic: built-ins first, then sorted addon file IDs. Avoid overlapping ingredients at the same tier; the first matching recipe wins. A different ingredient can produce the same resource via `result`. No addon can replace a built-in crop through this interface.

## Ore Infuser recipes

An Ore Infuser consumes one base block and a specified amount of one crop’s essence. Define the recipes explicitly. The tool does not infer them from tags, create crops or enable optional integrations.

For an existing crop, put this in a tool input and use `--data-only`. The same `ore_infusions` field also works when generating a new companion. Keys use the crop namespace and stem, not the essence item ID.

```json
{
  "mod": "kitchen",
  "ore_infusions": {
    "mysticalagriculture:iron": [
      {"base": "minecraft:clay", "cost": 3, "result": "minecraft:iron_ore"},
      {"base": "minecraft:deepslate", "cost": 5, "result": "#c:ores/iron"}
    ]
  }
}
```

This writes `data/mysticalagriculture/mysticalagriculture/ores/iron.json` containing `{"recipes":[...]}`. For `garden:honey` the path is `data/garden/mysticalagriculture/ores/honey.json`. Merge the generated data into a server pack and run `/reload`.

- A file **replaces all bases for that crop**. The example removes the usual stone recipe. Use an empty list to disable all recipes for one crop. Remove the override to restore lower layers or the built-in defaults.
- Each base must be a distinct registered block item. Cost is an integer from 1 to 64. Results are a block item or an item tag. Tags use the [pack output policy](#choose-a-tagged-output). Missing or ambiguous results consume nothing.
- The two input slots accept either order. A malformed replacement disables only its target crop’s ore recipes and logs a warning. Interrupted reads keep the previous revision until retry.

## Farming adapter

Marrow crops already exposing `WorldRead.block_plant_info` use their normal crop metadata. For a plant the host does not recognize, a farming mod can provide `data/orchard/mysticalagriculture/plants/shrub.json` for `orchard:shrub`:

```json
{"seed": "orchard:kernel", "property": "stage", "max_age": 3}
```

Use this for single-block plants with an integer growth property, ripe at `max_age` (1–1000), replanted at `0`. The seed and block must be registered. The Harvester and scythe use host loot and reserve one seed when present. Replanting and fertilizers change only the chosen property, preserving e.g. facing. Watering cans and accelerators request a random tick; your mod still owns what that tick does. Opt in only plants safe to reset this way, not multiblock plants or blocks storing inventories. No callbacks, drops or growth schedule are installed for the provider. Do not give a block both rules; resource crops take precedence.

## Mixed pack setup

The [cabbage example](../examples/farmersdelight.json) adapts an existing Farmer’s Delight plant. Its growth property is `age`, ripe at 7. Without an explicit rule this block can follow the provider’s ordinary bonemeal roll instead of maturing instantly. The rule lets Mystical Fertilizer mature it in one use and the scythe harvest and replant it. Farmer’s Delight still supplies the loot.

For an existing server, generate the data below and copy the resulting `data/` tree into an enabled datapack, then run `/reload`. No new IDs or companion build are needed.

```sh
(cd .packtools && blood run -- --data-only ../examples/farmersdelight.json ../../farm-rules)
```

To reproduce the [six-mod scenario](../tests/addons/kitchen_sink.json), use separate source directories for this mod, [Right Click Harvest](https://github.com/MarrowMC/rightclickharvest), [Farmer’s Delight](https://github.com/MarrowMC/farmersdelight), [Mekanism](https://github.com/MarrowMC/mekanism), [Storage Drawers](https://github.com/MarrowMC/storagedrawers) and [JEI](https://github.com/MarrowMC/jei) under a clean mods directory.

1. Follow Mekanism’s [asset staging instructions](https://github.com/MarrowMC/mekanism#stage-upstream-assets-and-data-before-fusing). Select the matching release tag explicitly if it is a prerelease. Extract both trees without overwriting the port’s files. The source checkout alone lacks required models and the common tin tag.
2. Merge both generated namespaces from `farm-rules/data/` into the test copy of `mysticalagriculture/data/`. The plant rule names Farmer’s Delight cabbage and the pack-wide file selects tin. Fuse the six source directories together. Do not commit provider files or generated output.
3. Run `marrow mc-driver --scenario tests/addons/kitchen_sink.json` with that fusion and the usual driver options. The scenario checks iron-crop replanting without a duplicate seed, cabbage growth and harvest, drawer placement, reload and crafting four Mekanism tin ingots from eight tin essence. JEI is loaded alongside the other mods; this is not a JEI recipe-transfer test.

## Reload and verification

These are **server** resources. `/reload` replaces behavior for existing IDs; it cannot create registry entries. Add or remove actual items and blocks only by rebuilding the pack and restarting. Removing a rule does not delete inventory items. Except for layered [output preferences](#choose-a-tagged-output), higher-priority files replace lower ones; malformed or missing registrations are skipped, not merged. Interrupted reads retry on a later server tick without publishing half a revision. An empty resolved material tag never matches a baked fallback.

Run `blood test` from `.packtools/` for the generator and layout guards. [Native integration tests](../tests/native/integration_tests.blood) exercise registry reloads, a nonstandard plant, large crop catalogs and tag matching. The Garden scenario exercises an actual generated addon; it does not certify unrelated farming mods.
