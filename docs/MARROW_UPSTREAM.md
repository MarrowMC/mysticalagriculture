# Marrow integration notes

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
