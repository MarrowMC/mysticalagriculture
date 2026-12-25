# Mystical Agriculture Parity Manifest

- **Upstream:** `BlakeBr0/MysticalAgriculture` (branch `26.1`, version `26.1.2-9.0.12`, commit `c1597f2b879291f5e69b5096c972061476af95ff`, MIT)
- **Port:** `MarrowMC/mysticalagriculture` (unofficial standalone Marrow port, Blood `0.0.22`, Minecraft `26.4.1`)
- **Snapshot audited:** `snap-4cc6ac48` (`marrow 0.3.8`, `SDK_SCHEMA_HASH = 0x6F7FB62602418EE1`; also checked `snap-a9c13590` git log, no changes to these gaps)
- **Status:** `BLOCKED_ON_CORE` (untagged working slice on `main`; not released as `v0.0.1` until all `blocked` rows resolve)
- **Verification:** `marrow check . --strict-wiring` (0 violations, 0 warnings), `marrow test .` (`19/19`), `marrow fuse --compile --release --include-c-tags` (`6,628,096 B`, `mcnt=809`, `mtag=725`, `mrcp2=515`, `mmdl=1078`, `mloc2=17090`), live headless MC `26.4.1` E2E `585/585` (`498/498` at `1280x720` `guiScale: 2` with `relaunch=true`, `87/87` at `3440x1440` `guiScale: 3`, `--strict-input --strict-logs`, `max_unloaded_server_data: 0`, `0` traps, `0` quarantined).

## Summary Counts

| Status | Rows | Notes |
| --- | --- | --- |
| `done` | 54 | Complete and verified in `marrow test` and/or live MC `26.4.1` E2E |
| `blocked` | 17 | Waiting on additive Marrow core primitives (`0` new primary `HOOK_*` bits) |
| `n/a` | 3 | Optional external mods not on standalone Marrow (Patchouli, CraftTweaker, Jade/TOP) |
| `todo` | 0 | Zero unimplemented stubs in the working slice |

## 1. Blocks (210 total: 74 with block items + 136 crops)

