# Working on Mystical Agriculture

`marrow.blood` declares the host callbacks and capabilities. `package.blood` defines the build dependencies. Marrow discovers nested Blood files; `src/` is organized by responsibility **inside one Blood package and namespace**, not a collection of independently loaded mods. No folder order is required. External mods use [crop and plant definitions](docs/CROP_ADDONS.md), not direct access to this package's state.

## Where a change belongs

| Owner | Entry point | Decision |
|---|---|---|
| Model | [world](src/model/world.blood), [IDs](src/model/ids.blood), [stacks](src/model/stacks.blood), [slot rules](src/model/slot_rules.blood) | Shared records, identity and limits. No live session, I/O or host effects. |
| Runtime | [hooks](src/runtime/hooks.blood), [content events](src/runtime/content_events.blood), [node ticks](src/runtime/node_ticks.blood) | Connect host callbacks to gameplay in tick and shutdown order. |
| Session | [state](src/session/state.blood), [viewer](src/session/viewer.blood), [settings](src/session/settings.blood), [save state](src/session/save_state.blood) | Own data that lives across calls. World loads replace viewer data, not persistent GPU handles, input history or serial counters. |
| World access | [host queries](src/world/access.blood) | Read the loaded world and translate host block, player and position data. |
| Catalog | [defs](src/catalog/defs.blood), [crop registration](src/catalog/crop_registration.blood), [crop registry](src/catalog/crop_registry.blood) | What must exist before Minecraft starts versus the block, seed and essence lookups used in a world. |
| Compatibility | [datapacks](src/compat/datapacks.blood), [crop packs](src/compat/crop_packs.blood), [output preferences](src/compat/output_rules.blood) | Which server definitions are valid for this revision. No JSON parsing while matching a recipe or scanning a farm. |
| Crops | [growth](src/crops/growth.blood), [plants](src/crops/plants.blood), [harvest](src/crops/harvest.blood) | Growth rolls, external plant behavior, harvest rewards. Watering, accelerators, hydration and fertilizer have separate entry points here. |
| Recipes | [recipe book](src/recipes/recipe_book.blood), [crop recipes](src/recipes/crop_recipes.blood), [altar matching](src/recipes/altar_recipes.blood) | Recipe inputs, outputs and eligibility. Ordered crafting grids and unordered pedestal rings share definitions, not spatial rules. |
| Altars and machines | [altars](src/altars/altars.blood), [machine ticks](src/machines/machines.blood), [ports](src/machines/ports.blood) | World participants, progress, energy, slot access and when a result can commit. |
| Items and equipment | [host stack adapters](src/items/stacks.blood), [components](src/items/components.blood), [item actions](src/equipment/item_actions.blood) | Item identity and component bytes versus what happens when a player uses or wears the stack. |
| Menus | [session guards](src/session/server_menu.blood), [server menus](src/menus/menus.blood), [clicks](src/menus/menu_clicks.blood), [client phase](src/session/client_menu.blood) | Ownership, rollback, cursor refunds and close transitions. |
| Transport | [packet IDs](src/protocol/packet_ids.blood), [dispatch](src/network/network.blood), [stack codec](src/protocol/stack_wire.blood), [actions](src/protocol/client_actions.blood) | Stable tags, sender identity, serial checks and bounded replication. |
| Client | [client callbacks](src/client/client.blood), [GUI](src/client/gui.blood), [rendering](src/client/render.blood) | Local input, presentation and visual snapshots. Speed uses the wearer's local movement input. |
| Config and storage | [commands](src/runtime/config_events.blood), [config](src/config/config.blood), [persistence](src/storage/persistence.blood), [save codec](src/storage/save_codec.blood) | Settings, durable records and recovery. Keep old worlds readable and do not overwrite failed loads. |
| World generation | [features](src/worldgen/worldgen.blood), [randomness](src/worldgen/worldgen_random.blood) | Placement, origin-chunk boundaries and deterministic random streams. |

## Ownership and dependencies

Keep new rules in the module that can decide them with the least state. For example, resolving a component for saving needs only the world journal and the save mode. It cannot touch a viewer or a player inventory. Closing menus before the shutdown save belongs to the runtime hook: storage never calls back into menu handling. The renderer uses the authoritative world on an integrated server and the replicated display world on a remote client.

The [recipe records](src/recipes/data_recipes.blood) do not build the tables that use them. The [recipe book](src/recipes/recipe_book.blood) assembles those tables. Likewise, [pack resource reading](src/compat/resources.blood) does not know about crop or palette schemas, and [save sources](src/storage/save_source.blood) read existing blobs without depending on the write path.

