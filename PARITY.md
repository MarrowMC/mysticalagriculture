# Mystical Agriculture Parity Manifest

- **Upstream:** `BlakeBr0/MysticalAgriculture` (branch `26.1`, version `26.1.2-9.0.12`, commit `c1597f2b879291f5e69b5096c972061476af95ff`, MIT)
- **Port:** `MarrowMC/mysticalagriculture` (unofficial standalone Marrow port, Blood `0.0.26`, Minecraft `26.4.1`)
- **Development target:** Blood 0.0.26, Marrow `^0.3.26` for server-resolved tags and synthetic item events. The [v0.0.3 prerelease](https://github.com/MarrowMC/mysticalagriculture/releases/tag/v0.0.3) still targets Marrow `^0.3.22`. Install matching client and server builds.
- **Scope:** 71 standalone feature rows and 3 optional adapter exclusions. The table records implementation coverage. `done` is not certification of identical behavior in every case.
- **Historical audit:** [Version comparison and regression results](docs/PARITY_HISTORY.md). All ten previously failing comparisons and seven controls now pass.

## 26.1 standalone gameplay parity

**Accepted for the tested standalone scope.** Single-player and two-client dedicated checks passed on the preview and were repeated with Marrow built from the `v0.3.26` tag. The [Enchanter differences](#enchanter-differences) and [machine edge cases](#machine-edge-cases) below are approved gameplay rules, not outstanding fixes. This is not release certification for Marrow 0.3.26.

- Use upstream `26.1` as the gameplay baseline. Earlier versions inform regression tests; restoring removed features is a separate, later decision.
- Verify standalone single-player and dedicated multiplayer in Minecraft. For multiplayer, use two clients to check independent menus and cursors, shared machine updates, disconnect refunds and reconnects. Offline validation and SimHost alone do not meet this requirement. Optional integrations are not prerequisites.
- Decide upstream quirks individually. Record the observed difference and player impact before choosing whether to reproduce it. The [XP Capsule rounding case](docs/PARITY_HISTORY.md#regression-results) and inclusive spawner draw are approved Java matches.

## Verification and open comparisons

- The spawner matches Cucumber 9.0.7: `randInt(0, 49)` includes both endpoints. Index 49 gives offset (−3, +4), one column beyond the square, on 1 in 50 draws.
- **Marrow [v0.3.26](https://github.com/MarrowMC/marrow/tree/v0.3.26) source build** (`62cfe63`, SDK schema `0x0e7c79905cece7b2`, Blood 0.0.26, Linux ARM64). The unmodified manifest passed strict wiring, 250 native tests and release fusion. Seven host tests passed. The standalone image (SHA-256 `2fec6434fcf4c3fe585eb257dd449a09ddd9fca1388f4bfaef248414f3002f18`) completed 103,000 fuzz steps without traps or violations and 1,690 live checks: relaunch 511, ultrawide 87, gameplay 875, worldgen 84, equipment 133. The first concurrent equipment run missed a Shift-click (121/124); the unchanged scenario passed in isolation. It now holds Shift for three frames after each click, adding nine waits without changing assertions.
- **Pack tests, separate from standalone:** Garden plus two local Blood fixtures providing `#c:ingots/tin`. Eight tin essence returned four `alloys:tin_ingot` (238/238 checks including Garden), four `foundry:tin_ingot` after reversing the preference (98/98), and four Foundry ingots after rebuilding without Alloys but keeping the Alloys preference (98/98). The fixtures are not independent third-party mods. Two loopback clients shared a furnace, disconnected one player with a carried stack, reloaded server data, rejoined and recovered exactly three iron and five gold across separate menus. Both reported zero traps. See [native pack tests](tests/native/pack_tests.blood) and [configuration](docs/CROP_ADDONS.md#choose-a-tagged-output).
- **Earlier preview:** [Marrow f9fd9eceb](https://github.com/MarrowMC/marrow/commit/f9fd9ecebbf1cda15d84dbb2fde575c7d401565a), schema `0x1E4AAC4972966FD2`, Linux ARM64. This source revision includes the APIs scheduled for 0.3.26 but still identifies as 0.3.25. Its CLI rejects the new manifest minimum. For preview testing only, a disposable copy used the earlier SDK declaration; the game code and assets were identical. The tagged-source run above supersedes that workaround.
- On the preview, 244/244 native tests passed with no cached verdicts, skips or refusals. The earlier 6,144-case matcher replay agreed with the original on the same default inputs. Strict wiring passed; the ten existing English-name warnings remain.
- The preview build (SHA-256 `168ae182059ea267d6c752351445cc7b0675b9dd33baf27e092446423823648e`) passed 1,681 live checks across five scenarios: working slice with relaunch (511), ultrawide (87), full gameplay (875), world generation (84) and equipment (124). Three fault profiles completed 103,000 steps with no traps or violations.
- [Garden addon](tests/addons/garden.json): a separate two-mod fusion passed 162/162 checks, including a honeycomb infusion, planting, fertilizer, scythe harvest, replanting and exactly four essence from two reprocessed seeds. This is separate from standalone parity. [Native tests](tests/native/integration_tests.blood) cover reloads, index 255 and beyond, tagged ingredients, and a custom farming block with a directional state. A separate live comparison used a disposable Garden variant without resource-crop integration and a `stage=0..3` property. Without the plant rule fertilizer left the plant at stage 0 and the scythe yielded nothing. Adding only `plants/quartz_glass_crop.json` produced stage 3, one drop and a reset to stage 0 (48/48 checks). No unrelated third-party mod was used.

### Gameplay checks

- [Session tests](tests/native/session_tests.blood) cover stale local closes, failed slot writes, both refresh deadlines, per-tick packet limits, integrated-client authority, disconnects, world resets and render-source isolation. [Display tests](tests/native/display_sync_tests.blood) verify a refused snapshot is retried next tick without skipping its serial. [Save tests](tests/native/save_session_tests.blood) verify independent blob retries, clearing a delivered queue and canonical cursor IDs. [Break tests](tests/native/drop_tests.blood) distinguish editable mirrors from actual drops.

- [Equipment scenario](tests/e2e/05_equipment_720p.json): load 12 lily pads, 128 experience essence and 3 books. A single output shift-click yields two Aqua Affinity books; the unused book returns to the main inventory. Two 40-tick walks on the same flat lane distinguish ordinary movement from Speed III installed through the Tinkering Table. A separate instrumented two-client run verified that only the wearer received the boost.
- Mixed-version multiplayer: the refactored server ran with an English client from before the ownership split (SHA-256 `5482c0bac1115452ebdbce0b98386fd43408ba8ad29eec06f5f2c41bbf2a14fb`) and a Traditional Chinese client from the new build. They first shared a furnace. The second client disconnected carrying five raw gold, rejoined with all five, then opened a different furnace. Both players deposited and retrieved their own stacks; the server reported three raw iron and five raw gold in their respective first main-inventory slots. Both clients reported one mod and zero traps.
- [Growth tests](tests/native/growth_tests.blood) cover rain at the block above farmland, resolved soil tags and diagonal crowding. On a fully hydrated bed a same-species diagonal neighbor changes the growth roll from 1 in 3 to 1 in 6. [Offhand watering](tests/native/offhand_tests.blood) and [mining](tests/native/mining_parity_tests.blood) exercise the actual player hooks.
- [Machine tests](tests/native/machine_tests.blood) cover consecutive Awakened Harvester scans. Burnable harvests shift-click into fuel without overflowing into player inventory. [Screen tests](tests/native/spawner_gui_tests.blood) cover remaining fuel and localized mob odds, including the 90/5/5 zombie mix.

### Enchanter differences

Two behaviors in [26.1 EnchanterRecipe.java](https://github.com/BlakeBr0/MysticalAgriculture/blob/c1597f2b879291f5e69b5096c972061476af95ff/src/main/java/com/blakebr0/mysticalagriculture/crafting/recipe/EnchanterRecipe.java) are intentionally not reproduced. Keep compatible enchantments and charge by matched ingredient, not slot index.

- Lines 96–102 reject a different enchantment when it **is** compatible. The port accepts Sharpness on an Unbreaking sword, keeps Unbreaking and rejects a conflicting Smite. [Scenario 03](tests/e2e/03_full_parity_720p.json) exercises both cases.
- Lines 141–154 debit ingredients by recipe index even though matching is unordered. With 130 experience essence first and 25 spider eyes second, a level-II Bane of Arthropods result should cost 128 essence and 24 eyes. The Java remainder calculation subtracts 24 from the essence and 128 from the eyes. The port leaves 2 essence and 1 eye in the correct slots. See [menu tests](tests/native/menu_tests.blood).

### Machine edge cases

- **Inventory boundaries:** In the [26.1 containers](https://github.com/BlakeBr0/MysticalAgriculture/tree/c1597f2b879291f5e69b5096c972061476af95ff/src/main/java/com/blakebr0/mysticalagriculture/container), the furnace and reprocessor use the half-open range `4..30` and the spawner uses `3..29` for non-recipe, non-fuel items arriving from the hotbar. That omits the final main inventory slot. The Soul Extractor skips this fallback from the last hotbar slot. Keep all 27 main slots and all nine hotbar slots eligible. Actual inputs, upgrades and fuel take priority. [Machine tests](tests/native/machine_tests.blood) exercise the last slots in both directions on all six powered machines.
- **Spawn attempts:** Keep the Java cutoff in `SouliumSpawnerTileEntity.java:401–411`: the post-decrement and subsequent zero check reject the twentieth candidate even when clear. No mob remains and no essence is consumed. [Boundary tests](tests/native/spawner_tests.blood) distinguish success on attempt 19 from failure on 20. This is separate from the approved inclusive position draw.

### Published v0.0.3 on Marrow 0.3.25

- `marrow test`: 190/190 passed (including the 17 historical cases), no cached verdicts, skips or refusals. Blood lint and strict wiring passed; Marrow reported 10 English-name warnings for nine essence models and the unused guidebook model. All 593 item definitions have English names.
- Release fuse and three fault profiles: 200 × 100 steps at 5%, 200 × 100 at 25%, 630 × 100 at 25%. No traps or violations; the last profile reaches 210/210 blocks. These checks do not compare two game clients.
- Unpacked both v0.0.3 release layers and fused them for Linux ARM64. Test `.clot` SHA-256: `365574289e13fb4fee97718c7fe522dce871e266c399468e8326160158cc078a`. All four strict Minecraft 26.4.1 scenarios passed sequentially with the runtime required: working slice 511/511 including relaunch, ultrawide 87/87, full scenario 875/875 and world generation 84/84. The upstream arena cleanup split added two steps. These are 1,557 checks, not an exhaustive equivalence proof. On an earlier build a concurrent run missed the furnace GUI; the cause is unconfirmed.
- Compatibility: `tests/native/save_codec_tests.blood`, `tests/native/menu_tests.blood` and `tests/native/config_tests.blood` pin the byte fingerprints from `5d2ce7b` for both MAS1 and MAPD versions, the component-bearing menu and config, plus literal click and close packets. On 0.3.25, two v0.0.3 clients shared a furnace in a pre-refactor world. After a disconnect and reconnect the server confirmed three raw iron for one player and five raw gold for the other, with zero client traps. In the earlier 0.3.22 run the optimized server loaded a pre-refactor world and served both the old (`5d2ce7b`) and new clients simultaneously. Both saw the same three iron; the old client disconnected with five gold on its cursor and rejoined with exactly five. After retrieval the server reported the original inventories. This is a local offline-profile test, not public-server authentication testing.
- Parity checkpoint dedicated loopback retest: English and Traditional Chinese clients saw the same 3 iron in one furnace while only the second held 5 gold. After disconnecting and rejoining, that player had exactly 5 gold; the first retrieved the 3 iron. Server inventory queries confirmed the totals, and both clients reported one active mod and zero traps.
- Previous archive (`6586b266…`), dedicated loopback retest after restart: English and German clients opened the same furnace. Both saw the three iron A inserted; only B saw five gold on the cursor. B disconnected while carrying it, then rejoined with exactly five gold and could still see the three iron. After A retrieved the iron, server queries confirmed both original inventories. Both clients reported one active mod and zero traps.
- Earlier dedicated smoke test (archive `0cb95be4…`): a private loopback server and two separate 960×540 clients. Both opened different furnaces. A shift-clicked 3 raw iron while B held 5 raw gold on the cursor. B disconnected, rejoined with exactly 5 gold, and saw A's 3 iron in the shared furnace. A retrieved the iron; B inserted gold and both screens showed 5. B retrieved the gold. A placed and removed iron on a pedestal in view of B. Server inventory queries ended at 3 iron and 5 gold; both clients reported one active mod and zero traps. This was a local offline-profile test, not an authenticated public-server or latency test. Both clients and the server were stopped.
- Remaining limits: exact whole-world layouts, arbitrary modded tag graphs, automation callers using synchronous dispatch and optional integrations. Remote display snapshots contain up to 48 tracked nearby public displays per viewer; large component patches may render as base items. The server remains authoritative. The 32-bit accelerator delay limit still applies.

- Live variant check: in a one-block-high glass enclosure all five slimes retained by the spawner were small (NBT Size 0). The taller control produced Sizes 0, 1 and 3. The host finalizes on synchronous spawn rather than before insertion, so failed clearance requires removing the mob. SimHost verifies no retained entity and no essence debit on failure. This does not establish identical spawn event ordering for other mods.
- Locale check: the Tinkering Table, Fish Soul Jar and config screen ran in all 15 languages. The Traditional Chinese toggle changed from 開啟 to 關閉 in the live semantic tree. Key and placeholder checks cover 888 UI and display keys per locale, not a linguistic review of all translations. The custom screen font supplement covers shipped menu labels, not arbitrary resource-pack characters.

### Datapack and automation comparisons

See [Marrow upstream follow-ups](docs/MARROW_UPSTREAM.md) for host reproductions, source links and acceptance checks.

- **Item tags:** A test pack replaced `c:gems/diamond` with apple. On Marrow 0.3.22 and 0.3.25, the union from `Data.tag_entries` still contained diamond, so the port filtered it using a partial datapack parser. With `Data.resolved_tag_entries` the server and altar now agree with vanilla through enable, disable, re-enable and reload without that parser. Recipe inputs (including crystals) and tag outputs use the same server snapshot. Empty, unavailable and interrupted replies never fall back to baked members. The live replacement check covers item tags. SimHost separately tests resolved block membership for sickles, effective farmland and the awakened growth bonus. Resolution starts on the server tick because remote clients also run world load and cannot access server tags.
- **Essence Vessels:** Upstream `EssenceVesselColorManager.java:31–60,77–92` uses a **server datapack**, not a client texture reload. With air set to `#123456`, water to black and earth omitted, both connected clients received those colors and white for earth. Disabling the pack restored defaults; re-enabling restored the custom palette. A separate 13-byte S2C message (tag 6) carries RGB for air, earth, water and fire. Older clients can ignore it. The live probe checked the received values; SimHost separately checked that black still emits a mesh. No pixel-perfect comparison is claimed.
- **Watering:** Synchronous synthetic item use cannot re-enter native dispatch. With Marrow's deferred API the server delivered four marked watering events. Watering disabled left dry farmland at moisture 0. After enabling it, attempts at ticks 380, 383 and 390 produced moisture 7, 0 and 7 respectively, resetting to dry before each attempt. All four returned the can. An unmarked event with missing player vitals is no longer mistaken for automation.

## Machine tick comparison

The baseline is `5787eb4`. A tick-local `ProcessingTick` shares successful smelting matches by dimension, item and component ID, and output limits by item and component ID. The original eight entries per lookup were discarded each tick. The [diverse farm comparison](#diverse-recipes-and-irrigation) covers the current sizes. Missing replies, upgrade speeds, slot capacity checks, progress and energy stay machine-specific.

- Dedicated loopback, two headless players, 256 raw-iron furnaces, 256 diamond seed reprocessors, 1,024 crop columns with four accelerators each. Minecraft random ticks were disabled; accelerator pulses were enabled. Temporary Blood probes seeded inventories and measured elapsed time with `Core.monotonic_ns()` every third tick from tick 61 through 658. Both builds reported 512 active machines, 4,096 accelerators and identical aggregate output at all 200 samples, ending at 2,478 items.
- With the server pinned to the same three cores and clients on separate cores, median machine time fell from 680 to 257 µs. The measured section from the node loop through display sync fell from 855 to 453 µs (p95: 1,480 to 1,005 µs). Without CPU pinning the median also fell, but p95 rose from 1,772 to 2,174 µs. These are workload-specific samples, not a general TPS guarantee. At that checkpoint, distinct recipes colliding in the same slot could still require one host call per machine.
- Without probes, each of those two releases loaded a copy of the same saved farm with two clients. After a 200-tick warmup, three `tick sprint 600t` runs reported 1.28/1.12/1.19 ms per tick on the checkpoint, 0.68/0.47/0.40 on the new build, then 1.17/0.95/0.85 back on the checkpoint. The first baseline overlapped the headless test suite; the final baseline did not. Sprint timing includes the entire server, not just this mod.

### Refactor versus optimized baseline

Same two-player workload and CPU affinity as above. Two runs per version, 200 samples per run. The temporary probes measure the node loop through display synchronization, not the entire server tick. All 400 paired samples matched the baseline's player, machine, accelerator and aggregate output counts. Each run ended at 2,478 output items.

| Version | Machine median | Machine p95 | Measured section median | Measured section p95 |
|---|---:|---:|---:|---:|
| Optimized baseline `5d2ce7b` | 253 µs | 847 µs | 446 µs | 962 µs |
| Domain split `a919651` | 247 µs | 846 µs | 446 µs | 1,019 µs |
| Indexed stack limits `9b81867` | 198 µs | 804 µs | 388 µs | 959 µs |

The structural changes alone did not improve the section median. The final build checks fixed unstackable item membership through a set rather than scanning the tool catalog for every occupied comparator slot. The final section p95 is effectively unchanged from baseline. Timings vary with workload and host scheduling.

### Consecutive tick measurements versus `a756847`

Same pinned two-player farm as above, now recording **every tick** from 61 through 660. Two fresh runs per build, 600 ticks each. Temporary probes paired two samples per log entry to stay under Marrow’s log limit. All 1,200 corresponding samples matched on player count, active machines, accelerators and aggregate output. Each run ended at 2,484 output items. The extra two ticks explain the difference from the earlier 2,478.

| Node loop through display sync | Median | p95 | p99 | Maximum (p100) | Over 1 ms |
|---|---:|---:|---:|---:|---:|
| Before | 386 µs | 946 µs | 1,039 µs | 2,064 µs | 36/1,200 |
| After | 292 µs | 359 µs | 467 µs | 1,502 µs | 3/1,200 |

Marrow coalesces save requests by mod. The first changed machine now notifies it on the same 20-tick cadence instead of making 512 identical calls. The node walk reuses the last confirmed loaded chunk only for that walk. Growth still reads every neighbor but reuses successful soil properties for consecutive identical block states. Crop identifiers index the catalog; recipe availability remains live.

These are nearest-rank timings of the measured section, not whole-server tick times. The maximum is sensitive to scheduling: individual before runs peaked at 1,270/2,064 µs and after runs at 1,172/1,502 µs. The final build still had one furnace-loop spike of 1,370 µs. No timing probes ship in the release.

### Farm and lookup sweep versus `1187357`

The release through `723f910` reduced median time but **did not improve worst-case tick time**. Same two-player farm, four runs per build, 600 consecutive measured ticks per run. The first comparison ran before/before/after/after; the repeat ran before/after/after/before with JVM pause logging. No samples were removed. The measured section is not the entire server tick.

| Node loop through display sync | Median | p95 | p99 | Maximum | Over 1 ms |
|---|---:|---:|---:|---:|---:|
| Before | 291 µs | 358 µs | 464 µs | 1,960 µs | 5/2,400 |
| After | 263 µs | 367 µs | 631 µs | 4,100 µs | 12/2,400 |

- The accelerator median fell from 133 to 110 µs. The largest observed after spike spent 3,789 µs in the reprocessor half of the node loop. The cause is not isolated. The repeat alone also showed a lower median and a higher maximum.
- Machine output, player count, active machines and accelerator count matched on all 2,400 paired ticks. Live crop and RNG traces varied even between baseline runs. A separate deterministic SimHost comparison against the original scalar implementation matched each tick's crop states, saved world bytes and next random value for four seeds × 160 ticks. Each of four live checks also compared all 1,024 soil beds against scalar reads at the same instant with zero differences.
- Separate lookup probe after the timed window: 1,024 position queries, half hits, half misses, four runs. At 8,192 nodes the linear scan took 2.845–2.950 ms per batch, versus 6.1–6.6 µs indexed, with matching result checksums. This excludes index construction and does not predict total TPS. The position map is derived on load, never serialized. Add and remove nodes through `world_upsert_node` and `world_remove_node`; mutating the vector structure or positions directly can invalidate it.

### Isolating machine stalls after `12e8ba4`

Separate temporary Blood timers bracketed each call to `match_cooking` and `known_stack_limit` on cache misses. On the original iron-only workload, **every measured tick** in three 600-tick baseline runs made one cooking query and two output-limit queries. Two runs stayed under 1 ms. In the third, the 2.606 ms peak coincided with 1.833 ms of server-thread scheduling delay; only 0.591 ms was inside the three lookups. A separate JVM method-tracing run showed spikes in different parts of the loop.

A 600-tick post-change iron-only run still made exactly those three queries per tick. Its two samples over 1 ms included one where the seed output-limit lookup alone took 933 µs of the 959 µs reprocessor pass, with no corresponding recorded safepoint or scheduling delay above 50 µs. There is no safe server-side revision signal here to reuse mutable host replies across ticks. The earlier 4.1 ms observation had no per-call or scheduler trace, so its specific cause cannot be recovered.

Two distinct mechanisms appeared in follow-up tests:

- **Time off CPU and JVM pauses.** In a mixed-input diagnostic run, a 4.207 ms sample included a 3.731 ms increase in Linux server-thread run-queue delay. All nine samples over 1 ms in that run overlapped measured scheduling delays. Another run's 29.984 ms sample overlapped a 29.187 ms G1 safepoint. The scheduler counter was sampled about every millisecond; these observations are not precise subtractions from elapsed time.
- **Avoidable host calls.** Raw iron and potatoes in alternating furnaces collide in both lookup tables: both inputs start at slot 2 and both outputs at slot 7. Replacing the previous entry on each collision caused 256 cooking queries and 257 limit queries per tick including the seed reprocessors. With the original eight-slot tables, bounded probing reduced that to 2 and 3, respectively, throughout 600 instrumented ticks. Only successful replies are stored. Full identities, per-machine capacity checks, and the one-tick lifetime are unchanged.

Timing comparison without the per-call timers or JVM method tracing: two players, 128 raw-iron and 128 potato furnaces interleaved in insertion order, 256 diamond seed reprocessors and 4,096 accelerators. Four fresh servers ran before/after/after/before. The same outer probes measured ticks 61–660, with all samples retained. The only production difference was `src/machines/processing.blood`.

| Node loop through display sync | Median | p95 | p99 | Maximum | Over 1 ms |
|---|---:|---:|---:|---:|---:|
| Direct replacement | 501 µs | 545 µs | 753 µs | 35.980 ms | 8/1,200 |
| Bounded probing | 270 µs | 369 µs | 690 µs | 8.128 ms | 7/1,200 |

The machine loop alone fell from 370 to 143 µs at the median. Both before-run maxima coincided with young-generation collections in the same logged second. Both versions still exceeded 5 ms twice; the maximum is not a latency bound. All 1,200 paired samples matched on player, active machine, accelerator and aggregate output counts, ending at 2,484 items. The mixed-input result is separate from the original iron-only comparison.

### Diverse recipes and irrigation

The previous mixed farm fit into eight entries. Cycling through 16 smelting recipes and 16 seed types on the same 512 machines exceeded both tables. Separate probes saw 194 cooking and 466 stack-limit lookups per tick. With 32 cooking entries and 64 limit entries, the host answered once per distinct key (16 and 32 calls). The stack-local `ProcessingTick` grew from 776 to 4,104 bytes, once per node walk, without heap allocation or cross-tick reuse. More distinct keys than slots can still cause replacements.

Two fresh 600-tick runs per build, before/before/after/after, used sticks so the machines refueled together every 50 ticks. The comparison below omits the per-call timers but retains every tick including refuels and JVM pauses. All 1,200 paired machine output counts matched and machine save fingerprints agreed at ticks 200, 400 and 660.

| Node loop through display sync | Median | p95 | p99 | Maximum | Over 1 ms |
|---|---:|---:|---:|---:|---:|
| 8 cooking / 8 limits | 645 µs | 771 µs | 1,556 µs | 24.901 ms | 22/1,200 |
| 32 cooking / 64 limits | 284 µs | 452 µs | 1,154 µs | 2.654 ms | 18/1,200 |

Both baseline maxima coincided with G1 collections in the same logged second. The maximum is not a guaranteed speedup. In a separate timed pass all 12 refuel ticks still queried fuel 512 times. Minecraft resolves `COOKING_FUEL` against a loot context that can vary between calls, so fuel is intentionally not shared.

Farmland now checks the same 9 × 2 × 9 region in three strips and falls back to cell reads on incomplete replies. On the live farm, timed batches of 32 checks (32 batches before, 64 after) reduced median time per dry check from 36.31 to 3.52 µs and last-cell water from 35.99 to 3.34 µs. Water at the first cell was slower (0.23 to 0.37 µs). These separate probes ran after the machine timings, not inside them.

### Automation and menu queries

The insertion path now asks for fuel only if that face can feed the machine’s fuel slot. It reads the live stack limit only if varying the limit from 1 to 99 could change a slot transfer. Menu clicks check fuel on the stack that can actually enter a fuel slot, not both stacks on every click. This does **not** reuse fuel results: the live stick and coal components reference context providers, not literal burn times. The datapack revision alone cannot tell whether two evaluations will agree.

A dedicated-server probe timed six batches of 256 simulated reprocessor insertions per sample. Four runs (before/after/after/before) produced 128 samples per version. The median sum of batch times fell from **1.038 ms to 0.306 ms**; p95 fell from 5.172 to 1.705 ms. All 196,608 decisions per version gave matching batch totals. This measures insertion logic with live host queries, not an entire tick or the PortBus transport. The top-feed merge still needs a live limit and its p95 rose from 707 to 861 µs per batch.

A separate SimHost comparison against the previous code checked exact amounts and final node state for 91,000 port cases (all 13 node kinds, seven face values, stack sizes, components and inventory states), including simulation without mutation. Across 20,800 click cases, cursor, inventory, machine state and click outcomes matched.

### Altar and seed matching

Infusion now tracks occupied pedestals with one bit per slot instead of copying stacks into a compact array. Matching takes the lowest available matching slot in recipe order, even when a material tag contains the essence. Exact items compare directly. Seeds that start with a tag still check for enough essence before querying the registry. A typed tag reply lives only for the current search; failed reads are not cached. Crafting grids check declared edges before corners.

The previous matcher made stone seeds and the first augment slower by doing extra work even for exact items. The first bitmask build (`06cf5c5a…`, before the recipe table cleanup) was faster on all six workloads at the median, p95 and observed maximum in this comparison. The maximum is not a latency bound. Diamond infusion peaked in the first measured batch in all six runs. That bitmask build took 446.097 µs at worst, versus at most 66.289 µs in later batches.

Dedicated 26.4.1 server, two clients, live tags. Order: original, previous, bitmask, bitmask, previous, original. Each cell is **median / p95 / maximum in µs per 32 calls**, 184 batches per scenario per version, not tick time. Every batch returned the same match count and result ID across versions.

| Scenario | Original (`2fb8fdd`) | Previous (`da8b594`) | Bitmask |
|---|---:|---:|---:|
| Stone seeds | 8.112 / 8.480 / 22.144 | 9.232 / 10.400 / 25.728 | 4.016 / 4.512 / 4.656 |
| Diamond seeds | 2603.975 / 2865.737 / 3005.241 | 55.936 / 66.048 / 451.714 | 52.480 / 54.688 / 446.097 |
| Unknown material, valid essence | 10149.004 / 10349.521 / 10673.501 | 64.417 / 65.761 / 78.832 | 56.896 / 57.568 / 67.648 |
| Diamond with the wrong essence | 9911.211 / 10019.980 / 10431.389 | 15.617 / 16.000 / 29.648 | 11.888 / 12.000 / 12.096 |
| Absorption I augment | 1.376 / 1.696 / 1.808 | 1.728 / 1.936 / 2.176 | 0.960 / 1.216 / 1.472 |
| Diamond seeds in a crafting grid | 567.394 / 570.434 / 595.218 | 44.416 / 44.929 / 59.008 | 42.240 / 42.768 / 50.400 |

A separate SimHost comparison against the original matchers covered 3,072 infusion cases, 2,160 seed grids and 912 awakening cases. It checked every compiled recipe, rotated and incomplete rings, and all 24 vessel permutations with both sufficient and insufficient essence. All 6,144 results agreed, including vessel slot mappings. The native suite also checks all 255 nonempty pedestal layouts with both matching and mismatched items.

### Recipe table cleanup

Recipe builders now describe the repeated grids, pedestal layouts and weighted spawn pools once. A temporary Blood comparison rebuilt the previous literal tables alongside the new builders. All 621 entries across ten tables (including spawn weights) agreed in order and every retained field. Removed fields were unused inside the mod: alternate-item predicates had no producer, altar IDs had no reader, and enchantment compatibility comes from the live registry. The custom crafting and farmland recipe IDs are still required and checked. The 6,144 matcher comparisons above also passed after cleanup.

Same two-client probe and units as above, in before / after / after / before order (184 batches per version per case). All counts and results agreed. All six medians fell; tail timings were mixed. Diamond infusion peaked on the first batch in every run. The largest wrong-essence batch occurred after warm-up. These observations do not establish a change in whole-tick latency.

| Scenario | Before cleanup (median / p95 / max) | After cleanup (median / p95 / max) |
|---|---:|---:|
| Stone seeds | 4.032 / 4.272 / 4.528 | 3.776 / 3.968 / 4.288 |
| Diamond seeds | 52.336 / 60.960 / 439.569 | 50.992 / 59.056 / 441.729 |
| Unknown material, valid essence | 56.912 / 57.872 / 135.232 | 55.328 / 63.041 / 70.289 |
| Diamond with the wrong essence | 11.872 / 12.064 / 25.888 | 11.312 / 11.712 / 27.184 |
| Absorption I augment | 0.896 / 1.024 / 1.136 | 0.832 / 0.960 / 1.136 |
| Diamond seeds in a crafting grid | 41.760 / 50.880 / 57.664 | 41.392 / 48.656 / 55.456 |

### First-use latency investigation

On Marrow 0.3.22, four two-client runs of the cleanup build (control, probe, probe, control) repeated each diamond and wrong-essence batch immediately. With no prior tag query, the first 32 diamond matches took 453 and 324 µs. Inserting a single typed tag read just before that batch took 386 and 384 µs and left the batch at 48 µs both times. This moves the cost, not a net speedup. The host's `svc_data_tag_entries` synchronizes the vanilla MTAG snapshot on first access. No artificial warmup was added.

Across 736 wrong-essence batches the median was 11.36 µs, p99 12.14 µs and maximum 25.10 µs. Six exceeded 18 µs, split between the first and repeated batches. Their paired calls were under 12 µs and all results agreed. The spikes did not reproduce consistently, and the timings do not identify their cause. These are 32-call batches, not server ticks.

The [0.3.25 retest](https://github.com/MarrowMC/marrow/issues/4015) reproduced the first-read cost. On [Marrow f9fd9eceb](https://github.com/MarrowMC/marrow/commit/f9fd9ecebbf1cda15d84dbb2fde575c7d401565a), the host publishes binary tag data and the mod reads the resolved server snapshot. In two runs with no direct read, the first diamond batches took 12.176 and 12.544 µs (previously 355.905 and 448.417 µs). In the other two runs the first direct reads took 2.224 and 3.264 µs (previously 304.016 and 437.825 µs). These timings exclude snapshot publication and reload.

### Resolved item tags and seed matching

Same host, world seed `8155336503287626474`, two clients, four fresh processes per version. The runs used control / direct read / direct read / control order, sampling every fourth tick from 36 through 400. Each cell is **median / p95 / observed maximum in µs per 32 calls**, 368 batches per workload per version. All batch counts and result IDs agreed. The earlier measurements are from the 0.3.25 release check, not interleaved with this run. The comparison includes both host and mod changes, not just the API.

| Scenario | 0.3.25 + mod v0.0.3 | f9fd9eceb + development mod |
|---|---:|---:|
| Stone seeds | 3.680 / 4.480 / 122.496 | 2.976 / 3.520 / 4.576 |
| Diamond seeds | 52.080 / 64.017 / 448.417 | 11.585 / 12.960 / 114.065 |
| Unknown material | 55.744 / 67.008 / 461.937 | 17.008 / 17.664 / 430.930 |
| Wrong essence | 10.848 / 11.376 / 67.552 | 5.056 / 5.232 / 13.488 |
| Absorption I | 0.912 / 1.120 / 59.840 | 0.768 / 1.008 / 1.152 |
| Diamond grid | 41.696 / 44.240 / 242.961 | 8.048 / 8.752 / 20.288 |

The initial API-only port made wrong-essence misses slower (median 11.936 µs). The final matcher records a bit per occupied item hash and skips impossible seed materials or tiers before scanning the ring. A collision still requires exact checks in original order. The 430.930 µs unknown-material outlier occurred at sample 40, not on first use. Its cause is unknown. None of these figures bounds whole-tick time.

### Datapack build versus `2045267`

The first override implementation made exact matches slower. Checking a nonempty center's exact item hash before calling the general matcher removed that regression. Final default-pack retest, before / after / after / before: 184 batches per version per case, **median / p95 / maximum in µs per 32 calls**. Every count and result ID agreed. The grid median rose by 0.448 µs and the unknown-material maximum by 0.272 µs per batch; this is not a claim of uniformly lower latency.

| Scenario | Before | After |
|---|---:|---:|
| Stone seeds | 3.920 / 4.288 / 13.984 | 3.616 / 3.968 / 4.736 |
| Diamond seeds | 52.272 / 62.176 / 424.688 | 51.328 / 54.944 / 421.392 |
| Unknown material, valid essence | 55.504 / 56.352 / 68.912 | 55.456 / 56.096 / 69.184 |
| Diamond with the wrong essence | 11.344 / 11.760 / 28.624 | 11.168 / 11.488 / 11.616 |
| Absorption I augment | 0.912 / 1.024 / 1.168 | 0.800 / 0.944 / 1.152 |
| Diamond seeds in a crafting grid | 41.536 / 42.400 / 55.088 | 41.984 / 42.560 / 52.848 |

Snapshot building is separate from these timings. A diagnostic server with a replacement tag and a custom palette spent 9.428 ms building its initial snapshot, then 2.177, 3.834 and 2.113 ms on disable, re-enable and reload. Unchanged revisions do not rescan files. These four observations are not an upper bound for larger packs.

## World generation comparison

- On seed `0x6D6172726F77`, compare saved Nether blocks by **coordinate and material** (Soulstone or Soulium Ore). Reference: NeoForge 26.1.2.71, MA 9.0.12 and Cucumber 9.0.7. The reference client crashed in OpenAL on exit after confirming all dimensions were saved. Comparisons use the persisted region files, not a clean Java exit. The port targets Minecraft 26.4.1, not a byte-identical world save.
- The five vanilla Nether biomes have no other raw-generation feature before Soulstone in this standalone setup. `src/worldgen/worldgen_random.blood` uses block coordinates and the world seed for Java's decoration seed, then `src/worldgen/worldgen.blood` runs all four placements on that stream. The host's one-off seed still drives explicit single-vein placement. A different feature order from third-party packs is out of scope.
- Controlled input: uniform netherrack, no carvers or other biome features. Force-load four separated chunks (23, −17), (−33, 12), (45, 38), (−24, −41). All 2,575 + 2,375 + 2,896 + 3,120 placements matched with no extras. The Blood tests also pin the seed, ordered draws and trigonometric lookup to values from the Minecraft 26.1.2 classes.
- **Not an identical layout guarantee:** when force-loading adjacent chunks X/Z −2 through 1 on uniform terrain, 40,300 of 42,550 Java placements matched (42,844 in the port). On ordinary terrain the match was 13,556 of 15,178 (15,327 in the port), versus 3,160 before the fix. Repeating Java alone matched 13,956 of its original 15,178; repeating the port matched 13,587 of 15,327. Neighboring veins can compete for the same netherrack, and every successful replacement advances the stream. The tests do not attribute every difference to scheduling. The live worldgen scenario checks two contrasting reference cells before removing any deposits.

## Server and client responsibilities

- The logical server owns vanilla player slots, XP, drops, crops, machine contents and progression in both integrated and dedicated play. A machine is shared by position. It does not have a separate inventory for each viewer.
- `src/menus/menus.blood` stores a per-player cursor, session number and guarded view of the 36 player slots. The server validates each action against the current menu, applies inventory changes through the host and returns carried items on close or disconnect. Clients render snapshots; a late click from an old session cannot change a newly opened menu.
- `src/network/display_sync.blood` sends public render state only for tracked chunks. World generation runs on the server: `data/mysticalagriculture/marrow_worldgen/biome_modifiers.json` binds the three features to biome tags and config keys. Reopen the world after changing generation flags; existing terrain is not rewritten.

## Where parity rules live

[Architecture](ARCHITECTURE.md) · [Crop and farming integrations](docs/CROP_ADDONS.md)

The files share the `mysticalagriculture` namespace. Start with the owner of a decision rather than adding another branch to an SDK callback.

| Change | Start here | Invariant to verify |
|---|---|---|
| Tick or session lifecycle | `src/runtime/hooks.blood`, `src/model/world.blood` | Recover components and pending drops, validate actions, tick loaded nodes and accelerators, then synchronize viewers. |
| Fuel, processing or automation | `src/machines/machine_rules.blood`, `src/machines/machines.blood`, `src/machines/processing.blood`, `src/machines/ports.blood` | Refuel before work. Keep host replies and the save notification local to a single `ProcessingTick`. Reprocessor recipes follow catalog order, not alphabetical order. Harvest and spawn rules live in `src/machines/harvester.blood` and `src/machines/spawner.blood`. |
| Container interaction | `src/menus/menus.blood`, `src/menus/menu_clicks.blood`, `src/menus/inventory.blood`, `src/menus/quick_move.blood` | Stage the cursor and node until slot writes succeed. `src/machines/slots.blood` owns capacity and merging. Enchanter preview and collection must use the same plan. |
| Saves and recovery | `src/storage/persistence.blood`, `src/storage/save_codec.blood`, `src/storage/metadata.blood`, `src/storage/drops.blood` | A corrupt blob blocks writes. Normal saves and shutdown can backfill missing components only from tables written during this session. |
| Datapack reloads | `src/compat/datapacks.blood`, `src/compat/vessel_colors.blood` | Server ticks publish crop rules, farming adapters, resolved block tags and the vessel palette together. `src/recipes/recipes.blood` reads server-resolved item tags directly. |
| Transport and display | `src/network/network.blood`, `src/protocol/client_actions.blood`, `src/protocol/menu_wire.blood`, `src/network/display_sync.blood` | The transport supplies the player. A session serial guards actions. Only public display slots go to other viewers. |
| Growth, harvest or crafting | `src/crops/growth.blood`, `src/crops/cultivation.blood`, `src/crops/watering.blood`, `src/equipment/area_harvest.blood`, `src/recipes/recipes.blood`, `src/recipes/altar_recipes.blood`, `src/recipes/crafting.blood` | Keep ordered seed grids distinct from unordered altar matching. `src/altars/altars.blood` resolves remainders before consuming inputs. Optional outputs must exist. |
| Player, gear or loot | `src/runtime/block_events.blood`, `src/equipment/item_actions.blood`, `src/equipment/player_effects.blood`, `src/equipment/augment_effects.blood`, `src/equipment/mob_drops.blood` | Server state owns drops and effects. Preserve the component formats in `src/items/components.blood`. |
| Screens and settings | `src/client/client.blood`, `src/client/gui.blood`, `src/client/render.blood`, `src/client/tooltips.blood`, `src/session/settings.blood`, `src/config/item_defaults.blood` | Render snapshots, not authoritative inventory. Keep persisted keys and wire layout in `src/config/config.blood`. |

## 1. Blocks (210 total: 74 with block items + 136 crops)

| ID | Surface | Count | Status | Notes |
| --- | --- | --- | --- | --- |
| `BLK-01` | Essence/shard/soulium storage blocks (`*_block`) | 8 | `done` | Exact hardness `4.0`, blast `6.0` (`imperium` `5.0`), pickaxe required, `26.4.1` loot tables |
| `BLK-02` | Ingot storage blocks (`*_ingot_block`) | 8 | `done` | Hardness `5.0`, blast `6.0`, metal sound, pickaxe required |
| `BLK-03` | Gemstone storage blocks (`*_gemstone_block`) | 8 | `done` | Hardness `5.0`, blast `6.0`, metal sound, pickaxe required |
| `BLK-04` | Infused Farmland (`inferium`..`awakened_supremium`) mechanics & item tint | 6 | `done` | `moisture=0..7`, `15/16` shape, hydration (`4` horiz / `0..1` up / rain), no trample, never reverts to dirt, essence RMB convert/swap, `#minecraft:supports_crops` / `grows_crops`, item-form `minecraft:constant` tint |
| `BLK-05` | Infused Farmland in-world `BlockColors` tint (`tintindex: 0`) | 6 | `done` | Declarative `set_block_tint(..., BLOCK_TINT_CONSTANT, 0xFFRRGGBB)` with exact 6 upstream tier RGBs (`0x748E00`, `0x008C23`, `0xB74900`, `0x007FDB`, `0xC40000`, `0xC47200`); dry and moist verified live |
| `BLK-06` | Growth Accelerators (`inferium`..`awakened_supremium`, range `9..54`) on MA crops | 6 | `done` | Rolls a new ±10% delay on placement and after a pulse; truncates seconds before conversion to ticks. Scans y+2 through y+range+2 for the first eligible plant. |
| `BLK-07` | Growth Accelerators ticking vanilla / other-mod `BonemealableBlock`s | 6 | `done` | Checks `BLOCK_META_BONEMEALABLE` and calls `WorldWrite.random_tick_block`; verified live on vanilla `wheat` with `random_tick_speed=0` |
| `BLK-08` | Ores (`prosperity`, `deepslate_prosperity`, `inferium`, `deepslate_inferium`, `soulium`) | 5 | `done` | Fortune/Silk Touch `26.4.1` loot tables + XP orb drops (`2..5`, `3..7` soulium) on non-silk break |
| `BLK-09` | Soulstone family (6 full + 4 slabs + 3 stairs + 2 walls) | 15 | `done` | `BLOCK_BASE_SLAB` (double-slab drops 2), `BLOCK_BASE_STAIRS`, `BLOCK_BASE_WALL` |
| `BLK-10` | `soul_glass` & `witherproof_glass` base + skylight + translucent | 2 | `done` | `RENDER_TRANSLUCENT`, `MBLX_PROPAGATES_SKYLIGHT`, `MBLX_FULL_SHADE_BRIGHTNESS`, silk-touch loot for `soul_glass` |
| `BLK-11` | `soul_glass` & `witherproof_glass` adjacent-face culling (`skipRendering`) | 2 | `done` | `MBLX_SKIP_SAME_NEIGHBOR` culls shared interior faces between adjacent same-block glass; verified live on 2-deep walls |
| `BLK-12` | `witherproof_block`, `witherproof_bricks`, `witherproof_glass` | 3 | `done` | Hardness `20/20/18`, blast `2000`, `BLK_EXPLOSION_IMMUNE`, `#minecraft:wither_immune`, `#minecraft:dragon_immune`; verified live against direct TNT and charged blue `wither_skull` blasts |
| `BLK-13` | `machine_frame` | 1 | `done` | Hardness `1.5`, blast `6.0`, pickaxe required |
| `BLK-14` | `infusion_altar` + `infusion_pedestal` (multiblock, 100t, redstone/Wand, particles) | 2 | `done` | Eight pedestal offsets and atomic remainders. An unloaded participant aborts crafting without consuming ingredients; a fully unloaded center pauses. See `tests/native/altar_tests.blood`. |
| `BLK-15` | `awakening_altar` + `awakening_pedestal` + `essence_vessel` (cap 40) | 3 | `done` | Four pedestals and four vessels in any of the eight positions. Checks all participating chunks before consumption and charges the actual vessel positions. Fill colors follow the server datapack. |
| `BLK-16` | Altar ghost pedestal/vessel translucent `BlockState` preview | 2 | `done` | `Gpu.world_block_draw` at 50% alpha (`0xFFFFFF80`, `WORLD_BLOCK_AUTO_LIGHT`) for empty Infusion (8 pedestals) and Awakening (4 cardinal pedestals + 4 diagonal vessels) offsets; skips occupied blocks |
| `BLK-17` | `tinkering_table` (`facing`, GUI, 1-2 augment + 4 element slots, 3D flat item) | 1 | `done` | Zero-dupe mirror slots (break drops slot 0 with `MCP1` augments, never slots 1/2); fail-closed on component-intern failure |
| `BLK-18` | `enchanter` (`facing`, GUI, 512-cap slots 0..1, 3D flat item, 43 recipes) | 1 | `done` | Atomic output take. Accepts stacked books, consumes one per result and recalculates each shift-click craft. See the [Enchanter differences](#enchanter-differences). |
| `BLK-19` | `furnace`, `seed_reprocessor`, `soul_extractor`, `harvester`, `soulium_spawner`, `ore_infuser` | 6 | `done` | Recipe-aware shift-click, six upgrade tiers, sided items and FE. The spawner counts live class members, checks the finalized mob’s actual bounding box, retries with that same mob and discards it on failure. Tests cover blocked placement without essence loss and the inclusive draw at (−3, +4). |
| `BLK-20` | `furnace` arbitrary modded/datapack smelting + all 6 machines modded `COOKING_FUEL` | 6 | `done` | Live cooking times and results, including metadata and fuel remainders. A powered furnace or reprocessor pauses on nonempty invalid input and resets on empty input. |
| `BLK-21` | `harvester` harvesting arbitrary vanilla/other-mod crops into internal slots | 1 | `done` | Harvests all 136 MA crops plus any mature `PLANT_CROP` via `WorldWrite.roll_block_loot`, keeping 1 seed to replant (`replant_state_id`) and routing outputs into slots `1..15` (verified live on vanilla `wheat`) |
| `BLK-22` | `soulium_spawner` spinning miniature 3D mob inside cage | 1 | `done` | Weighted spawning via `spawn_entity_nbt` plus `Gpu.world_entity_draw` (`WORLD_ENTITY_FLAG_SPAWNER_FIT`, 2s multi-entity cycling, `1000 deg/s` running / `500 deg/s` idle); verified live with spinning `cow` and real spawn |
| `BLK-23` | Resource & mob crops (`inferium_crop` + 135 `*_crop`, `age=0..7`) | 136 | `done` | 77 enabled without a named integration (53 core and 24 common); 59 mod-gated. Material-based recipes require a matching item tag. Secondary drops count essence soil and effective soil independently. Growth reads moisture below the crop and crowding at crop height in a single 3×2×3 snapshot. |
| `BLK-24` | `rightclickharvest` / `WorldRead.block_plant_info` `PLANT_CROP` interop | 136 | `done` | All 136 `*_crop` blocks declare `BLK_CROP`; verified live in `rightclickharvest` co-load E2E (`31/31`, `diamond_crop[age=7]` -> `age=0` + `diamond_essence` drop) |

## 2. Items (593 total: 74 block items + 85 base + 108 gear + 135 essences + 136 seeds + 55 augments)

| ID | Surface | Count | Status | Notes |
| --- | --- | --- | --- | --- |
| `ITM-01` | Block items | 74 | `done` | All 74 paired; 6 farmlands tinted with `minecraft:constant` |
| `ITM-02` | Essences, prosperity shard, ingots, nuggets, gemstones | 31 | `done` | Tiers 1..5 essences convert/swap farmland on RMB (25% old essence refund on swap) |
| `ITM-03` | Seed bases (2), dusts (3), agglomeratios (12), blanks (3), `upgrade_base` (1) | 21 | `done` | Includes `cognizant_dust`, `soul_dust`, `soulium_dust` |
| `ITM-04` | Soulium Daggers (`basic`, `passive`, `hostile`, `creative`) | 4 | `done` | `1.0` / `1.5` / `1.5` / infinite souls, `soul_siphoner` `+10%/lvl`, partial-jar-first siphoning |
| `ITM-05` | `infusion_crystal` (1000 uses, configurable) & `master_infusion_crystal` (infinite) | 2 | `done` | Hidden bar, `MCP1` uses + desaturated `custom_model_data` tint, breaks on final use, `ITEM_GLINT` and self `craft_remainder` on `master_infusion_crystal`; verified live in Crafting Table |
| `ITM-06` | `fertilized_essence` & `mystical_fertilizer` (+ `.Dispense`) | 2 | `done` | MA crops (`+2..5` / instant `7`) and vanilla/cross-mod `WorldWrite.apply_bonemeal_ex` (`BONEMEAL_GROW_TREE`, `BONEMEAL_ALLOW_MARROW`); verified live growing `oak_sapling` -> `oak_log` and `wheat[age=0]` -> `age=7` in one use |
| `ITM-07` | `experience_droplet` & `experience_capsule` (max 1200 XP) | 2 | `done` | Deposit, withdrawal, orb absorption and fill display. As in Java, progress below 5% selects the previous level’s cost. Live checks at level 10: +1 deposits 25 and leaves level 9 + 1; +2 deposits 2 and leaves level 10 + 0. |
| `ITM-08` | `soul_jar` (23 `MobSoulType`s, fixed-point milli-souls) | 1 | `done` | `custom_model_data` `0..9` fill + mob RGB tint (live-verified `Armadillo (4/6)` and `Blaze (10/10)`), `soul_jar_empty` recipe |
| `ITM-09` | `wand` | 1 | `done` | Activates Infusion and Awakening Altars on RMB |
| `ITM-10` | `watering_can` + 6 essence watering cans (`3x3`..`13x13`, `25%`..`50%`) | 7 | `done` | Fill from water source (`RAYCAST_FLUID_SOURCE_ONLY`), sneak-RMB auto-water in either hand + `MITD` dynamic foil, hydrates farmland, splash particles, grows MA crops and vanilla/other-mod plants via `WorldWrite.random_tick_block` |
| `ITM-11` | Machine upgrades (`inferium`..`awakened_supremium`) | 6 | `done` | Exact `MachineUpgradeTier` speed/fuel/capacity/range multipliers; GUI slot + sneak-RMB install |
| `ITM-12` | Vanilla-material & essence sickles and scythes | 26 | `done` | 14 vanilla + 12 essence. Sickle area uses the dedicated block tag and queued player breaks; scythes harvest and replant crops. |
| `ITM-13` | Essence swords, pickaxes, staffs | 18 | `done` | Exact `MysticalAgricultureToolMaterials` stats, harvest tier 4, repair tags (`staff` is `Not Yet Implemented` upstream) |
| `ITM-14` | Essence axes, shovels, hoes `DataComponents.BLOCK_TRANSFORMER` | 18 | `done` | Explicit `MIT2` `block_transformer_id` (`minecraft:axe`, `minecraft:shovel`, `minecraft:hoe`); verified live on log strip, copper scrape, campfire douse, grass pathing, coarse dirt, and dirt tilling (plus Tilling/Pathing AOE augments) |
| `ITM-15` | Essence bows (6) & crossbows (6) | 12 | `done` | `MIT2` v2 `ITEM_BASE_BOW` / `ITEM_BASE_CROSSBOW` (`MIT2_FLAG_ALLOW_FIREWORKS`) with exact `(draw_speed_mult, bonus_damage)` `(1.1,1.0)..(2.1,4.0)`; verified live (`crit:1b, damage:6.0d` after 12t draw; crossbow charged in 15t) |
| `ITM-16` | Essence spears (6) | 6 | `done` | Exact `26.4.1` `Item.Properties.spear(1.05, 1.075, 0.5, 3.0, 10.0, 6.5, 5.1, 10.0, 4.6)` components (`kinetic_weapon`, `piercing_weapon`, `attack_range`, `minimum_attack_charge`, `attack_animation`, `use_effects`, `damage_type`, `weapon`) and `-3.047619` attack speed via `item_set_default_components_snbt`; verified live |
| `ITM-17` | Essence shears (6) & fishing rods (6) | 12 | `done` | `MIT2` v2 `ITEM_BASE_SHEARS` and `ITEM_BASE_FISHING_ROD`; verified live carving pumpkin, shearing sheep, harvesting `oak_leaves`, and keeping `fishing_bobber` active with cast model and line |
| `ITM-18` | Essence armor (6 tiers x 4 pieces) + Awakened Supremium set bonus | 24 | `done` | Four-piece Awakened set: once per 20 game ticks, sample an 11×11×11 cube around the supporting position with a 50% per-cell skip and crop checks. |
| `ITM-19` | `DataComponents.UNBREAKABLE` (Supremium+ tools tooltip & `unbreakableSupremiumArmor` config) | 1 | `done` | Attached via `item_set_default_components_snbt` to all 24 Supremium/Awakened Supremium tools and config-gated on all 8 armor pieces (applies to newly created/reloaded stacks; see `MarrowMC/marrow#886`); verified live |
| `ITM-20` | Crop essences (135) & seeds (136) | 271 | `done` | Seeds paired with `*_crop` via `MITX.block_id`, `USE_ITEM_DESC_PREFIX`, compostable `30%` |
| `ITM-21` | Augment items (all 55, 26 classes) + 2-layer tints | 55 | `done` | Exact HSB-saturated `minecraft:constant` tints in `items/*_augment.json` |
| `ITM-22` | Creative tab (`mysticalagriculture:creative_tab`) base items | 1 | `done` | Linked by `id_hash` to `inferium_essence`, title `itemGroup.mysticalagriculture` |
| `ITM-23` | Creative tab 23 pre-filled `soul_jar` variant stacks | 23 | `done` | `Ui.creative_tab_set_stacks` with `component_intern_client` + `component_intern_snbt_client`; matches upstream `MobSoulType.isEnabled()` (20 vanilla shown standalone + 3 `thermal`-gated: `blizz`, `blitz`, `basalz`); verified live in Creative search and tab |

## 3. Augments (55 items across 26 classes) & Handlers

| ID | Surface | Status | Notes |
| --- | --- | --- | --- |
| `AUG-01` | `Flight` (chestplate, tier 5) | `done` | `WorldWrite.player_set_move` `MOVE_ALLOW_FLIGHT` / `MOVE_UPDATE_FLIGHT`; verified live (`mayfly:1b` on equip, `mayfly:0b` on removal, preserves Creative/Spectator) |
| `AUG-02` | `No Fall Damage` (boots, tier 3) | `done` | `MOVE_NO_FALL_DAMAGE` + `HOOK_COMBAT_DAMAGE` `COMBAT_FLAG_IS_FALL` cancel |
| `AUG-03` | `Step Assist`, `Health Boost I-V`, `Strength I-III`, `Speed I-III` | `done` | Step pauses while sneaking. Removing Health Boost preserves unrelated hearts. Speed uses `.InputWrite` to add a yaw-relative impulse from mapped movement actions, not a fixed speed multiplier. |
| `AUG-04` | `Absorption I-V`, `Luck I-III`, `Night Vision`, `Water Breathing`, `Jump Boost I-III`, `Fire Resistance`, `Haste I-III`, `Slow Falling` | `done` | Absorption stores its last application in persistent player entity data. Its strict 9,600-tick cooldown includes rejected attempts. Slow Falling lasts one tick and is not renewed while sneaking. |
| `AUG-05` | 8 Resistance augments (`Nausea`, `Blindness`, `Weakness`, `Slowness`, `Poison`, `Mining Fatigue`, `Hunger`, `Wither`) | `done` | `WorldWrite.player_effect(..., 0, ...)` clears live vanilla and modded effects; all 8 verified live against `/effect give` with a positive control |
| `AUG-06` | `Mining AOE I-IV`, `Attack AOE I-III`, `Tilling AOE I-IV`, `Pathing AOE I-IV` + `Ctrl+Arrow` offset | `done` | Crouch to till or path. Coarse and rooted dirt till to dirt; rooted dirt drops hanging roots. Mining checks tools on origin and targets and skips neighboring block entities. Offsets rotate with facing and face. Sweeps respect alliance and cooldown. A bounded retry replaces the 32-entity cutoff; tests cover 40 stacked and 200 distributed mobs with no duplicate hits. The SDK returns at most 4,096 records. |
| `AUG-07` | `TinkerableHandler.onItemBreak` augment refund on vanilla durability break | `done` | Handles `EV_FLAG_ITEM_BROKEN` on `HOOK_ITEM_ACTION` (plus mod-initiated `damage_player_item` breaks without double-refund); verified live breaking a `2799/2800` `prudentium_pickaxe` with `mining_aoe_i_augment` |
| `HND-01` | `MobDropHandler` (inferium 20%, Wither/Dragon essence + `Mystical Enlightenment` Cognizant Dust) | `done` | Respects `mob_drops` and all five toggles. Vanilla membership checked against both client hierarchies. Slimes and magma cubes retain 26.1 ineligibility despite the 26.4 class change. Unknown modded types are presumed eligible; the host exposes no Java superclass. |
| `HND-02` | `MobSoulHandler` (23 soul types, 30 entity mappings, `Soul Siphoner`) | `done` | Exact fixed-point milli-souls, partial jars filled first |
| `HND-03` | `ExperienceCapsuleHandler` (`HOOK_XP_ORB`) | `done` | Offhand first, then slots `0..35`, partial orb update or despawn + pickup sound |

## 4. Recipes, Data, Worldgen, GUIs, Config, & Locales

| ID | Surface | Count | Status | Notes |
| --- | --- | --- | --- | --- |
| `RCP-01` | Vanilla crafting/smelting/stonecutting/smithing recipes | 412 | `done` | Normalized to `26.4.1`; 0 unknown item refs, 0 parse errors |
| `RCP-02` | Custom crafting: 94 shaped, 7 tilling, jar emptying, seed crafting and optional essence conversion | 104 | `done` | One conversion dispatch handles 28 tag results, 84 mod-specific essence recipes and the Botania flower agglomeratio. These are not 113 standalone JSON entries. |
| `RCP-03` | Infusion (57 static + 135 dynamic seed) & Awakening (19) | 211 | `done` | Includes `passive`/`hostile_soulium_dagger` filled soul jar ingredients & `experience` full capsule |
| `RCP-04` | Enchanter (43), Reprocessor (136), Soul Extraction (39), Soulium Spawner (22), Ore Infusion (39) | 279 | `done` | Ore outputs: 18 vanilla, 3 direct mod blocks and 18 live item tags. Reprocessing follows crop enablement. Three Thermal soul extraction recipes require Thermal. |
| `RCP-05` | `Enchanter` arbitrary third-party enchantment/item compatibility check | 43 | `done` | Uses live `WorldRead.enchantment_check` and preserves existing enchantments via `item_enchantments_for` + `Data.registry_ids("minecraft:enchantment")` (fails closed if unresolvable); verified live adding `Sharpness I` onto `Unbreaking II` and rejecting `Smite` |
| `DAT-01` | Enchantments (`mystical_enlightenment`, `soul_siphoner`) | 2 | `done` | `MCNT` + `data/mysticalagriculture/enchantment/*.json` + tags |
| `DAT-02` | Loot tables (`26.4.1` schema) | 210 | `done` | 73 migrated + `soul_glass` silk-touch + 4 double-slab `count: 2` + 136 crop base tables + `HOOK_LOOT_MODIFY` bonus |
| `DAT-03` | Tags (`minecraft`, `c`, `mysticalagriculture`) | 171 | `done` | Includes the standalone sickle block tag; `include_c_tags: true` produces 349 common tags in the 0.3.22 fuse (`mtag=768`). |
| `DAT-04` | Worldgen (`prosperity_ore`, `inferium_ore`, `soulstone` + `soulium_ore`) | 3 | `done` | Native Overworld ores. For natural Nether Soulstone the port replays the standalone 26.1 decoration stream, including interleaved origin, shape and material rolls. All 10,966 placements matched in four isolated reference chunks. See the [world generation comparison](#world-generation-comparison) for limits. |
| `GUI-01` | 8 native container screens + crosshair altar preview + config screen | 10 | `done` | Server-owned per-player menus, isolated cursors, session-numbered clicks and component-aware snapshots. Two clients verified shared furnace access. Shift-click merges before filling; Enchanter results and tinkerables return to the hotbar from the right. Spawner hover shows the current mob and its weighted odds. |
| `GUI-02` | Tooltips (`HOOK_ITEM_TOOLTIP` + in-GUI `extra_lines`) | 1 | `done` | Runtime tooltip keys with English fallback, including crop, gear, machine, capsule and soul-jar details. |
| `CFG-01` | All 19 `ModConfigs` options + `/mysticalagriculture` command + `OPEN_CONFIG` | 19 | `done` | Save, command, GUI and wire share integer limits. Server changes broadcast to connected clients. Permission level 2 required to change server settings. |
| `LOC-01` | Localizations (15 upstream locales, dynamic names synthesized) | 15 | `done` | 18,410 `mloc2` entries. All 15 locales cover the literal UI keys, 55 augment names, 5 soul groups, 6 tier names, 136 crop names and all English item/block name keys. Live checks exercised equipped augment names, filled Fish Soul Jars and config screens in every locale. See `src/client/menu_text.blood` for CJK label rendering. |
| `SEC-01` | Persistence (`MAS1` v2 + `MAPD` v2, reads v1), `NetC2s` validation, conservation invariants | 1 | `done` | Fail-closed truncation/corruption, embedded canonical `MCP1` component tables re-interned across reloads, checksummed `MAS1`/`MAPD` v2 blobs, cancellable break rollback, atomic slot-write-first transfers (`v0.0.1` baseline: `103,000` `marrow fuzz` steps, `0` violations, `0` traps) |
| `EXT-01` | Patchouli guidebook (`guide_book`, `patchouli_books/`) | - | `n/a` | Optional external mod |
| `EXT-02` | CraftTweaker scripts (`compat/crafttweaker/`) | - | `n/a` | Optional external mod |
| `EXT-03` | Jade / TOP / JEI plugin adapters | - | `n/a` | Optional external mods (Marrow `MRCP2` covers crafting recipes; custom JEI categories can be added via `MarrowMC/jei` interop) |