| ID | Surface | Count | Status | Notes |
| --- | --- | --- | --- | --- |
| `BLK-01` | Essence/shard/soulium storage blocks (`*_block`) | 8 | `done` | Exact hardness `4.0`, blast `6.0` (`imperium` `5.0`), pickaxe required, `26.4.1` loot tables |
| `BLK-02` | Ingot storage blocks (`*_ingot_block`) | 8 | `done` | Hardness `5.0`, blast `6.0`, metal sound, pickaxe required |
| `BLK-03` | Gemstone storage blocks (`*_gemstone_block`) | 8 | `done` | Hardness `5.0`, blast `6.0`, metal sound, pickaxe required |
| `BLK-04` | Infused Farmland (`inferium`..`awakened_supremium`) mechanics & item tint | 6 | `done` | `moisture=0..7`, `15/16` shape, hydration (`4` horiz / `0..1` up / rain), no trample, never reverts to dirt, essence RMB convert/swap, `#minecraft:supports_crops` / `grows_crops`, item-form `minecraft:constant` tint |
| `BLK-05` | Infused Farmland in-world `BlockColors` tint (`tintindex: 0`) | 6 | `blocked:GAP-MA-02` | Model tints vanilla `dirt`/`farmland` (not copied for license compliance); needs `BlockColors.register` (pairs with `GAP-RFTB-02`) |
| `BLK-06` | Growth Accelerators (`inferium`..`awakened_supremium`, range `9..54`) on MA crops | 6 | `done` | Configurable `growthAcceleratorCooldown`, scans `y+2..y+range+2`, ticks first MA crop |
| `BLK-07` | Growth Accelerators ticking vanilla / other-mod `BonemealableBlock`s | 6 | `blocked:GAP-MA-03` | Needs `WorldWrite.random_tick_block` |
| `BLK-08` | Ores (`prosperity`, `deepslate_prosperity`, `inferium`, `deepslate_inferium`, `soulium`) | 5 | `done` | Fortune/Silk Touch `26.4.1` loot tables + XP orb drops (`2..5`, `3..7` soulium) on non-silk break |
| `BLK-09` | Soulstone family (6 full + 4 slabs + 3 stairs + 2 walls) | 15 | `done` | `BLOCK_BASE_SLAB` (double-slab drops 2), `BLOCK_BASE_STAIRS`, `BLOCK_BASE_WALL` |
| `BLK-10` | `soul_glass` & `witherproof_glass` base + skylight + translucent | 2 | `done` | `RENDER_TRANSLUCENT`, `MBLX_PROPAGATES_SKYLIGHT`, silk-touch loot for `soul_glass` |
| `BLK-11` | `soul_glass` & `witherproof_glass` adjacent-face culling (`skipRendering`) | 2 | `blocked:GAP-RFTB-02` | Cross-referenced to `rftoolsbuilder.md` (`MBLX_SKIP_SAME_FACE` / `HalfTransparentBlock`) |
| `BLK-12` | `witherproof_block`, `witherproof_bricks`, `witherproof_glass` | 3 | `done` | Hardness `20/20/18`, blast `2000`, `#minecraft:wither_immune`, `#minecraft:dragon_immune` (optional `MBLX_EXPLOSION_IMMUNE` noted in `GAP-MA-07` for extreme modded blasts) |
| `BLK-13` | `machine_frame` | 1 | `done` | Hardness `1.5`, blast `6.0`, pickaxe required |
| `BLK-14` | `infusion_altar` + `infusion_pedestal` (multiblock, 100t, redstone/Wand, particles) | 2 | `done` | Exact 8 offsets, atomic consume, `transfer_components`, arcing `ItemParticleOption` + `enchant` + `smoke` + `happy_villager`, 3D floating items, crosshair HUD preview, `PortBus`, comparator |
| `BLK-15` | `awakening_altar` + `awakening_pedestal` + `essence_vessel` (cap 40) | 3 | `done` | 4 cardinal pedestals + 4 diagonal vessels, exact essence deduction, 3D tinted fill cuboid, 3D floating items, particles, `PortBus`, comparator |
| `BLK-16` | Altar ghost pedestal/vessel translucent `BlockState` preview | 2 | `blocked:GAP-BG2-03` | Cross-referenced to `buildinggadgets2.md` in-world translucent `BlockState` rendering |
| `BLK-17` | `tinkering_table` (`facing`, GUI, 1-2 augment + 4 element slots, 3D flat item) | 1 | `done` | Zero-dupe mirror slots (break drops slot 0 with `MCP1` augments, never slots 1/2) |
| `BLK-18` | `enchanter` (`facing`, GUI, 512-cap slots 0..1, 3D flat item, 43 recipes) | 1 | `done` | Atomic output take; produces real `minecraft:enchantments` / `stored_enchantments` (fixes upstream missing `!` in `areCompatible` check); third-party enchantment compat tracked in `GAP-MA-04` |
| `BLK-19` | `furnace`, `seed_reprocessor`, `soul_extractor`, `harvester`, `soulium_spawner`, `ore_infuser` | 6 | `done` | `facing` + `running`, `80,000` FE base, 6 upgrade tiers, solid fuel + `PortBus` FE/items, comparator, redstone disable on Harvester/Spawner; specific cross-mod gaps in `BLK-20..22` |
| `BLK-20` | `furnace` arbitrary modded/datapack smelting + all 6 machines modded `COOKING_FUEL` | 6 | `blocked:GAP-ART-06,GAP-MA-04` | Working slice includes all 73 vanilla `26.4.1` + 7 MA smelting recipes and 63 vanilla fuels (incl. `lava_bucket` -> `bucket`); needs `match_cooking` + `item_fuel_info` |
| `BLK-21` | `harvester` harvesting arbitrary vanilla/other-mod crops into internal slots | 1 | `blocked:GAP-BG2-04` | Harvests and replants all 136 MA crops into its 15 output slots; vanilla/other-mod crops need `WorldWrite.roll_block_loot` |
| `BLK-22` | `soulium_spawner` spinning miniature 3D mob inside cage | 1 | `blocked:GAP-MA-06` | Weighted spawning via `spawn_entity_nbt` works; cage entity preview needs `Gpu.world_entity_draw` |
| `BLK-23` | Resource & mob crops (`inferium_crop` + 135 `*_crop`, `age=0..7`) | 136 | `done` | 53 core vanilla/MA enabled, 24 `c:`-tag and 59 mod-gated (runtime-toggled via `ITEM_RT_ENABLED`), `0..4/16` shape, `MBLX_RANDOM_TICKS`, vanilla bonemeal vetoed, exact `InferiumCropBlock` & `MysticalCropBlock` drops |
| `BLK-24` | `rightclickharvest` / `WorldRead.block_plant_info` `PLANT_CROP` interop | 136 | `blocked:GAP-MA-07` | `Mc264BlockOps.classifyPlantKind` only checks `instanceof CropBlock`; needs `MBLX_CROP` (or `#minecraft:crops` + `age` prop) |