Run `blood test` from `.packtools/` before moving definitions. The [layout test](.packtools/layout_tests.blood) looks for cycles between source files and domains using direct calls, constants and named types. It is a source-level check, not a compiler import graph. It cannot resolve receiver methods or dynamic dispatch. Keep the real build and gameplay checks.

Marrow omits `tests.blood`, `*_tests.blood`, `*_test.blood` and `*_spec.blood` from release fusion. Keep production types in ordinary source files, even when a native test can resolve them.

Session data is grouped by lifetime. The [world journal](src/session/save_state.blood) keeps pending drops, component bytes and permission to write together. The [viewer](src/session/viewer.blood) is replaced at world load, but key history and render resources survive. [Display peers](src/session/display_peers.blood) keep the last **successfully sent** content hash per recipient. A failed send consumes no serial and retries on the next tick.

## Asset pipeline

The `.packtools/` workspace is an offline executable, not a mod dependency. The [profile reader](.packtools/profiles.blood) validates module choices and derives preview metadata and cost estimates. [Shared validators](.packtools/validation.blood) check identifiers and resource paths. Only the input’s explicit `integrations` field reaches [generation](.packtools/companion.blood); a preview of the shipped profile must never silently opt a companion into pack-wide policy. Keep it outside the game package: Marrow includes ordinary nested `.blood` files in the code archive and rejects executable entry points there. A successful fusion alone does not check this boundary. Run `marrow pack` as well and verify the archive contains the mod manifest and `content.mcnt` but no tool sources.

