# Gameplay compatibility

The [upstream source](THIRD_PARTY_NOTICES.md) defines the gameplay baseline. These are the decisions that should survive refactors. The [module map](ARCHITECTURE.md) identifies the owners of each rule.

## Inventory and machines

- **Multiplayer:** the server owns inventories, XP, drops, crops and machine progression. A machine is shared by position; each viewer has a separate menu, inventory and cursor. Old-session clicks cannot alter a new menu. Verify shared access, cancellation, disconnect refunds and reconnects on a dedicated server. See [session tests](tests/native/session_tests.blood).
- **Enchanter:** allow compatible enchantments and reject conflicts. An Unbreaking sword can gain Sharpness, but Sharpness and Smite cannot coexist. Charge ingredients by what matched, not by slot. Reversed Bane of Arthropods II inputs of 130 experience essence and 25 spider eyes leave two essence and one eye. See [menu tests](tests/native/menu_tests.blood).
- **Quick move:** route inputs, fuel and upgrades first. All main and hotbar slots participate in fallback transfers. [Machine tests](tests/native/machine_tests.blood) exercise the boundaries.
- **Spawner:** preserve the inclusive position draw and the upstream attempt cutoff. A clear nineteenth candidate can spawn; a clear twentieth candidate cannot and spends no essence. See [spawner tests](tests/native/spawner_tests.blood).
- **Automation:** use live fuel values and remainders. Synthetic watering must use deferred item actions. [Host integration notes](docs/MARROW_UPSTREAM.md) explain why.

## Crops, equipment and terrain

- [Seed infusion and crafting](tests/native/altar_recipe_tests.blood) require four distinct material slots and four tier-essence slots. Preserve physical pedestal order when tags overlap. An empty server tag does not fall back to bundled members.
- [Pack selections](docs/CROP_ADDONS.md#select-bundled-integrations) explicitly activate optional crop recipes. This is an intentional pack-author decision, unlike upstream provider discovery. The [selection tests](tests/native/crop_definition_tests.blood) cover opt-in, removal and interrupted reads.
- [Standalone progression](docs/PROGRESSION.md) deliberately extends the baseline with tiered crafting crystals and Bloodium. An explicit pack replaces the shipped profile. The [endgame scenario](tests/addons/endgame.json) checks Nether Star infusion, crux placement and automatic essence upgrading. This is not a parity claim for entire addon projects.
- [Pack rules](docs/CROP_ADDONS.md) can opt in registered content. They cannot invent IDs, replace built-in crops or change another mod’s recipes. [Pack tests](tests/native/pack_tests.blood) and [provider tests](tests/native/provider_priority_tests.blood) cover precedence, ambiguity and missing providers. [Visibility tests](tests/native/crop_visibility_tests.blood) cover Creative entries and stable registry IDs.
- [Equipment](tests/e2e/05_equipment_720p.json) exercises enchanted books and movement. [Full gameplay](tests/e2e/03_full_parity_720p.json) covers tool actions, augments, machine screens, altar previews and resource drops. [Relaunch](tests/e2e/01_working_slice_720p.json) covers persistence.
- [World generation](tests/e2e/04_worldgen.json) checks natural terrain and controlled feature placement. Feature randomness is deterministic for the same inputs; adjacent chunk generation and other mods can change placement. Do not assume identical terrain across loaders.

## Scope

This port does not bundle Patchouli, CraftTweaker or Jade/TOP/JEI adapters. The upstream essence staff is not implemented. The [Garden fixture](tests/addons/garden.json) demonstrates a generated companion, not compatibility certification for every farming mod.

Before merging changes, run the [build checks](README.md#build-and-verify), the relevant game scenarios and a two-client session for changes to shared state. For performance work compare each affected workload on the same host with equivalent inputs and outputs. Report release-specific timings and screenshots in the pull request, not in this file.