## 2. Items (593 total: 74 block items + 85 base + 108 gear + 135 essences + 136 seeds + 55 augments)

| ID | Surface | Count | Status | Notes |
| --- | --- | --- | --- | --- |
| `ITM-01` | Block items | 74 | `done` | All 74 paired; 6 farmlands tinted with `minecraft:constant` |
| `ITM-02` | Essences, prosperity shard, ingots, nuggets, gemstones | 31 | `done` | Tiers 1..5 essences convert/swap farmland on RMB (25% old essence refund on swap) |
| `ITM-03` | Seed bases (2), dusts (3), agglomeratios (12), blanks (3), `upgrade_base` (1) | 21 | `done` | Includes `cognizant_dust`, `soul_dust`, `soulium_dust` |
| `ITM-04` | Soulium Daggers (`basic`, `passive`, `hostile`, `creative`) | 4 | `done` | `1.0` / `1.5` / `1.5` / infinite souls, `soul_siphoner` `+10%/lvl`, partial-jar-first siphoning |
| `ITM-05` | `infusion_crystal` (1000 uses, configurable) & `master_infusion_crystal` (infinite) | 2 | `done` | Hidden bar, `MCP1` uses + desaturated `custom_model_data` tint, breaks on final use, `ITEM_GLINT` on master (third-party recipe self-`craft_remainder` noted in `GAP-MA-07`) |
| `ITM-06` | `fertilized_essence` & `mystical_fertilizer` (+ `.Dispense`) | 2 | `done` | MA crops (`+2..5` / instant `7`) and vanilla `apply_bonemeal`; instant `SaplingBlock.treeGrower` & cross-mod `MarrowBlock` tracked in `GAP-MA-03` |
| `ITM-07` | `experience_droplet` & `experience_capsule` (max 1200 XP) | 2 | `done` | Exact integer XP math, RMB deposit / sneak-RMB withdraw, `HOOK_XP_ORB` auto-absorb, `custom_model_data` `0..10` fill stage |
| `ITM-08` | `soul_jar` (23 `MobSoulType`s, fixed-point milli-souls) | 1 | `done` | `custom_model_data` `0..9` fill + mob RGB tint (live-verified `Armadillo (4/6)`), `soul_jar_empty` recipe |
| `ITM-09` | `wand` | 1 | `done` | Activates Infusion and Awakening Altars on RMB |
| `ITM-10` | `watering_can` + 6 essence watering cans (`3x3`..`13x13`, `25%`..`50%`) | 7 | `done` | Fill from water source (`RAYCAST_FLUID_SOURCE_ONLY`), sneak-RMB auto-water + `MITD` dynamic foil, hydrates farmland, splash particles, grows MA crops (vanilla `randomTick` tracked in `GAP-MA-03`) |
| `ITM-11` | Machine upgrades (`inferium`..`awakened_supremium`) | 6 | `done` | Exact `MachineUpgradeTier` speed/fuel/capacity/range multipliers; GUI slot + sneak-RMB install |
| `ITM-12` | Vanilla-material & essence sickles and scythes | 26 | `done` | 14 vanilla (wood..netherite, incl. copper) + 12 essence; sickle AOE leaves/flowers, scythe AOE crop harvest & replant |
| `ITM-13` | Essence swords, pickaxes, staffs | 18 | `done` | Exact `MysticalAgricultureToolMaterials` stats, harvest tier 4, repair tags (`staff` is `Not Yet Implemented` upstream) |
| `ITM-14` | Essence axes, shovels, hoes `DataComponents.BLOCK_TRANSFORMER` | 18 | `blocked:GAP-MA-01` | Mining stats + hoe tilling / shovel pathing (+ AOE) work; native `26.4.1` `BlockTransformers.AXE` (log strip, copper scrape/wax-off) / `SHOVEL` (campfire douse) / `HOE` (rooted/coarse dirt) need `BLOCK_TRANSFORMER` |
| `ITM-15` | Essence bows (6) & crossbows (6) | 12 | `blocked:GAP-SW-02,GAP-MA-01` | Registered with valid `26.4.1` `items/*.json` (`use_duration` scaled by `drawSpeedMulti`, `crossbow/pull`); need `BowItem`/`CrossbowItem` subclass + `draw_speed_mult`/`bonus_damage` |
| `ITM-16` | Essence spears (6) | 6 | `blocked:GAP-ART-03` | Registered with 2D/in-hand `items/*.json`; need `KINETIC_WEAPON`, `PIERCING_WEAPON`, `ATTACK_RANGE`, `MINIMUM_ATTACK_CHARGE`, `ATTACK_ANIMATION`, `DAMAGE_TYPE` via `item_set_default_components_snbt` |
| `ITM-17` | Essence shears (6) & fishing rods (6) | 12 | `blocked:GAP-MA-01` | Need `ShearsItem` + `Items.SHEARS` / `minecraft:tool/can_shear` redirects and `FishingRodItem` + `FishingHook.shouldStopFishing` redirect |
| `ITM-18` | Essence armor (6 tiers x 4 pieces) + Awakened Supremium set bonus | 24 | `done` | Exact defense/toughness/durability/enchantability, 3D `equipment/*.json` humanoid + leggings textures, 11x11 plant growth AOE every 20t |
| `ITM-19` | `DataComponents.UNBREAKABLE` (Supremium+ tools tooltip & `unbreakableSupremiumArmor` config) | 1 | `blocked:GAP-ART-03` | Supremium+ tools already omit `MAX_DAMAGE` (`durability=0`); attaching `UNBREAKABLE` component to tools and config-gated armor needs `item_set_default_components_snbt` |
| `ITM-20` | Crop essences (135) & seeds (136) | 271 | `done` | Seeds paired with `*_crop` via `MITX.block_id`, `USE_ITEM_DESC_PREFIX`, compostable `30%` |
| `ITM-21` | Augment items (all 55, 26 classes) + 2-layer tints | 55 | `done` | Exact HSB-saturated `minecraft:constant` tints in `items/*_augment.json` |
| `ITM-22` | Creative tab (`mysticalagriculture:creative_tab`) base items | 1 | `done` | Linked by `id_hash` to `inferium_essence`, title `itemGroup.mysticalagriculture` |
| `ITM-23` | Creative tab 23 pre-filled `soul_jar` variant stacks | 23 | `blocked:GAP-IJ-01` | Cross-referenced to `ironjetpacks.md` (component-bearing `ItemStack`s in `CreativeModeTab`) |

