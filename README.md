# Mystical Agriculture (Unofficial Marrow Port)

An **unofficial, clean-room Marrow port** of [Mystical Agriculture](https://github.com/BlakeBr0/MysticalAgriculture) (`26.1.2-9.0.12`, MIT, by BlakeBr0 and contributors), written in Blood `0.0.22` for standalone Marrow on unmodified vanilla Minecraft `26.4.1`.

> Not made by, endorsed by, or affiliated with BlakeBr0 or upstream contributors.
>
> **Status:** `BLOCKED_ON_CORE` (untagged working slice on `main`). No `v0.0.1` release is tagged yet while the remaining additive Marrow core primitives listed in `PARITY.md` are pending.

![Mystical Agriculture on standalone Marrow](docs/cover.webp)

## What Works Live on Minecraft 26.4.1

- **210 blocks & 593 items** (`mcnt=809`, `mtag=725`, `mrcp2=515`, `mmdl=1078`, `mloc2=17090` across 15 locales): all 8 material sets (storage, ingot, gemstone blocks, ingots, nuggets, gemstones), 6 Infused Farmlands, 6 Growth Accelerators, 5 ores (with Fortune/Silk Touch and XP orbs), Soulstone family (slabs, stairs, walls, glass), Witherproof blocks/bricks/glass, 136 crops (53 core vanilla/MA active, 83 tag/mod-gated), 55 two-layer-tinted augments, and 6 tiers of essence tools and 3D-rendered armor.
- **Infusion & Awakening Altars:** Full 8-pedestal Infusion Altar (192 recipes) and 4-pedestal + 4-Essence-Vessel Awakening Altar (19 recipes) with bobbing/spinning 3D floating items, tinted 3D Essence Vessel fill cuboids, arcing item-stream and enchantment particles, crosshair output preview, Wand or redstone activation, and atomic consumption.
- **8 Native Minecraft GUIs + Config Screen:** Tinkering Table (with zero-dupe augment sync and flat 3D tabletop item), Enchanter (43 recipes, 512-cap ingredient slots), Furnace, Seed Reprocessor (136 recipes), Soul Extractor (39 recipes), Harvester (5x3 output grid), Soulium Spawner (22 weighted recipes), Ore Infuser, and a scrollable 19-option config screen (`/mysticalagriculture config` and Mod Menu `OPEN_CONFIG`).
- **Items & Progression:** Infusion Crystal (1,000 configurable uses, dynamic saturation tint, hidden bar) and Master Infusion Crystal (infinite), Soul Jar (23 mob soul types, fixed-point milli-souls, dynamic fill and mob tint), 4 Soulium Daggers + `Soul Siphoner`, `Mystical Enlightenment` + Wither/Dragon drops, Experience Capsule (1,200 XP, auto-pickup) and Droplet, 7 Watering Cans (fill from water, auto-water toggle with glint), Fertilized Essence and Mystical Fertilizer (including dispensers), 26 Sickles and Scythes, and `PortBus` sided item/FE energy + comparator support.
- **Worldgen:** Deterministic Overworld Prosperity Ore and Inferium Ore (stone and deepslate) plus Nether Soulstone clusters with embedded Soulium Ore.

## Remaining Core Gaps (Before `v0.0.1`)

See [`PARITY.md`](PARITY.md) for the full row-by-row audit (54 `done`, 17 `blocked`, 3 `n/a`). Key pending Marrow core additions (0 new primary `HOOK_*` bits):

- `BowItem`, `CrossbowItem`, `FishingRodItem`, `ShearsItem` item bases and `26.4.1` `DataComponents.BLOCK_TRANSFORMER` (`GAP-MA-01`, `GAP-SW-02`)
- Static `BlockColors.register` tint for in-world Infused Farmland (`GAP-MA-02`) and glass `skipRendering` (`GAP-RFTB-02`)
- `WorldWrite.random_tick_block` and forced/sapling bonemeal (`GAP-MA-03`)
- `WorldRead.item_fuel_info` (`COOKING_FUEL`), `WorldRead.enchantment_check` (`GAP-MA-04`), and `WorldRead.match_cooking` (`GAP-ART-06`)
- `EV_FLAG_ITEM_BROKEN` for vanilla-break augment refunds (`GAP-MA-05`)
- `Gpu.world_entity_draw` for the spinning miniature mob in `Soulium Spawner` (`GAP-MA-06`)
- `MBLX_CROP` (`rightclickharvest` interop), `MAX_CUSTOM_RECIPE_HASHES`, and delayed self `craft_remainder` (`GAP-MA-07`)
- Shared in-flight gaps: `GAP-ART-03` (spear components & `UNBREAKABLE`), `GAP-ART-04` (vanilla effect removal for 8 resistance augments), `GAP-BG2-03` (ghost pedestal/vessel preview), `GAP-BG2-04` (`roll_block_loot` for Harvester on vanilla/modded crops), and `GAP-IJ-01` (23 filled Soul Jars in the creative tab)

## Build & Test

```powershell
marrow check . --strict-wiring
marrow test . --sdk <marrow-sdk-dir> --db <private-temp-db>
marrow fuse . -o mysticalagriculture.clot --sdk <marrow-sdk-dir> --db <private-fuse-db> --compile --release --include-c-tags
```

## License & Credits

MIT License. See [`LICENSE`](LICENSE), [`LICENSE-UPSTREAM`](LICENSE-UPSTREAM), and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). All credit for the original mod design and assets goes to **BlakeBr0**, **Mark719**, **xun468**, **Cavemanrockx**, and upstream contributors.