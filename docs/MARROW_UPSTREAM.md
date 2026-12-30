# Marrow upstream follow-ups

These issues were reproduced on Marrow 0.3.22 and 0.3.25. All three fixes landed upstream for 0.3.26. We retested on [Marrow f9fd9eceb](https://github.com/MarrowMC/marrow/commit/f9fd9ecebbf1cda15d84dbb2fde575c7d401565a), SDK schema `0x1E4AAC4972966FD2`, with the CLI, native runtime and Java agent built from that revision. The source still identifies itself as 0.3.25. Tests ran on Minecraft 26.4.1, Blood 0.0.26, Temurin 25, Linux ARM64. Diagnostic probes stay outside the mod.

## Synthetic item use

[Marrow #4013](https://github.com/MarrowMC/marrow/issues/4013) closed by [#4020](https://github.com/MarrowMC/marrow/pull/4020). Automation callers must use `synthetic_player_act_later` and collect the result with `synthetic_player_act_take`. The synchronous call is still non-reentrant.

**Old behavior:** An automation mod can place a block but cannot activate a filled watering can through the same synthetic actor. The watering config and cooldown never run.

**Reproduce the synchronous limitation on a disposable world:**

1. Enable `fakePlayerWatering`. From a server tick, call `WorldWrite.synthetic_player_act` with `SYNTH_ACT_USE_ON_BLOCK`, a filled inactive `mysticalagriculture:watering_can`, and a loaded, interactable block. Count entries to `on_item_action` before any mod checks. Repeat more than ten ticks apart.
2. As a control, use a cobblestone stack with `SYNTH_FLAG_BLOCK_ITEM_ONLY` on a free face in the same area.
3. In our run, all four can uses returned `PASS`, with zero item-hook entries. Placement returned `CONSUMED` and placed a block. The server logged `HOOK_REENTRY_SKIPPED` for `HOOK_ITEM_ACTION`.

**Deferred retest:** We disabled random ticks and reset farmland to moisture 0 before each use. Four requests delivered four synthetic item events; every result retained the can. With watering disabled the block stayed dry. With watering enabled, uses at ticks 380, 383 and 390 returned CONSUMED, PASS and CONSUMED, leaving moisture 7, 0 and 7. The mod uses the host marker, not missing player vitals, to recognize automation.

[SDK contract](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/sdk/services_v2.blood#L9838-L9844) · [useItemOn dispatch](https://github.com/MarrowMC/marrow/blob/v0.3.25/host/src/mc264/java/com/marrow/mc264/Mc264FakePlayer.java#L588-L605) · [guard](https://github.com/MarrowMC/marrow/blob/v0.3.25/host/src/main/java/com/marrow/hostcore/HostCoreRuntime.java#L9509-L9521)

[Local watering tests](../tests/native/cultivation_tests.blood) inject a delivered event. They cannot prove the host delivers one.

## Recipe consumers need resolved tags, not a union

[Marrow #4014](https://github.com/MarrowMC/marrow/issues/4014) closed by [#4017](https://github.com/MarrowMC/marrow/pull/4017). Recipe inputs and outputs now use `Data.resolved_tag_entries` on the server.

**Impact:** A datapack can remove a recipe ingredient in vanilla while Marrow's typed lookup still accepts it. The [0.3.25 SDK contract](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/sdk/services_v2.blood#L10682-L10697) explicitly merges tables; the new operation leaves that contract intact.

1. Mount the mod with its conventional tags. Enable a higher-priority server pack with `data/c/tags/item/gems/diamond.json` containing `{"replace":true,"values":["minecraft:apple"]}`.
2. Put a diamond and an apple in separate chest slots. Compare `execute if items block <x> <y> <z> container.0 #c:gems/diamond` and the same check on slot 1 with `Data.tag_entries(TAG_KIND_ITEM, hash("c:gems/diamond"), ...)`.
3. Vanilla matched only apple; the typed query returned both. Disable the pack and both report only diamond. Re-enable and reload to reproduce.

**Resolved retest:** The server query and altar both matched vanilla through enable, disable, re-enable and reload. Empty and unavailable replies do not fall back to the union. The local tag-file parser and per-revision override table have been removed. [Recipe regressions](../tests/native/altar_recipe_tests.blood) cover input and output selection, including resolved-only members beyond the first page.

## First typed tag read: performance investigation

[Marrow #4015](https://github.com/MarrowMC/marrow/issues/4015) closed by [#4016](https://github.com/MarrowMC/marrow/pull/4016). The host publishes a binary MTAG snapshot instead of decoding the hex table on first use.

On Marrow 0.3.22 with fresh two-client servers, time 32 diamond seed lookups, then repeat immediately. In alternate runs time one direct typed diamond-tag read first. The initial batch took 324–453 µs without the read and about 48 µs with it, but the read itself took 384–386 µs. Moving that work is not a net improvement.

On 0.3.25 the first unprimed batches took 356 and 448 µs. A direct typed read took 304 and 438 µs, leaving the first batches at 50 and 54 µs. The 364 subsequent primary batches had a 52.065 µs median and 63.312 µs p95. All batches matched the same item and count. [Marrow #4015](https://github.com/MarrowMC/marrow/issues/4015) includes the probe and reproduction steps.

[Follow-up measurements](../PARITY.md#first-use-latency-investigation) compare first reads separately from later recipe batches. They do not measure the cost of publishing the snapshot.

## Already tracked or not attributed

- [Marrow #886](https://github.com/MarrowMC/marrow/issues/886) (closed): default component updates do not retroactively change existing stacks. See the [armor config note](../README.md#notes-on-optional-external-mods--config).
- [World generation differences](../PARITY.md#world-generation-comparison) and intermittent wrong-essence timing spikes are not proven Marrow defects. Repeated runs of the Java reference also differed on adjacent terrain.