## 3. Augments (55 items across 26 classes) & Handlers

| ID | Surface | Status | Notes |
| --- | --- | --- | --- |
| `AUG-01` | `Flight` (chestplate, tier 5) | `done` | `WorldWrite.player_set_move` `MOVE_ALLOW_FLIGHT` / `MOVE_UPDATE_FLIGHT`; preserves Creative/Spectator |
| `AUG-02` | `No Fall Damage` (boots, tier 3) | `done` | `MOVE_NO_FALL_DAMAGE` + `HOOK_COMBAT_DAMAGE` `COMBAT_FLAG_IS_FALL` cancel |
| `AUG-03` | `Step Assist`, `Health Boost I-V`, `Strength I-III`, `Speed I-III` | `done` | Live `entity_attr_modifier_set` / `remove` (`step_height` pauses while sneaking; `max_health` clamps HP on removal) |
| `AUG-04` | `Absorption I-V`, `Luck I-III`, `Night Vision`, `Water Breathing`, `Jump Boost I-III`, `Fire Resistance`, `Haste I-III`, `Slow Falling` | `done` | `WorldWrite.player_effect` (Absorption uses 9600t cooldown) |
| `AUG-05` | 8 Resistance augments (`Nausea`, `Blindness`, `Weakness`, `Slowness`, `Poison`, `Mining Fatigue`, `Hunger`, `Wither`) | `blocked:GAP-ART-04` | Wired to `player_effect(..., 0, ...)`; live removal of vanilla-applied effects blocked by `rtw_player_effect` zero-ABI bug |
| `AUG-06` | `Mining AOE I-IV`, `Attack AOE I-III`, `Tilling AOE I-IV`, `Pathing AOE I-IV` + `Ctrl+Arrow` offset | `done` | Validated `C2S_AOE_OFFSET`, cooldown-gated `AttackAOE`, tool/hardness checks on `MiningAOE` |
| `AUG-07` | `TinkerableHandler.onItemBreak` augment refund on vanilla durability break | `blocked:GAP-MA-05` | Mod-initiated `damage_player_item` breaks already refund augments; vanilla mining/combat/armor breaks need `EV_FLAG_ITEM_BROKEN` |
| `HND-01` | `MobDropHandler` (inferium 20%, Wither/Dragon essence + `Mystical Enlightenment` Cognizant Dust) | `done` | Respects `mob_drops` game rule and all 5 config toggles |
| `HND-02` | `MobSoulHandler` (23 soul types, 30 entity mappings, `Soul Siphoner`) | `done` | Exact fixed-point milli-souls, partial jars filled first |
| `HND-03` | `ExperienceCapsuleHandler` (`HOOK_XP_ORB`) | `done` | Offhand first, then slots `0..35`, partial orb update or despawn + pickup sound |

