# Seed progression

The [base profile](../data/mysticalagriculture/mysticalagriculture/base_progression.json) is the standalone game, not a sample pack. It selects 55 of the 142 registered crops, the automatic Infuser, tiered crystals, Insanium and Bloodium. The other 87 crops remain explicit choices. Installing another mod never activates its content.

## From the first seed to the last

**Inferium** is the raw essence. Mine it or obtain it from eligible mob drops. Surround wheat seeds with eight Inferium Essence to start a renewable supply. Every essence upgrade uses four of the previous tier. Crystal durability affects how often you replace a crystal, not the conversion ratio.

| Output | Previous essence | Crystal to use | Inferium per essence | Inferium per normal seed |
|---|---:|---|---:|---:|
| Inferium | Harvest | - | 1 | 4 |
| Prudentium | 4 | Inferium | 4 | 16 |
| Tertium | 4 | Prudentium | 16 | 64 |
| Imperium | 4 | Tertium | 64 | 256 |
| Supremium | 4 | Imperium | 256 | 1,024 |
| Insanium | 4 | Supremium | 1,024 | 4,096 |
| Bloodium | 4 | Bloodium | 4,096 | 16,384 |

The last column counts four tier essences, not the seed base, materials, crux, infrastructure or crystal investment. It does not apply to the starter. **Insanium** is the sixth essence from Agradditions. Awakened Supremium is a separate equipment branch. **Bloodium**, named for the Blood language, is the seventh and last crop tier.

### Crafting stones

Use a crafting table. For the first core, surround a diamond with four Prosperity Shards on the edges to make a Prosperity Gemstone, then combine it with two Inferium Essence. Each crystal takes a core in the middle, four Prosperity Shards on the edges and four matching essences in the corners.

| Crystal | Center core | Corner essence | Uses |
|---|---|---|---:|
| Inferium | Inferium Gemstone | Inferium | 1,024 |
| Prudentium | Inferium Crystal | Prudentium | 512 |
| Tertium | Prudentium Crystal | Tertium | 128 |
| Imperium | Tertium Crystal | Imperium | 32 |
| Supremium | Imperium Crystal | Supremium | 8 |
| Master | Supremium Crystal | Insanium | Unlimited |

Crafting the next crystal consumes the center core. A used crystal can still serve as a core. With the standalone limits and 4:1 upgrades, making a Master entirely from Inferium requires more than one Inferium Crystal.

### Essence and seed recipes

Place the crystal in the center and one matching ingredient above, below, left and right. The crystal is returned unless its last use was spent.

