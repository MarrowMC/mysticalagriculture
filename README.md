# Mystical Agriculture (Unofficial Marrow Port)

An **unofficial, clean-room Marrow port** of [Mystical Agriculture](https://github.com/BlakeBr0/MysticalAgriculture) (`26.1.2-9.0.12`, MIT, by BlakeBr0 and contributors), written in Blood `0.0.26` for standalone Marrow on unmodified vanilla Minecraft `26.4.1`.

> Not made by, endorsed by, or affiliated with BlakeBr0 or upstream contributors.
>
> **Development:** Minecraft 26.4.1, Marrow `^0.3.26`, Blood 0.0.26. Use matching server and client builds. For Marrow 0.3.25, use [v0.0.3](https://github.com/MarrowMC/mysticalagriculture/releases/tag/v0.0.3), not this branch.

![Mystical Agriculture on standalone Marrow](docs/cover.webp)

## Features

- **210 blocks & 593 items** (`mcnt=809`, `mtag=768` with `349` `c:*` tags via `include_c_tags: true`, `mrcp2=516`, `mmdl=1078`, `mloc2=18410` across 15 locales): all 8 material sets (storage, ingot, gemstone blocks, ingots, nuggets, gemstones), 6 in-world-tinted Infused Farmlands, 6 Growth Accelerators, 5 ores (with Fortune/Silk Touch and XP orbs), Soulstone family (slabs, stairs, walls, and `soul_glass` with adjacent-face culling), explosion-immune Witherproof blocks/bricks/glass, 136 `BLK_CROP` crops (53 core, 24 common with tag-based seed recipes, 59 mod-gated, `rightclickharvest` compatible), 55 two-layer-tinted augments, and 6 tiers of essence tools and 3D-rendered armor.
- **Infusion & Awakening Altars:** Full 8-pedestal Infusion Altar (192 recipes) and 4-pedestal + 4-Essence-Vessel Awakening Altar (19 recipes) with translucent ghost pedestal/vessel placement previews, bobbing/spinning 3D floating items, tinted 3D Essence Vessel fill cuboids, arcing item-stream and enchantment particles, crosshair output preview, Wand or redstone activation, and atomic consumption.
- **8 Native Minecraft GUIs + Config Screen:** Tinkering Table (zero-dupe augment sync, flat 3D tabletop item), Enchanter (43 recipes, 512-cap ingredient slots, live `enchantment_check`, preserves existing enchantments), Furnace (live `match_cooking` + `COOKING_FUEL` with remainders), Seed Reprocessor (136 recipes), Soul Extractor (39 recipes), Harvester (5x3 output grid, harvests MA and vanilla/modded crops via `roll_block_loot` and replants), Soulium Spawner (22 weighted recipes with spinning miniature 3D mob inside the cage), Ore Infuser, and a scrollable 19-option config screen (`/mysticalagriculture config` and Mod Menu `OPEN_CONFIG`).
- **Full Essence Gear & Augments:** Native `26.4.1` `BLOCK_TRANSFORMER` on axes, shovels, and hoes; `BowItem` and `CrossbowItem` subclasses with `1.1x` to `2.1x` draw speed, `+1.0` to `+4.0` bonus arrow damage, and firework support; 6 Essence Spears with exact `26.4.1` kinetic/piercing/range/stab components; `ShearsItem` and `FishingRodItem` subclasses; `DataComponents.UNBREAKABLE` on Supremium and Awakened Supremium tools (and config-gated armor via `unbreakableSupremiumArmor`); all 55 augments including Speed (uses `.InputWrite` for directional movement), Flight, No Fall Damage, AOE tools with `Ctrl+Arrow` offset, all 8 Resistance augments, and automatic augment refund on vanilla durability break.
- **Items & Progression:** Infusion Crystal (1,000 configurable uses, dynamic saturation tint, hidden bar) and Master Infusion Crystal (infinite, self `craft_remainder`), Soul Jar (23 mob soul types, fixed-point milli-souls, dynamic fill and mob tint, plus pre-filled creative-tab variants: 20 vanilla standalone and 3 `thermal`-gated), 4 Soulium Daggers + `Soul Siphoner`, `Mystical Enlightenment` + Wither/Dragon drops, Experience Capsule (1,200 XP, auto-pickup) and Droplet, 7 Watering Cans (fill from water, auto-water toggle with glint, ticks MA and vanilla/modded plants), Fertilized Essence and Mystical Fertilizer (including instant sapling-to-tree growth and dispensers), 26 Sickles and Scythes, and `PortBus` sided item/FE energy + comparator support.
- **Worldgen & Persistence:** Deterministic Overworld Prosperity Ore and Inferium Ore (stone and deepslate) plus Nether Soulstone clusters with embedded Soulium Ore. Versioned, checksummed `MAS1` v2 world storage and `MAPD` v2 pending-drop retry queue (embedding canonical `MCP1` item component patches while still reading v1 saves) with fail-closed decoding and fault-safe item conservation.

## Add resource crops or connect a farming mod

Already have two mods supplying the same ingot? [Choose which one essence produces](docs/CROP_ADDONS.md#choose-a-tagged-output) without changing shared tags or creating duplicate seeds. [Preview a pack or generate data-only rules](docs/CROP_ADDONS.md#preview-or-script-a-pack) for existing plants.

Generate a separate Marrow source mod from [two example crops](examples/garden.json) with Python 3.9+:

```sh
python3 host/crop_addon.py examples/garden.json ../garden
```

Fuse both source mods together. No edits to the built-in catalog are needed. The generator supplies seeds, crop blocks, essence, models, tags, loot and conversion recipes. Existing mods can instead supply [server JSON rules](docs/CROP_ADDONS.md) for their own registered content, including plants with a custom growth property.

## Notes on Optional External Mods & Config

- **External-mod rows (`n/a`):** Patchouli guidebook, CraftTweaker scripts, and Jade/TOP/JEI plugin adapters are excluded (see [`PARITY.md`](PARITY.md)). `EssenceStaffItem` is marked `Not Yet Implemented` upstream.
- **Automation:** Use Marrow’s deferred `synthetic_player_act_later` and `synthetic_player_act_take` for watering cans. The server enforces `fakePlayerWatering` and a ten-tick cooldown.
- **Vessel colors:** Override `data/mysticalagriculture/mysticalagriculture/essence_vessel_colors.json` in a server datapack and use `/reload`. Supply an object mapping elemental essence IDs to RGB strings, e.g. `{"mysticalagriculture:air_essence":"#123456"}`. Omitted elements in a replacement file render white.
- **World generation:** Reopen the world after changing generation toggles. Minecraft applies the biome modifiers to new terrain; existing chunks are not repopulated.
- **`unbreakableSupremiumArmor`:** Toggling this option at runtime updates the default component map for newly created or reloaded `ItemStack`s; already-held in-memory stacks keep their prior prototype until reloaded (`MarrowMC/marrow#886`).

## Working on the mod

Start with [the module map](ARCHITECTURE.md). Gameplay lives under `src/`, native tests under `tests/native/`, and the offline generator under `host/`. The Blood files share one namespace. Keep registered callback names, saved bytes and packet layouts stable when moving logic.

## Build, Test & Verify

Run `python3 -B -m unittest discover -s host` for the addon generator and source boundary tests. The [architecture guide](ARCHITECTURE.md#ownership-and-dependencies) explains what the source checks cover.

```powershell
marrow check . --strict-wiring
marrow test . --sdk <marrow-sdk-dir> --db <private-temp-db>
marrow fuse --compile . -o mysticalagriculture.clot --mc 26.4.1 --sdk <marrow-sdk-dir> --db <private-fuse-db> --release
marrow fuzz --clot mysticalagriculture.clot --dll <marrow.dll> --seed 0x6D6172726F77 --runs 200 --steps 100 --fault-rate 0.05 --timeout-sec 300 --out-dir <fuzz-dir> --json
```

**[26.1 standalone gameplay parity](PARITY.md#261-standalone-gameplay-parity) accepted** for the tested scope. With Marrow `v0.3.26` built from its tag on Linux ARM64: 250 native tests, 103,000 fuzz steps and 1,690 standalone live checks across five scenarios. Separate pack tests exercised two competing tin providers, provider removal and two clients on a dedicated server. See [the verification notes](PARITY.md#verification-and-open-comparisons) for fixture and version details.

## License & Credits

MIT License. See [`LICENSE`](LICENSE), [`LICENSE-UPSTREAM`](LICENSE-UPSTREAM), and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). All credit for the original mod design and assets goes to **BlakeBr0**, **Mark719**, **xun468**, **Cavemanrockx**, and upstream contributors.