## 4. Recipes, Data, Worldgen, GUIs, Config, & Locales

| ID | Surface | Count | Status | Notes |
| --- | --- | --- | --- | --- |
| `RCP-01` | Vanilla crafting/smelting/stonecutting/smithing recipes | 412 | `done` | Normalized to `26.4.1`; 0 unknown item refs, 0 parse errors |
| `RCP-02` | `marrow:custom_crafting` (8 crystal + 86 transfer + 7 `farmland_till` + `soul_jar_empty` + `seed_crafting`) | 103 | `done` | 94 carry shaped recipe-book display; note `WorldRead.match_crafting` `MAX_CUSTOM_RECIPE_HASHES = 32` cap in `GAP-MA-07` |
| `RCP-03` | Infusion (57 static + 135 dynamic seed) & Awakening (19) | 211 | `done` | Includes `passive`/`hostile_soulium_dagger` filled soul jar ingredients & `experience` full capsule |
| `RCP-04` | Enchanter (43), Reprocessor (136), Soul Extraction (39), Soulium Spawner (22), Ore Infusion (26) | 266 | `done` | 18 vanilla + 8 fixed/Mekanism ore infusion; 13 remaining tag-only modded ore infusion + 86 external-mod essence + 28 `cucumber:shaped_tag` recipes are external-mod-gated (excluded from standalone `data/` to keep `0` warnings and `0` loader conditions) |
| `RCP-05` | `Enchanter` arbitrary third-party enchantment/item compatibility check | 43 | `blocked:GAP-MA-04` | All 43 vanilla+MA enchantments checked via exact `26.4.1` `supported_items` tags and `exclusive_set` masks; arbitrary modded items/datapacks need `WorldRead.enchantment_check` |
| `DAT-01` | Enchantments (`mystical_enlightenment`, `soul_siphoner`) | 2 | `done` | `MCNT` + `data/mysticalagriculture/enchantment/*.json` + tags |
| `DAT-02` | Loot tables (`26.4.1` schema) | 210 | `done` | 73 migrated + `soul_glass` silk-touch + 4 double-slab `count: 2` + 136 crop base tables + `HOOK_LOOT_MODIFY` bonus |
| `DAT-03` | Tags (`minecraft`, `c`, `mysticalagriculture`) | 170 | `done` | Plus `314` `c:*` tags via `--include-c-tags` |
| `DAT-04` | Worldgen (`prosperity_ore`, `inferium_ore`, `soulstone` + `soulium_ore`) | 3 | `done` | Deterministic `HOOK_CHUNK_GEN`, exact upstream counts/Y-ranges/configs, `marrow.mod_block_state` |
| `GUI-01` | 8 native container screens + crosshair altar preview + config screen | 10 | `done` | `kit_vanilla` 9-slice bevels, `0px` radius, dual-res verified (`1280x720` `guiScale: 2`, `3440x1440` `guiScale: 3`) |
| `GUI-02` | Tooltips (`HOOK_ITEM_TOOLTIP` + in-GUI `extra_lines`) | 1 | `done` | Tier, augments, AOE offset, crystal uses, soul jar, XP capsule, watering can, daggers, accelerators, upgrades, bow/crossbow stats, set bonus |
| `CFG-01` | All 19 `ModConfigs` options + `/mysticalagriculture` command + `OPEN_CONFIG` | 19 | `done` | Persisted via `marrow.Save`, `perm_level >= 2` for `set`/`reload`/`reset` |
| `LOC-01` | Localizations (15 upstream locales, dynamic names synthesized) | 15 | `done` | `17,090` `mloc2` entries, zero raw keys, zero em dashes |
| `SEC-01` | Persistence (`MAS1`), `NetC2s` validation, conservation invariants | 1 | `done` | Fail-closed truncation/corruption, reach/dim/alive/owner checks, 1,200-step randomized click fuzz, `Escape` refund |
| `EXT-01` | Patchouli guidebook (`guide_book`, `patchouli_books/`) | - | `n/a` | Optional external mod |
| `EXT-02` | CraftTweaker scripts (`compat/crafttweaker/`) | - | `n/a` | Optional external mod |
| `EXT-03` | Jade / TOP / JEI plugin adapters | - | `n/a` | Optional external mods (Marrow `MRCP2` covers crafting recipes; custom JEI categories can be added via `MarrowMC/jei` interop on release) |