- The **Master** handles all loose and packed upgrades through Insanium. The **Bloodium Crystal** handles every tier. Packed conversions use blocks instead of loose essence, at the same ratio. One block stores nine essence. Uncrafting one upgraded essence returns four of the previous tier.
- The **Infuser** runs the same steps automatically. Select the target on top; supply the correct crystal, fuel or power, and inputs below. Intermediate tiers stay inside. A tiered crystal only processes its own input. The [Ore Infuser](CROP_ADDONS.md#ore-infuser-recipes) is separate.
- The **Infusion Altar** makes resource seeds. Put wheat seeds between four Prosperity Shards to make the base. Add two Soulium Dust to make the soul version for mob crops. Put that base on the altar; use eight pedestals with four materials and four tier essences. Start with a wand or redstone. Optional grid crafting uses the same ingredients, with the materials in the corners. The recipes for the [altar](../data/mysticalagriculture/recipe/infusion_altar.json) and [pedestals](../data/mysticalagriculture/recipe/infusion_pedestal.json) use gold, red wool and stone.

### Bloodium

1. Craft an Awakening Altar by itself to convert it into a **Bloodium Altar**. The reverse recipe returns the Awakening Altar. The two share a layout, but only the Bloodium Altar accepts this ritual. Place the Master on the Bloodium Altar, with one Insanium Essence on each of the four cardinal pedestals. Fill the diagonal vessels with 40 Air, 40 Earth, 40 Water and 40 Fire Essence. Activate the altar. This transforms the Master itself into the reusable Bloodium Crystal. It does not leave a second Master. The full structure costs 18 gold ingots, 20 Soulstone, five orange wool and four clear glass blocks.
2. Place four Insanium Essence around the new crystal for one Bloodium Essence, or select the final Infuser target. Combine Bloodium with Prosperity Ingots or Gemstones for crafting materials. Matching Bloodium farmland grows four Inferium per mature starter harvest.
3. To make Dragon Egg seeds, spend four Bloodium Essence and four Dragon Scales around a Prosperity Seed Base. The first seed costs **20 Insanium** including the awakening, i.e. **20,480 Inferium equivalent** after Master. Subsequent seeds cost 16 Insanium. The crux is extra.

### Boss crops

Put each crux immediately under the farmland. In a crux recipe the four corners are Insanium and the center is a diamond block. Nether Star uses stars above and below, Withering Souls on the sides. Dragon Egg uses four Dragon Scales. Nether Star seeds use four stars and four Insanium. Nine harvested essence make one shard or chunk; three matching pieces make a star or egg.

With mob drops enabled, Withers have a 35% soul chance. The dragon drops eight scales, enough for one seed recipe and one crux. Tier 6 and 7 crops do not drop surplus seed and reject fertilizer by default. Matching-soil restrictions and crux requirements are independent.

## Current tiers

Elemental seeds use Inferium. Short names are the keys for pack selections. The following table describes the shipped profile, not the result of a pack override.

| Tier | Active by default | Requires selection |
|---|---|---|
| E · Elemental | `air`, `earth`, `water`, `fire` | - |
| 1 · Inferium | `inferium`, `stone`, `dirt`, `wood`, `ice`, `deepslate` | - |
| 2 · Prudentium | `nature`, `dye`, `nether`, `coal`, `coral`, `honey`, `amethyst`, `pig`, `chicken`, `cow`, `sheep`, `squid`, `fish`, `slime`, `turtle`, `armadillo` | `rubber`, `silicon`, `sulfur`, `aluminum`, `saltpeter`, `apatite`, `grains_of_infinity`, `mystical_flower`, `marble`, `limestone`, `basalt`, `menril` |
| 3 · Tertium | `iron`, `copper`, `nether_quartz`, `glowstone`, `redstone`, `obsidian`, `prismarine`, `sculk`, `zombie`, `skeleton`, `creeper`, `spider`, `phantom`, `rabbit` | `tin`, `bronze`, `zinc`, `brass`, `silver`, `lead`, `graphite`, `blizz`, `blitz`, `basalz`, `amethyst_bronze`, `slimesteel`, `pig_iron`, `copper_alloy`, `redstone_alloy`, `conductive_alloy`, `manasteel`, `steeleaf`, `ironwood`, `aquamarine`, `sky_stone`, `certus_quartz`, `quartz_enriched_iron` |
| 4 · Imperium | `gold`, `lapis_lazuli`, `end`, `experience`, `breeze`, `blaze`, `ghast`, `enderman`, `soulium` | `steel`, `nickel`, `constantan`, `electrum`, `invar`, `uranium`, `ruby`, `sapphire`, `peridot`, `signalum`, `lumium`, `flux_infused_ingot`, `hop_graphite`, `cobalt`, `rose_gold`, `soularium`, `dark_steel`, `pulsating_alloy`, `energetic_alloy`, `elementium`, `osmium`, `fluorite`, `refined_glowstone`, `refined_obsidian`, `knightmetal`, `fiery_ingot`, `starmetal`, `compressed_iron`, `fluix`, `energized_steel`, `blazing_crystal` |
| 5 · Supremium | `diamond`, `emerald`, `netherite`, `wither_skeleton` | `platinum`, `iridium`, `enderium`, `flux_infused_gem`, `manyullyn`, `queens_slime`, `hepatizon`, `vibrant_alloy`, `end_steel`, `terrasteel`, `rock_crystal`, `draconium`, `yellorium`, `cyanite`, `niotic_crystal`, `spirited_crystal`, `uraninite` |
| 6 · Insanium | `nether_star` | `gaia_spirit`, `awakened_draconium`, `neutronium`, `nitro_crystal` |
| 7 · Bloodium | `dragon_egg` | Pack-defined |

Source: [base crop declarations](../src/catalog/builtin_crops.blood), [Agradditions](../src/catalog/agradditions.blood) and the base profile. Gaia Spirit, Nitro Crystal, Awakened Draconium and Neutronium use [material and crux tags](MATERIALS.md). All four require Agradditions and explicit crop selection.

## Pack selection

No override means the shipped profile. [Export an editable starter](CROP_ADDONS.md#start-from-the-shipped-profile) or copy [base_progression.json](../data/mysticalagriculture/mysticalagriculture/base_progression.json) to `data/mysticalagriculture/mysticalagriculture/integrations.json` in a higher-priority server datapack, then edit it. The highest-priority explicit selection **replaces** the whole base. This keeps existing pack choices intact. An explicit `{}` opts out of all modules and retains the 53 classic crops with four-to-one upgrades. Invalid selections fail closed; they do not fall through to the standalone profile. For a world upgrade, back up first. Matching client/server packs are recommended. Run `/reload` and rejoin for client tooltips.

- `modules`: agradditions, bloodium (requires agradditions), automation and tiered_crystals. Without tiered crystals, the ordinary crystal and its use setting apply. Without the endgame modules the ladder stops at Supremium. Nothing selects another mod automatically.
- `crops` selects additional crops. `tiers` maps short names to 1–7 within the active ladder. It does not select a crop or change its material or crux. Inferium is the fixed starter. Both the altar and optional grid follow tier overrides.
- `crystal_uses` sets the durability of the five crafting crystals (0 = unlimited). An explicit pack that omits the limits uses 256, 512, 1,024, 2,048 and 4,096 respectively. The Master always has unlimited uses.
- `fertilizable_tier_six` and `fertilizable_tier_seven` are independent. `withering_soul_chance_bps` is 0–10,000 and `dragon_scales` is 0–64. Nether and End generation defaults on. Opt out of each ore independently via `ma.generateNetherInferiumOre`, `ma.generateNetherProsperityOre`, `ma.generateEndInferiumOre` and `ma.generateEndProsperityOre`. Change those before generating new chunks.

The [Blood authoring tool](CROP_ADDONS.md#preview-or-script-a-pack) accepts the selection under `integrations`. From `.packtools/`, run `blood run -- --data-only --preview ../examples/bloodium.json` for cumulative Inferium costs. Preview data is not emitted into the server rules.

## Verification

[Base grid](../tests/e2e/06_base_progression.json) checks 4:1 upgrades, uncrafting and the tiered crystal recipe. [Native tests](../tests/native/essence_steps_tests.blood) check every loose and packed upgrade. The [Harvester scenario](../tests/e2e/07_harvester_pause.json) verifies that redstone pauses harvesting and removing power resumes it without rotating the machine.

[Bloodium scenario](../tests/addons/bloodium.json): fuse the [Bloodium example](../examples/bloodium.json) selection with `fertilizable_tier_seven` set to true. The scenario transforms the Master on the Bloodium Altar, converts 16 Insanium to four Bloodium in the Infuser, spends that output on Nether Star seeds and checks growth with and without the crux. [Native tests](../tests/native/bloodium_tests.blood) cover disabled packs, consumption, tier boundaries and reload.

[Endgame scenario](../tests/addons/endgame.json): fuse a test copy containing the selection from the example with `fertilizable_tier_six` set to true. The scenario disables random ticks, infuses and plants Nether Star seeds, checks fertilizer before and after adding a crux, harvests and upgrades four Inferium in the automatic Infuser. [Native progression tests](../tests/native/progression_tests.blood) cover tier changes and resets. [Crystal tests](../tests/native/tiered_crystal_tests.blood) cover both paths and wear.

## Scope

These are native Blood mechanics with stable `mysticalagriculture` IDs, not a loader for Java addons. They do not import old addon saves or config files. Remaining work includes the other six Mystical Automation machines (Crafter, Farmer, Fertilizer, both Altarnators and Enchanternator), molten materials and Tinkers integration, [Mystical Adaptations](https://modrinth.com/mod/mystical-adaptations) equipment and augments, and additional Customization types and mob controls. See [sources and licenses](../THIRD_PARTY_NOTICES.md#native-addon-references).
