# Mystical Agriculture

Grow resources from seeds, automate harvests, and turn essence into equipment and upgrades. This is an unofficial Blood port of [BlakeBr0’s Mystical Agriculture](https://github.com/BlakeBr0/MysticalAgriculture) for [Marrow](https://github.com/MarrowMC/marrow). It is not made or endorsed by the upstream authors.

![Mystical Agriculture on standalone Marrow](docs/cover.webp)

## Playing with other mods

- **Playing standalone?** [Follow the seven tiers](docs/PROGRESSION.md) from Inferium to Bloodium with four-to-one essence upgrades and tiered crafting crystals. The automatic Infuser uses a crystal and power to run those upgrades. The dedicated Bloodium Altar unlocks the last tier. Pack authors can replace the [base profile](data/mysticalagriculture/mysticalagriculture/base_progression.json).
- **Starting a pack?** [Export the current defaults](docs/CROP_ADDONS.md#start-from-the-shipped-profile) with `blood run -- --init my_pack` from `.packtools/`. Preview the result before replacing the server selection.
- **Upgrading a pack?** [Select optional crops](docs/CROP_ADDONS.md#select-bundled-integrations) explicitly. Installing another mod or filling a tag no longer activates them.
- **Supplying a material from Blood?** [Use a shared item tag](docs/MATERIALS.md) for both the seed and the essence output. The pack chooses which crops to enable.
- **Two mods supply the same ingot?** Once selected, a crop can use both through a common item tag. [Set a provider order and per-tag exceptions](docs/CROP_ADDONS.md#choose-a-tagged-output). Ambiguous outputs pause instead of silently choosing an item.
- **Already have a plant?** [Add a farming rule](docs/CROP_ADDONS.md#farming-adapter) so harvesters, scythes and fertilizer recognize its growth stages. The supplying mod keeps its loot and random ticks.
- **Want custom machine recipes?** [Define Ore Infuser recipes](docs/CROP_ADDONS.md#ore-infuser-recipes) by crop, base, essence cost and output.
- **Need a new seed?** [Generate a companion](docs/CROP_ADDONS.md#generate-a-companion) from a list of resources. The generator is written in Blood and runs offline.

Use matching builds on clients and servers. The [manifest](marrow.blood) declares the supported game and SDK targets. For gameplay decisions and limitations, see [parity](PARITY.md).

## Configuration

Open the screen from Mod Menu or run `/mysticalagriculture config`. Use `/mysticalagriculture help` for server commands. Reopen the world after changing generation settings; existing terrain is not rewritten. Changes to armor defaults apply to new or reloaded stacks.

Server datapacks can override `data/mysticalagriculture/mysticalagriculture/essence_vessel_colors.json`. Map elemental essence IDs to RGB strings, for example `{"mysticalagriculture:air_essence":"#123456"}`. Omitted elements in a replacement default to white. Use `/reload` to refresh datapack rules and colors.

## Build and verify

Use the Blood toolchain required by your Marrow SDK. Set `MARROW_SDK` to the SDK checkout and `MC` to the game target in the manifest. From the repository root:

```sh
marrow check . --strict-wiring --check-textures --check-animations
marrow test . --sdk "$MARROW_SDK" --db .blood/native
marrow fuse --compile . --sdk "$MARROW_SDK" --db .blood/fuse --mc "$MC" --release --timings -o mysticalagriculture.clot
(cd .packtools && blood test && blood lint)
marrow pack . --sdk "$MARROW_SDK" --db .blood/pack -o dist
```

Keep generated companions and test captures outside the source tree. Run [game scenarios](tests/e2e/) individually with `marrow mc-driver --scenario`. For cross-mod testing, use the [generated Garden companion](tests/addons/garden.json) or the [six-mod pack setup](docs/CROP_ADDONS.md#mixed-pack-setup).

[Architecture and asset pipeline](ARCHITECTURE.md) · [Marrow integration notes](docs/MARROW_UPSTREAM.md) · [License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
