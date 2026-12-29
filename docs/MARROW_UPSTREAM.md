# Marrow upstream follow-ups

Observed on a dedicated **Marrow 0.3.22** server, Minecraft 26.4.1, Blood 0.0.25, Temurin 25, Linux ARM64. Links below point to the corresponding code checked in **v0.3.25**; that release was not run. Reproduce there before changing the host. These are requests for the host, not instructions to bypass its safeguards.

## Synthetic item use cannot reach a mod's item hook

**Impact:** An automation mod can place a block but cannot activate a filled watering can through the same synthetic actor. The watering config and cooldown never run.

**Reproduce on a disposable world:**

1. Enable `fakePlayerWatering`. From a server tick, call `WorldWrite.synthetic_player_act` with `SYNTH_ACT_USE_ON_BLOCK`, a filled inactive `mysticalagriculture:watering_can`, and a loaded, interactable block. Count entries to `on_item_action` before any mod checks. Repeat more than ten ticks apart.
2. As a control, use a cobblestone stack with `SYNTH_FLAG_BLOCK_ITEM_ONLY` on a free face in the same area.
3. In our run, all four can uses returned `PASS`, with zero item-hook entries. Placement returned `CONSUMED` and placed a block. The server logged `HOOK_REENTRY_SKIPPED` for `HOOK_ITEM_ACTION`.

**Upstream request:** Provide a non-reentrant delivery path for modded item use with explicit synthetic identity, permission checks, and a defined result for cancellation and remainders. Do not remove the re-entry guard. Verify one delivery per accepted action, no double consumption, and no real-player inventory changes. Test with watering enabled and disabled, including the ten-tick cooldown.

[SDK contract](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/sdk/services_v2.blood#L9838-L9844) · [useItemOn dispatch](https://github.com/MarrowMC/marrow/blob/v0.3.25/host/src/mc264/java/com/marrow/mc264/Mc264FakePlayer.java#L588-L605) · [guard](https://github.com/MarrowMC/marrow/blob/v0.3.25/host/src/main/java/com/marrow/hostcore/HostCoreRuntime.java#L9509-L9521)

[Local watering tests](../cultivation_tests.blood) inject a delivered event. They cannot prove the host delivers one.

## Recipe consumers need resolved tags, not a union

**Impact:** A datapack can remove a recipe ingredient in vanilla while Marrow's typed lookup still accepts it. The current [SDK contract](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/sdk/services_v2.blood#L10682-L10697) explicitly merges tables; this is a missing query, not a violation of that contract.

1. Mount the mod with its conventional tags. Enable a higher-priority server pack with `data/c/tags/item/gems/diamond.json` containing `{"replace":true,"values":["minecraft:apple"]}`.
2. Put a diamond and an apple in separate chest slots. Compare `execute if items block <x> <y> <z> container.0 #c:gems/diamond` and the same check on slot 1 with `Data.tag_entries(TAG_KIND_ITEM, hash("c:gems/diamond"), ...)`.
3. Vanilla matched only apple; the typed query returned both. Disable the pack and both report only diamond. Re-enable and reload to reproduce.

**Upstream request:** Expose the server's post-resolution membership by registry kind and revision, distinguishing an empty tag from unavailable data. Preserve the existing union API. Cover additions above a replacement, empty replacements, nested references and reloads during paginated reads.

[Host merge](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/runtime/block_ops_bridge.blood#L1783-L1819) · [Local workaround](../datapacks.blood) · [Recipe regressions](../altar_recipe_tests.blood)

The port filters layered item-tag replacements once per revision. Retire that filter when the host exposes resolved tags and the same input and output tests pass without it.

## First typed tag read: performance investigation

On fresh two-client servers, time 32 diamond seed lookups, then repeat immediately. In alternate runs time one direct typed diamond-tag read first. The initial batch took 324–453 µs without the read and about 48 µs with it, but the read itself took 384–386 µs. Moving that work is not a net improvement.

Instrument [tag lookup](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/runtime/block_ops_bridge.blood#L1883-L1889) and [snapshot synchronization](https://github.com/MarrowMC/marrow/blob/v0.3.25/packages/runtime/world.blood#L452-L483) separately. Compare first use, steady state and reload, including publication cost and unchanged results. The experiment isolates first access, not the cost of each internal step. [Measurements and limits](../PARITY.md#first-use-latency-investigation).

## Already tracked or not attributed

- [Marrow #886](https://github.com/MarrowMC/marrow/issues/886) (closed): default component updates do not retroactively change existing stacks. See the [armor config note](../README.md#notes-on-optional-external-mods--config).
- [World generation differences](../PARITY.md#world-generation-comparison) and intermittent wrong-essence timing spikes are not proven Marrow defects. Repeated runs of the Java reference also differed on adjacent terrain.
