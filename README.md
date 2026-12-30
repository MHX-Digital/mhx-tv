<div align="center">

<img src="docs/assets/icon-512.png" width="96" alt="">

# MHX TV

**A one-screen home for an LG TV that a trader actually wants to look at.**

The time, your four apps, live BRL quotes and the weather, all on a single calm screen.<br>
No ads, no scrolling, no root. Built on webOS with Claude Code.

[What you get](#what-you-get) · [Live quotes](#live-quotes) · [Install](#install) · [Lessons](LESSONS.md) · [Credits](#credits)

<img src=".github/mhx-tv-home.jpg" width="880" alt="MHX TV on an LG 65QNED70BSA: a big clock on the left, Netflix, YouTube, Prime Video and Disney+ on the right, seven quote cards in reais and the hourly weather for Manaus with rain chances">

<sub>The real screen of an LG 65QNED70BSA (webOS 11.2), captured over the network.</sub>

<br>

[![Check](https://github.com/MHX-Digital/mhx-tv/actions/workflows/check.yml/badge.svg)](https://github.com/MHX-Digital/mhx-tv/actions/workflows/check.yml)&nbsp;![webOS 11](https://img.shields.io/badge/webOS-11.2-a50034?style=flat-square)&nbsp;![No root](https://img.shields.io/badge/root-not%20needed-2ea44f?style=flat-square)&nbsp;![ES5](https://img.shields.io/badge/JavaScript-ES5-f7df1e?style=flat-square)&nbsp;![Live](https://img.shields.io/badge/quotes-live%20WebSocket-0a84ff?style=flat-square)&nbsp;![MIT](https://img.shields.io/badge/license-MIT-lightgrey?style=flat-square)

</div>

## What you get

- **One screen, nothing to scroll.** A large clock and the date on the left, Netflix, YouTube, Prime Video and Disney+
  on the right, the settings gear in the corner. Below, seven quotes and the weather. The remote only ever lands on
  the four apps and the gear.
- **Markets at a glance.** IBOV, DXY, USD, USDT, BTC, ETH and SOL, every money value in **R$**, each with its 24h
  change in green or red.
- **Live, not "five minutes ago".** BTC, ETH, SOL and USDT tick on screen as the market moves (see
  [Live quotes](#live-quotes)).
- **Weather that answers "do I need an umbrella?"** The temperature, the sky, UV, the next six hours and the chance
  of rain for each of them, with sunrise and sunset.
- **It stays awake.** While the board is on screen the TV does not drift into its screensaver. Open Netflix and the
  TV behaves exactly as before.
- **Calm by design.** One short entrance when the app opens, then stillness: numbers never animate for show, and
  focus moves with a quick 180 ms lift. Motion follows [emilkowalski/skills](https://github.com/emilkowalski/skills).
- **Safe.** No root, nothing of LG's removed. Uninstalling the app brings everything back.

## Live quotes

| Quote | Source | How fresh |
|---|---|---|
| BTC, USDT | Binance public WebSocket, BRL pairs | Every second the price moves |
| ETH, SOL | Binance WebSocket, `XUSDT x USDTBRL` | Every second (the direct BRL pairs trade about once a minute) |
| USD, DXY | [AwesomeAPI](https://docs.awesomeapi.com.br), DXY computed from its six-currency basket | Every 30 s |
| IBOV | Yahoo Finance, through the app's own service on the TV | Every 60 s (B3's free feed runs about 15 min late) |

No API keys, no accounts. The screen repaints only the numbers, at most once a second, so the TV's chip stays cool.

## Install

You need the TV and a computer on the same network, Python 3, and the TV in
[Developer Mode](https://webostv.developer.lge.com/develop/getting-started/developer-mode-app).

```bash
# 1. Build the app (no LG SDK needed)
python webos/build.py

# 2. Install it. The first time, type the Key Server passphrase shown on the TV.
python webos/install.py <TV IP>

# 3. Updating? Bump webos/appinfo.json "version", then:
python webos/install.py <TV IP> --uninstall && python webos/install.py <TV IP>
```

Your city, the shelf and the flags live in `config.properties` (git-ignored). The one-screen board is
`one_screen=true`.

Developer Mode lasts about 40 days. `webos/renew.py` extends it, and a weekly Windows scheduled task keeps it alive.

### Handy tools

| Command | What it does |
|---|---|
| `python webos/build.py --preview` | Builds into `out/webos/` to open in a browser and screenshot before touching the TV |
| `python webos/ssap.py <IP> fg` | Which app is on screen |
| `python webos/ssap.py <IP> toast "Hi"` | A notification on the TV |
| `python webos/ssap.py <IP> launch <app id>` | Open an app (`close` closes it) |
| `ssap://tv/executeOneShot` | A JPEG of the real screen (how the picture above was taken) |

## What we learned

Every bug, its real cause and the lesson to carry into the next TV app are in **[LESSONS.md](LESSONS.md)**: what this
TV allows without root, why a reinstall can keep running old code, why `isNaN(null)` blanked the whole board, how to
keep a webOS TV awake, and how to make thin markets feel live.

## Credits

MHX TV is a fork of two open projects, both MIT:

- **[simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv)**: the base. The ES5 home screen, the
  LG packager and installer, the on-TV service, the weather and the navigation model. Its README covers Google TV,
  Android TV and Samsung, which this fork does not change.
- **[danielthejoker18/FreeMyTvWebOS](https://github.com/danielthejoker18/FreeMyTvWebOS)**: webOS reference, kept in
  `third_party/`.

Weather by [Open-Meteo](https://open-meteo.com). Quotes by [Binance](https://www.binance.com),
[AwesomeAPI](https://docs.awesomeapi.com.br) and Yahoo Finance. Made by [MHX Digital](https://github.com/MHX-Digital).

## Community

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) ·
[Support](SUPPORT.md) · [Governance](GOVERNANCE.md) · [Changelog](CHANGELOG.md) · [Notices](NOTICE.md)

## License

[MIT](LICENSE). The original notices stay in `LICENSE` and `third_party/freemytv-webos-daniel/LICENSE`.