- **Generate:** the [offline Blood package](.packtools/) validates each distinct borrowed model once per plan. It creates new companion directories only. [Registration](src/catalog/crop_registration.blood) is shared with the mod; previews do not write files.
- **Assemble:** [register_content](src/catalog/defs.blood) contributes definitions directly to Marrow’s builder. The manifest owns the target, capabilities and hooks. Do not build a second archive or maintain another header in code. Validate textures, animations, item models and metadata with the [build checks](README.md#build-and-verify).
- **Load:** [world load](src/runtime/hooks.blood) stages the selected crops and modules. Server-side material and mob checks run on the next tick; installed mods never select crops. The creative tab uses the same enabled souls as the catalog.
- **Reload:** [pack discovery](src/compat/resources.blood) partitions one ordered listing into the pack selection, crops, plants, materials, outputs, ore recipes and vessel palettes. The server retries by folder if the listing is oversized. Readers reuse bounded buffers. Only output preferences merge across layers of one resource ID; a revision change cancels publication. Remote clients can read an initial palette without querying server-only tags.
- **Render:** [world rendering](src/client/render.blood) uploads the vessel sprite and geometry lazily. The cap and side passes share instances and retain only a compact per-vessel clip offset. Reset world-specific block states, not reusable buffers. Keep the vessel sprite, menu glyph sheet and connected-glass metadata even though they are not plain model references. Resolve [translations](src/client/localization.blood) against the current locale, not a startup cache.

The [artwork guard](.packtools/asset_tests.blood) checks the reverse of Marrow’s reference validation: starting from item definitions, blockstates, equipment layers and explicit runtime sprites, it follows models, textures and metadata. An unused model cannot keep its own textures alive. If new code loads a sprite directly, add it to the runtime roots with the code change.

## Follow one crop

[Bundled entries](src/catalog/builtin_crops.blood) and [addon rules](src/compat/crop_packs.blood) use the same [CropDefinition](src/catalog/crop_types.blood). `define_crop` derives registry keys and effective tier. The seed recipe and reprocessor use the definition rather than parsing item names. Soul IDs are persisted, so append new IDs and keep existing assignments stable.

For example, the bundled tin declaration is `builtin("tin", TIER_TERTIUM, ing_tag(content.id_hash("c", "ingots/tin")), .Shared)`. The tag describes the material, not whether to include the crop. The internal Blood API is shared within this package; independent mods and pack authors use the [JSON contract](docs/CROP_ADDONS.md) rather than importing runtime state.

[Essence upgrades](src/recipes/crafting_tables.blood) use the same four-input cross for loose and packed materials. The grid and Infuser share crystal wear and remainder handling. The Bloodium Altar explicitly consumes the Master to create the Bloodium Crystal. Any positive redstone signal pauses the Harvester.

[Material rules](src/compat/material_rules.blood) bind reserved crop IDs to item tags and ordered conversion recipes. Unselected definitions are not read. World load stages selected rules without querying server-only tags. The server checks the input, usable output and required crux tags before publishing the revision. A changed tag read retries instead of partially applying a pack. Reload updates the seed material even when the enabled bit stays true. The [output resolver](src/compat/output_rules.blood) ranks eligible tag members once per revision, preferring exact items over provider order. Both crafting and the Ore Infuser [recheck live membership](src/recipes/recipes.blood) before paying a result. [Mob rules](src/compat/mob_bindings.blood) replace entity and extraction mappings together without reallocating soul IDs. [Provider contract](docs/MATERIALS.md).

Keep **registration** separate from **selection**. Pack selection controls availability and progression, never registration order. The declared tier stays immutable. Each reload recomputes the effective tier and updates both seed crafting paths from the same recipe ring. Insanium and Bloodium are crop tiers six and seven. `crop_material` maps them past the Awakened Supremium equipment branch. `crop_tier_limit` is the shared ceiling for seed rules, recipes and machines. The Infuser’s six real input slots still hold Inferium through Insanium; Bloodium is output only. The [integration reader](src/compat/integrations.blood) accepts one pack-wide file. No provider scan, output preference or missing input can grant permission.

1. At fusion the content exporter registers the built-ins. An addon registers its own blocks and items, using the same registration helpers if generated by [the host tool](.packtools/crop_addon.blood). Neither needs to edit the other mod's source.
2. `on_world_load` resets the previous session. Remote clients also receive this callback. Only `on_server_tick` calls `refresh_datapacks` for server-resolved tags. A changed revision during a read defers publication until the next tick.
3. `replace_addon_crops` replaces the reloadable suffix of the catalog and recipes. `CropIndex` owns the three hash indexes. Each reprocessor entry has the same index as its crop; a seed infusion references that index explicitly. Indices are not save IDs or wire IDs.
4. An altar matches a seed recipe, rechecks loaded participants and computes all remainders before consumption. Planting uses the seed item's registered block. A growth pulse either runs the resource crop rules or requests the owning mod's random tick. A farming adapter does not gain an essence recipe.
5. `scan_crop` and `scythe_harvest` share harvest rules, but the former stores output in the machine and the latter drops it into the world. Ordinary player breaks use the block's loot table and a separate bonus hook.

## Machine definitions

[Ore rules](src/compat/ore_rules.blood) validate the incoming crop set, including addons introduced in the same reload. [Ore Infuser recipes](src/recipes/ore_infusions.blood) compile the selected replacements and defaults into two indexes. The unordered pair finds a job; the single-input index serves automation and shift-click. Neither stores tag members. Crop selection and the current output tag still gate the result. [Processing](src/machines/processing.blood) checks space and energy before consuming either input.

[Machine rules](src/machines/machine_rules.blood) define the base cycle and upgrade multipliers shared by processing, ports and tooltips. Furnace times still come from the matched cooking recipe and fuel is queried at burn time.

## Boundaries to preserve

- [Server tick](src/runtime/hooks.blood): refresh data, retry pending writes, drain local actions, tick nodes and accelerators, then update players and viewers. Do not persist client UI state or reuse a tick-local smelting answer across ticks.
- [Click commit](src/menus/menu_clicks.blood): inventories and cursors belong to players, machine contents to the world. Stage changes before flushing slots. A failed flush cannot charge ingredients or publish output.
- [Client menu](src/session/client_menu.blood): only an open session owns a renderable snapshot. Closing retains its serial so a late snapshot cannot reopen it. The server checks both queued and remote actions against the sender's current session.
- [Component identity](src/storage/patch_table.blood): byte equality, not the hash or the previous session's handle, determines whether two patches match. [Saving](src/storage/save_components.blood) prefers live IDs, then cached and unmirrored IDs. [Restoration](src/storage/restore_components.blood) keeps a separate old-to-new mapping for each blob.
- [Save lifecycle](src/storage/persistence.blood): clearing write access before decoding protects both blobs after a failed load. A partial write keeps the session dirty. [Pending drops](src/storage/drops.blood) must persist the transition to empty so a restart cannot deliver them twice.
- The host state lease and shared catalog still connect multiple domains. The folders do not enforce isolation at compile time. Keep packet formats in the codecs, never send process-local component handles, and test changes to saves and wire layouts against the existing fingerprints.

[Native tests](tests/native/) exercise rules and simulated hooks. [Standalone scenarios](tests/e2e/) require Minecraft. [Addon scenarios](tests/addons/) require the indicated provider or [module selection](docs/PROGRESSION.md#verification). See [verification and limitations](PARITY.md#scope).
