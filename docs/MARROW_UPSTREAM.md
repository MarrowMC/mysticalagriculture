# Marrow integration notes

## Open: item visibility in registry-based browsers

The server sends the current crop selection to clients on join and reload. Creative search reflects that selection. A registry-based ingredient browser can still show a disabled item: the 26.4.1 host’s `Mc264VanillaCatalog.java` builds its item list from `BuiltInRegistries.ITEM`, skipping air but not items omitted from Creative tabs. Recipe filtering alone cannot hide an ingredient entry.

To reproduce the distinction, leave osmium unselected. Compare Creative search with the exported item catalog for `mysticalagriculture:osmium_seeds`. Then enable a valid osmium binding, reload, and repeat. The registered ID must survive both states. A browser needs a visibility signal that tracks runtime selection separately from registration; removing items from the registry would break saves.

## Open: facing on command-placed machines

In the [Harvester scenario](../tests/e2e/07_harvester_pause.json) on the 26.4.1 preview, a south-facing Harvester created by `/setblock` already had a north-facing node on first interaction. The interaction event reported state ID 141 (north fallback), while `WorldRead.get_block` at the same position reported 39279 (south). IDs are build-specific. The first running-state write turned the block north and the Harvester scanned the wrong field.

The port now takes the orientation from the matching live block on running transitions. Upstream should verify whether placement and interaction events can both supply a fully resolved state ID. Keep the south-facing block assertion and pause/resume checks even if that changes.

## Fusion discovery

[Marrow PR #4069](https://github.com/MarrowMC/marrow/pull/4069) proposes an upstream fix. The mod does not need a patched CLI.

In Marrow’s `cli/cmd_fuse_inspect.blood`, `fuse_cex_scan_mod_dir` keeps looking after finding `register_content` because a higher-priority exporter may still appear. Mods with a config screen also run `fuse_cfg_schema_scan_mod_dir`. The two scans read the same staged sources, even when most files cannot contain either entry point. Do **not** stop at the first registrar: that changes precedence.

Reproduce with a warm `marrow fuse --compile --release --timings --json` on a clean source tree. Compare `stage_workspace` using a fixed CPU, SDK and private build database, and compare the resulting archives byte for byte. Test standalone, with Garden, and with a legacy content exporter.

The proposed CLI skips tokenization in `fuse_cex_scan_source` when neither `_clot` nor `register_` occurs, and in `fuse_cfg_schema_scan_source` when `config_schema` is absent. Positive hits still use the full scanner. Keep the filter in sync with the accepted names. This optimization belongs in Marrow, not in the mod.

## Resolved contracts

Keep these regression cases when changing host calls.

- **Synthetic item use:** [#4013](https://github.com/MarrowMC/marrow/issues/4013), fixed in [#4020](https://github.com/MarrowMC/marrow/pull/4020). Submit `synthetic_player_act_later` and collect the result with `synthetic_player_act_take`. Synchronous calls are not reentrant. Test a watering can with fake-player watering both enabled and disabled.
- **Tag replacement:** [#4014](https://github.com/MarrowMC/marrow/issues/4014), fixed in [#4017](https://github.com/MarrowMC/marrow/pull/4017). Use server-resolved entries, never a union of bundled ingredients. Removing the last member must stop matching. Do not query server tags from a remote client’s world-load callback. See [recipe tests](../tests/native/altar_recipe_tests.blood).
- **First tag read:** [#4015](https://github.com/MarrowMC/marrow/issues/4015), fixed in [#4016](https://github.com/MarrowMC/marrow/pull/4016). The host publishes a binary tag snapshot. Measure first access separately from warm lookups. Do not prewarm unrelated tags during startup.
- **Default components:** [#886](https://github.com/MarrowMC/marrow/issues/886). Changing defaults does not rewrite stacks already in memory. Check new and reloaded armor separately from held equipment.

Keep new reports reproducible: include the affected hook, a minimal fixture and the expected and observed results. Attach build identifiers and captures to the upstream issue.
