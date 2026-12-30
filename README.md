# NewLand Resource Pack

[![Build](https://github.com/newlandpe/newland-rp/actions/workflows/build.yml/badge.svg)](https://github.com/newlandpe/newland-rp/actions/workflows/build.yml)

A Minecraft Bedrock Edition resource pack (`Fyennyi Survival`, `v0.2.0`) for the **NewLand** server network. It provides pixel-art rank badges, HUD icons, chat emojis, UI icons, and custom UI overrides.

- **Format version:** `2`
- **Version:** `0.2.0`
- **Minimum engine version:** `1.16.100`
- **Header UUID:** `046657ce-9023-43c6-ad54-c594107b9674`
- **Module UUID:** `d211c341-2bc4-4294-a499-b6a9fa2fb997`

## Rank Badges (`font/glyph_E8.png`, `U+E800`–`U+E812`)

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
| `U+E80D` | `YouTuber+` | <img src="docs/ranks/U+E80D.png" alt="YouTuber+ badge" height="14"> |
| `U+E80E` | `Moderator` | <img src="docs/ranks/U+E80E.png" alt="Moderator badge" height="14"> |
| `U+E80F` | `Helper` | <img src="docs/ranks/U+E80F.png" alt="Helper badge" height="14"> |
| `U+E810` | `Developer` | <img src="docs/ranks/U+E810.png" alt="Developer badge" height="14"> |
| `U+E811` | `Builder` | <img src="docs/ranks/U+E811.png" alt="Builder badge" height="14"> |
| `U+E812` | `Owner` | <img src="docs/ranks/U+E812.png" alt="Owner badge" height="14"> |

## HUD Icons & Chat Emojis (`font/glyph_E1.png`, `U+E100`–`U+E17F`)

- **HUD & utility icons (`U+E100`–`U+E10E`):** includes `U+E102` (coin), `U+E103` (player), `U+E107` (star), `U+E10C` (heart), and other gameplay icons.
- **Chat emojis (`U+E150`–`U+E17F`):** 48 custom chat reaction emojis and emotes.

## UI Icons (`font/glyph_E2.png`, `U+E200`–`U+E26E`)

111 white 16×16 icons. Use the glyph in text, or `textures/newland/icons/<name>` as a form button image.

<details>
<summary>All icons</summary>

| Codepoint | Name |
| --- | --- |
| `U+E200` | `apple` |
| `U+E201` | `axe` |
| `U+E202` | `back` |
| `U+E203` | `bank` |
| `U+E204` | `bell` |
| `U+E205` | `sneaker` |
| `U+E206` | `bow` |
| `U+E207` | `brick` |
| `U+E208` | `cancel` |
| `U+E209` | `cart` |
| `U+E20A` | `chart` |
| `U+E20B` | `chat` |
| `U+E20C` | `chat_add` |
| `U+E20D` | `chat_no` |
| `U+E20E` | `chat_ok` |
| `U+E20F` | `chat_remove` |
| `U+E210` | `clock` |
| `U+E211` | `coin` |
| `U+E212` | `coin_add` |
| `U+E213` | `coin_no` |
| `U+E214` | `coin_ok` |
| `U+E215` | `coin_remove` |
| `U+E216` | `compass` |
| `U+E217` | `confirm` |
| `U+E218` | `crown` |
| `U+E219` | `down` |
| `U+E21A` | `edit` |
| `U+E21B` | `exit` |
| `U+E21C` | `eye` |
| `U+E21D` | `fish` |
| `U+E21E` | `flag` |
| `U+E21F` | `flag_add` |
| `U+E220` | `flag_no` |
| `U+E221` | `flag_ok` |
| `U+E222` | `flag_remove` |
| `U+E223` | `forward` |
| `U+E224` | `gem` |
| `U+E225` | `gift` |
| `U+E226` | `globe` |
| `U+E227` | `hammer` |
| `U+E228` | `heart` |
| `U+E229` | `home` |
| `U+E22A` | `home_add` |
| `U+E22B` | `home_no` |
| `U+E22C` | `home_ok` |
| `U+E22D` | `home_remove` |
| `U+E22E` | `info` |
| `U+E22F` | `key` |
| `U+E230` | `key_add` |
| `U+E231` | `key_no` |
| `U+E232` | `key_ok` |
| `U+E233` | `key_remove` |
| `U+E234` | `lock` |
| `U+E235` | `mail` |
| `U+E236` | `mail_add` |
| `U+E237` | `mail_no` |
| `U+E238` | `mail_ok` |
| `U+E239` | `mail_remove` |
| `U+E23A` | `menu` |
| `U+E23B` | `minus` |
| `U+E23C` | `pause` |
| `U+E23D` | `pickaxe` |
| `U+E23E` | `pin` |
| `U+E23F` | `pin_add` |
| `U+E240` | `pin_no` |
| `U+E241` | `pin_ok` |
| `U+E242` | `pin_remove` |
| `U+E243` | `play` |
| `U+E244` | `plus` |
| `U+E245` | `portal` |
| `U+E246` | `portal_add` |
| `U+E247` | `portal_no` |
| `U+E248` | `portal_ok` |
| `U+E249` | `portal_remove` |
| `U+E24A` | `potion` |
| `U+E24B` | `power` |
| `U+E24C` | `question` |
| `U+E24D` | `refresh` |
| `U+E24E` | `search` |
| `U+E24F` | `server` |
| `U+E250` | `server_add` |
| `U+E251` | `server_no` |
| `U+E252` | `server_ok` |
| `U+E253` | `server_remove` |
| `U+E254` | `settings` |
| `U+E255` | `shield` |
| `U+E256` | `shield_add` |
| `U+E257` | `shield_no` |
| `U+E258` | `shield_ok` |
| `U+E259` | `shield_remove` |
| `U+E25A` | `shovel` |
| `U+E25B` | `skull` |
| `U+E25C` | `star` |
| `U+E25D` | `stop` |
| `U+E25E` | `sword` |
| `U+E25F` | `trash` |
| `U+E260` | `trophy` |
| `U+E261` | `unlock` |
| `U+E262` | `up` |
| `U+E263` | `user` |
| `U+E264` | `user_add` |
| `U+E265` | `user_no` |
| `U+E266` | `user_ok` |
| `U+E267` | `user_remove` |
| `U+E268` | `users` |
| `U+E269` | `users_add` |
| `U+E26A` | `users_no` |
| `U+E26B` | `users_ok` |
| `U+E26C` | `users_remove` |
| `U+E26D` | `warning` |
| `U+E26E` | `wheat` |

</details>

## Server Logo (`font/glyph_E3.png`, `U+E300`–`U+E301`)

The NewLand wordmark, split into two glyphs. Write them together (`U+E300U+E301`), prefixed with `§f` to keep the original colors.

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
