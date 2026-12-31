# <img src="pack_icon.png" align="right" width="128" alt="NewLand Resource Pack logo">NewLand Resource Pack [![Build](https://github.com/newlandpe/newland-rp/actions/workflows/build.yml/badge.svg)](https://github.com/newlandpe/newland-rp/actions/workflows/build.yml)

A Minecraft Bedrock Edition resource pack for the **NewLand** server network (`v0.4.0`). It provides pixel-art rank badges, HUD icons, chat emojis, UI icons, and custom UI overrides.

- **Format version:** `2`
- **Version:** `0.4.0`
- **Minimum engine version:** `1.16.100`
- **Header UUID:** `046657ce-9023-43c6-ad54-c594107b9674`
- **Module UUID:** `d211c341-2bc4-4294-a499-b6a9fa2fb997`

## Rank Badges (`font/glyph_E8.png`, `U+E800`–`U+E811`)

Prefix rank glyphs with `§f` (or `&f` in chat formatting plugins like PureChat) so Bedrock Edition does not tint the pixel-art colors.

| Codepoint | Rank | Badge |
| --- | --- | --- |
| `U+E800` | `Player` | <img src="docs/ranks/U+E800.png" alt="Player badge" height="14"> |
| `U+E801` | `Grass` | <img src="docs/ranks/U+E801.png" alt="Grass badge" height="14"> |
| `U+E802` | `Flower` | <img src="docs/ranks/U+E802.png" alt="Flower badge" height="14"> |
| `U+E803` | `Berry` | <img src="docs/ranks/U+E803.png" alt="Berry badge" height="14"> |
| `U+E804` | `Jam` | <img src="docs/ranks/U+E804.png" alt="Jam badge" height="14"> |
| `U+E805` | `Bee` | <img src="docs/ranks/U+E805.png" alt="Bee badge" height="14"> |
| `U+E806` | `Nectar` | <img src="docs/ranks/U+E806.png" alt="Nectar badge" height="14"> |
| `U+E807` | `Honey` | <img src="docs/ranks/U+E807.png" alt="Honey badge" height="14"> |
| `U+E808` | `Wax` | <img src="docs/ranks/U+E808.png" alt="Wax badge" height="14"> |
| `U+E809` | `Flour` | <img src="docs/ranks/U+E809.png" alt="Flour badge" height="14"> |
| `U+E80A` | `Cake` | <img src="docs/ranks/U+E80A.png" alt="Cake badge" height="14"> |
| `U+E80B` | `Pie` | <img src="docs/ranks/U+E80B.png" alt="Pie badge" height="14"> |
| `U+E80C` | `YouTuber` | <img src="docs/ranks/U+E80C.png" alt="YouTuber badge" height="14"> |
| `U+E80D` | `Moderator` | <img src="docs/ranks/U+E80D.png" alt="Moderator badge" height="14"> |
| `U+E80E` | `Helper` | <img src="docs/ranks/U+E80E.png" alt="Helper badge" height="14"> |
| `U+E80F` | `Developer` | <img src="docs/ranks/U+E80F.png" alt="Developer badge" height="14"> |
| `U+E810` | `Builder` | <img src="docs/ranks/U+E810.png" alt="Builder badge" height="14"> |
| `U+E811` | `Owner` | <img src="docs/ranks/U+E811.png" alt="Owner badge" height="14"> |

## HUD Icons & Chat Emojis (`font/glyph_E1.png`, `U+E100`–`U+E17F`)

- **HUD & utility icons (`U+E100`–`U+E10E`):** includes `U+E102` (coin), `U+E103` (player), `U+E107` (star), `U+E10C` (heart), and other gameplay icons.
- **Chat emojis (`U+E150`–`U+E17F`):** 48 custom chat reaction emojis and emotes.

## UI Overrides

- `ui/chat_screen.json` — keeps the chat screen open when the player takes damage (`close_on_player_hurt: false`).
- `ui/hud_screen.json` — restores vanilla `hud.hud_content` and adjusts the actionbar tip offset (`hud_tip_text`).
- `ui/scoreboards.json` & `ui/newland/scoreboard.json` — replaces the sidebar scoreboard with a right-aligned panel that slides in, with an animated NewLand logo and hidden scores (registered in `ui/_ui_defs.json`).
- `textures/ui/newland/*` — scoreboard background (nine-slice) and the 60-frame logo animation strip.
- `ui/server_form.json` — custom styling and panel layout for `long_form` and `custom_form` dialogs.
- `textures/ui/hive/hive_scoreboard_entry.png` & `.json` — nine-slice scoreboard entry background texture.
- `textures/ui/purpleBorder.png` & `textures/ui/title.png` — UI border and custom server title logo textures.

## Installation

### PocketMine-MP / Axolotl-PM

1. Place `newland-rp.zip` (or `newland-rp.mcpack` renamed to `.zip`) into `resource_packs/`.
2. Update `resource_packs/resource_packs.yml`:
   ```yaml
   force_resources: true
   resource_stack:
     - newland-rp.zip
   ```
3. Restart the server.

### WaterdogPE

1. Place `newland-rp.zip` into `packs/`.
2. Enable forced server packs in `config.yml`:
   ```yaml
   enable_packs: true
   force_server_packs: true
   ```
3. Restart WaterdogPE.

## Building Locally

Validate and build reproducible packages (`build/newland-rp.mcpack`, `build/newland-rp.zip`, and `build/SHA256SUMS.txt`):

```bash
python3 scripts/validate.py
python3 scripts/build.py
```

By default, `scripts/build.py` sorts entries deterministically, normalizes permissions, and pins archive timestamps to `1980-01-01 00:00:00 UTC` so rebuilds produce identical SHA-256 digests across machines. Set `SOURCE_DATE_EPOCH` if you want a custom deterministic timestamp:

```bash
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) python3 scripts/build.py
```

## Third-Party Credits

- `ui/chat_screen.json`, `ui/hud_screen.json`, and `textures/ui/hive/*` — originally copyrighted by **Hive Games Limited**.
- `ui/server_form.json` — modified by **@tlgm2308** (original UI code by **Mojang / Microsoft**).

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). Please note that this is a custom license. See the [LICENSE](LICENSE) file for details.
