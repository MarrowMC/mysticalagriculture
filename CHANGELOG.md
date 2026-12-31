# Changelog

## 2026-12-31 v0.0.4 (prerelease)

### Highlights

- Added Bloodium progression and pack-selected material and mob crops. ([#21](https://github.com/MarrowMC/mysticalagriculture/pull/21))
- Added resource crop addon support and pack-selected essence outputs without requiring new registrations. ([#17](https://github.com/MarrowMC/mysticalagriculture/pull/17), [#18](https://github.com/MarrowMC/mysticalagriculture/pull/18))
- Streamlined asset loading, moved pack tooling to Blood, and fixed mod packaging. ([#19](https://github.com/MarrowMC/mysticalagriculture/pull/19), [#20](https://github.com/MarrowMC/mysticalagriculture/pull/20))

**Full Changelog**: https://github.com/MarrowMC/mysticalagriculture/compare/v0.0.3...v0.0.4

## 2026-12-29 v0.0.3 (prerelease)

### Highlights

- Improved 26.1 gameplay parity for crop growth, altar crafting, XP capsules and spawner placement. [#15](https://github.com/MarrowMC/mysticalagriculture/pull/15)
- Reduced repeated farm and machine lookups. Server-owned menus reject stale clicks and refund cursor items on disconnect.
- Layered item-tag replacements now affect recipe matching. Essence Vessel colors update for connected clients on server datapack reload.
- Use matching client and server builds. Tested on Minecraft 26.4.1, Marrow 0.3.25 and Blood 0.0.26. The manifest requires Marrow `^0.3.22`.

**Changes since the last published prerelease:** https://github.com/MarrowMC/mysticalagriculture/compare/v0.0.1...v0.0.3

## 2026-12-27 v0.0.2

### Highlights

- Enchanted, damaged and named items in machines, altars and pedestals are still the same items after you leave and rejoin a world. ([#5](https://github.com/MarrowMC/mysticalagriculture/pull/5))
- The Essence Vessel shows its real fill texture. ([#3](https://github.com/MarrowMC/mysticalagriculture/pull/3))
- Requires Marrow `v0.3.10`, which the mod already needed. The manifest said `v0.3.9` before.

**Full Changelog**: https://github.com/MarrowMC/mysticalagriculture/compare/v0.0.1...v0.0.2

## 2026-12-26 v0.0.1

### Highlights

- **Full Standalone Mystical Agriculture Port**: Grow resources with 136 essence crops, 6 tinted Infused Farmlands, 6 Growth Accelerators, Infusion and Awakening Altars, 8 native machine and table GUIs, 55 augments, and 6 tiers of essence gear on unmodified Minecraft `26.4.1` (unofficial clean-room port of `BlakeBr0/MysticalAgriculture` `26.1.2-9.0.12`, MIT). ([`faf1d56`](https://github.com/MarrowMC/mysticalagriculture/commit/faf1d56d2bdf700acddb9f7846e47f87b1d71882))
- **Live 3D World Visuals and Creative Tab Variants**: See exact tier-tinted Infused Farmlands, seamless adjacent-face-culled `soul_glass` and `witherproof_glass`, translucent ghost pedestal and vessel previews around bare altars, a spinning miniature 3D mob inside `soulium_spawner`, and 20 pre-filled vanilla `soul_jar` variants in the Creative tab (plus 3 `thermal`-gated).
- **Native 26.4.1 Tools, Weapons, and Augments**: Use essence bows and crossbows with `1.1x` to `2.1x` draw speed and `+1.0` to `+4.0` bonus damage, kinetic/piercing essence spears, working shears and fishing rods, `BLOCK_TRANSFORMER` axes/shovels/hoes, `UNBREAKABLE` Supremium+ tools (and config-gated armor), all 8 resistance augments, and automatic augment refunds when a tool breaks.
- **Cross-Mod Machines, Crops, and Safe Storage**: Smelt any live `RecipeType.SMELTING` recipe and burn any `COOKING_FUEL` item with remainders, harvest and replant vanilla or modded crops in the Harvester, grow saplings into trees with Mystical Fertilizer, co-load with `rightclickharvest` via `BLK_CROP`, and rely on fault-safe item conservation verified across `103,000` `marrow fuzz` steps.

### Blocks, Crops & Worldgen

#### Improvements

- Registered all 210 blocks (74 with block items and 136 `*_crop` blocks), 210 `26.4.1` loot tables, 170 tags (plus `320` `c:*` tags automatically via `include_c_tags: true`), and deterministic Overworld/Nether ore and Soulstone generation.
- Added static `BLOCK_TINT_CONSTANT` tinting (`tintindex: 0`) for all 6 Infused Farmlands using exact upstream tier colors.
- Enabled `MBLX_SKIP_SAME_NEIGHBOR` and `MBLX_FULL_SHADE_BRIGHTNESS` on `soul_glass` and `witherproof_glass`, and `BLK_EXPLOSION_IMMUNE` on all 3 Witherproof blocks.
- Added `BLK_CROP` to all 136 crops for `WorldRead.block_plant_info` and `rightclickharvest` interop.
- Wired `WorldWrite.random_tick_block` for Growth Accelerators, Watering Cans, and the Awakened Supremium 11x11 set bonus, and `WorldWrite.apply_bonemeal_ex` (including instant sapling-to-tree growth) for Fertilized Essence and Mystical Fertilizer.

### Machines, Altars & Rendering

#### Improvements

- Added Infusion Altar (192 recipes) and Awakening Altar (19 recipes) with 3D floating items, tinted Essence Vessel fill cuboids, particle streams, crosshair output preview, and translucent ghost pedestal/vessel previews via `Gpu.world_block_draw`.
- Added spinning miniature 3D mob previews inside `soulium_spawner` cages via `Gpu.world_entity_draw` with 2-second cycling for multi-entity recipes.
- Switched Furnace smelting to `WorldRead.match_cooking` and all 6 powered machines to `WorldRead.item_fuel_info`, preserving output and fuel-remainder component metadata.
- Extended Harvester to harvest and replant mature vanilla and other-mod `PLANT_CROP` blocks into its 15 output slots using `WorldWrite.roll_block_loot`.
- Added all 8 native `kit_vanilla` container screens, `PortBus` sided item/FE I/O, comparator signals, 15 localized languages (`17,090` entries), and the 19-option `/mysticalagriculture config` screen.

#### Bug fixes

- Switched Enchanter compatibility checks to live `WorldRead.enchantment_check` (fixing upstream's inverted `areCompatible` check) and preserved existing enchantments on already-enchanted items via `Data.registry_ids("minecraft:enchantment")`.
- Prevented item loss and duplication under failed slot writes, component interning, or drops by rolling back failed clicks, cancelling non-committed breaks on failed drops, and persisting a checksummed `MAPD` v1 retry queue.

### Items, Gear & Augments

#### Improvements

- Registered all 593 items and 2 enchantments (`mystical_enlightenment`, `soul_siphoner`), with `sdk: "^0.3.9"` and `deps: []`.
- Wired `MIT2` v2 bases and scaling for all 6 tiers of bows, crossbows (with fireworks), shears, and fishing rods, plus explicit `minecraft:axe`, `minecraft:shovel`, and `minecraft:hoe` `BLOCK_TRANSFORMER` IDs.
- Attached exact `26.4.1` `Item.Properties.spear` components to all 6 Essence Spears and `minecraft:unbreakable` to all 24 Supremium/Awakened Supremium tools (plus config-gated `unbreakableSupremiumArmor` on the 8 armor pieces).
- Added self `craft_remainder` on `master_infusion_crystal`, 20 pre-filled vanilla `soul_jar` stacks in `mysticalagriculture:creative_tab` (plus 3 `thermal`-gated), live removal for all 8 resistance augments, and `EV_FLAG_ITEM_BROKEN` augment refunds on vanilla durability breaks.

### Credits

- Unofficial Marrow port of [`BlakeBr0/MysticalAgriculture`](https://github.com/BlakeBr0/MysticalAgriculture) (`26.1.2-9.0.12`, commit `c1597f2b`, MIT). Original mod design and assets by BlakeBr0, Mark719, xun468, Cavemanrockx, and upstream contributors.

**Full Changelog**: https://github.com/MarrowMC/mysticalagriculture/commits/v0.0.1
