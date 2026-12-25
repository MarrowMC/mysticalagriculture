# Third-Party Notices

This repository is an **unofficial Marrow port** of **Mystical Agriculture**, written from scratch in Blood for standalone Marrow on unmodified vanilla Minecraft 26.4.1. It is not made by, endorsed by, or affiliated with BlakeBr0 or upstream contributors.

## Upstream: Mystical Agriculture

- **Repository:** https://github.com/BlakeBr0/MysticalAgriculture
- **Branch / Version:** `26.1` (`26.1.2-9.0.12`, no upstream git tags)
- **Pinned Commit SHA:** `c1597f2b879291f5e69b5096c972061476af95ff`
- **License:** MIT License (`Copyright (c) 2018 BlakeBr0`), preserved verbatim in `LICENSE-UPSTREAM`
- **License Blob SHA:** `f2fd485628f196a4acf706e3167f91b08de34d5f`
- **Upstream Author:** BlakeBr0
- **Upstream Credits:** Mark719, xun468, Cavemanrockx, and Mystical Agriculture localization contributors

## Included vs. Excluded Upstream Assets

- **Included (MIT):** Block, item, crop flower, essence, seed, gear, and humanoid armor equipment textures (plus `.mcmeta` animations), blockstates, block/item models, equipment definitions, item model definitions (migrated from NeoForge/Cucumber/mod-specific tint and property codecs to vanilla Minecraft 26.4.1 `minecraft:constant`, `minecraft:custom_model_data`, `minecraft:use_duration`, and `minecraft:crossbow/pull`), 15 locale files (with dynamic crop/seed/essence/augment names expanded and one U+2014 dash normalized to `-`), enchantment JSONs, tags, loot tables (migrated to 26.4.1 schema), and recipes (migrated to 26.4.1 and `marrow:custom_crafting`).
- **Excluded:**
  - `assets/mysticalagriculture/textures/gui/` and `textures/jei/` (all 8 container screens and the config screen are rendered natively with Marrow `kit_vanilla` 9-slice bevels so no vanilla-derived GUI sheets are bundled).
  - `assets/mysticalagriculture/patchouli_books/` and `data/mysticalagriculture/patchouli_books/` (optional external Patchouli guidebook).
  - `data/cucumber/`, `data/mysticalagriculture/neoforge/`, `src/test/` (CraftTweaker scripts), and 12 unused template/guidebook `items/*.json` files plus 2 unused template blockstates.
  - All upstream Java source, Gradle files, and binaries (never executed; all mod logic is clean-room Blood).
- **Audio / Fonts:** Upstream contains zero `.ogg`, `.wav`, `.ttf`, or `.otf` files.
