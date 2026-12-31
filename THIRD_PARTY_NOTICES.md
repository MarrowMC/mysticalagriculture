# Third-Party Notices

This repository is an **unofficial Marrow port** of **Mystical Agriculture**, written from scratch in Blood for standalone Marrow on unmodified vanilla Minecraft. It is not made by, endorsed by, or affiliated with BlakeBr0 or upstream contributors.

## Upstream: Mystical Agriculture

- **Repository:** https://github.com/BlakeBr0/MysticalAgriculture
- **Branch / Version:** `26.1` (`26.1.2-9.0.12`, no upstream git tags)
- **Pinned Commit SHA:** `c1597f2b879291f5e69b5096c972061476af95ff`
- **License:** MIT License (`Copyright (c) 2018 BlakeBr0`), preserved verbatim in `LICENSE-UPSTREAM`
- **License Blob SHA:** `f2fd485628f196a4acf706e3167f91b08de34d5f`
- **Upstream Author:** BlakeBr0
- **Upstream Credits:** Mark719, xun468, Cavemanrockx, and Mystical Agriculture localization contributors

The standalone sickle block tag adapts the block list from [Cucumber](https://github.com/BlakeBr0/Cucumber/blob/4f284ff00b08c43fd0c6deb7c7e4785f1277c3ed/src/main/resources/data/cucumber/tags/block/mineable/sickle.json) (MIT, Copyright (c) 2018 BlakeBr0; see `LICENSE-UPSTREAM`).

## Native addon references

- [Mystical Agradditions](https://github.com/BlakeBr0/MysticalAgradditions/tree/f376538) — crops, resources, recipes, localization and adapted artwork. MIT, Copyright (c) 2018 BlakeBr0; see [LICENSE-UPSTREAM](LICENSE-UPSTREAM).
- [Mystical Automation](https://github.com/BlakeBr0/MysticalAutomation/tree/247046c) — Infuser design, recipe and front textures. MIT, Copyright (c) 2025 BlakeBr0; see [LICENSE-AUTOMATION](LICENSE-AUTOMATION).
- [Mystical Agriculture Tiered Crystals](https://github.com/Electrolyte220/MysticalAgricultureTieredCrystals/tree/d3e9cd3) — nested crystal recipes and default use limits. MIT, Copyright (c) 2024 Electrolyte220; see [LICENSE-TIERED-CRYSTALS](LICENSE-TIERED-CRYSTALS). The native items tint the base infusion crystal model.
- [Mystical Customization](https://github.com/BlakeBr0/MysticalCustomization/tree/ff71a46) informed the progression options. The Blood pack format is independent; it does not load the original mod's configuration files.

## Included vs. Excluded Upstream Assets

- **Included (MIT):** Block, item, crop flower, essence, seed, gear, and humanoid armor equipment textures (plus `.mcmeta` animations), blockstates, block/item models, equipment definitions, item model definitions (migrated from NeoForge/Cucumber/mod-specific tint and property codecs to vanilla Minecraft `minecraft:constant`, `minecraft:custom_model_data`, `minecraft:use_duration`, and `minecraft:crossbow/pull`), 15 locale files (with dynamic crop/seed/essence/augment names expanded and one U+2014 dash normalized to `-`), enchantment JSONs, tags, loot tables and recipes (including `marrow:custom_crafting`).
- **Excluded:**
  - `assets/mysticalagriculture/textures/gui/` and `textures/jei/` (all container screens and the config screen are rendered natively with Marrow `kit_vanilla` 9-slice bevels so no vanilla-derived GUI sheets are bundled).
  - `assets/mysticalagriculture/patchouli_books/` and `data/mysticalagriculture/patchouli_books/` (optional external Patchouli guidebook).
  - `data/cucumber/`, `data/mysticalagriculture/neoforge/`, `src/test/` (CraftTweaker scripts), and 12 unused template/guidebook `items/*.json` files plus 2 unused template blockstates.
  - All upstream Java source, Gradle files, and binaries (excluded from the port; the original mod was run separately for reference testing).
- **Audio / Fonts:** Upstream contains zero `.ogg`, `.wav`, `.ttf`, or `.otf` files.

## Menu glyphs

`assets/mysticalagriculture/textures/gui/sprites/menu_glyphs.png` contains 340 rasterized characters from [GNU Unifont 15.1.01](https://unifoundry.com/unifont/), distributed under the [SIL Open Font License 1.1](LICENSE-MENU-GLYPHS). It supplements Marrow’s menu font, not Minecraft’s item tooltips. [Menu text](src/client/menu_text.blood) lists the characters in sheet order (32 cells per row, 16×16 pixels per cell).
