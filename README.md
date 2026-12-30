<div align="center">

<img src="docs/assets/icon-512.png" width="96" alt="">

# MHX TV

**Turn your LG TV into a calm market board: clock, your apps, live crypto and FX in BRL, and the weather.**

One screen. No ads, no scrolling, no root.

[![Release](https://img.shields.io/github/v/release/MHX-Digital/mhx-tv?style=flat-square)](https://github.com/MHX-Digital/mhx-tv/releases)&nbsp;![webOS](https://img.shields.io/badge/webOS-11.2-a50034?style=flat-square)&nbsp;[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)&nbsp;[![Stars](https://img.shields.io/github/stars/MHX-Digital/mhx-tv?style=flat-square)](https://github.com/MHX-Digital/mhx-tv/stargazers)

[Quick start](#quick-start) · [Features](#features) · [How it works](#how-it-works) · [Lessons](LESSONS.md) · [Security](#security) · [Contributing](CONTRIBUTING.md)

<img src=".github/mhx-tv-home.jpg" width="880" alt="MHX TV on an LG 65QNED70BSA: a big clock on the left, Netflix, YouTube, Prime Video and Disney+ on the right, seven quote cards in reais and the hourly weather for Manaus with rain chances">

<sub>The real screen of an LG 65QNED70BSA (webOS 11.2), captured over the network.</sub>

<img src=".github/mhx-tv-demo.gif" width="880" alt="Moving the focus across the four apps and the settings gear while the quotes update">

<sub>Navigation and live quotes, recorded from the browser preview (app tiles show text there, and IBOV needs the TV).</sub>

</div>

## Quick start

**Ready package:** download `mhx-tv-<version>.ipk` from the
[latest release](https://github.com/MHX-Digital/mhx-tv/releases/latest) and install it with
[webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop) on a TV in Developer Mode. It carries no
personal settings: your TV's time zone picks the city.

**Or build it yourself.** With the TV in [Developer Mode](https://webostv.developer.lge.com/develop/getting-started/developer-mode-app) and on
the same network as your computer (Python 3, no LG SDK):

```bash
git clone https://github.com/MHX-Digital/mhx-tv.git && cd mhx-tv
cp config.example.properties config.properties   # set one_screen=true and your city
python webos/build.py
python webos/install.py <TV IP>                  # type the passphrase shown on the TV
```

## Features

| | |
| --- | --- |
| **One screen** | Clock and date, four apps, seven quotes and the weather. The remote only lands on the apps and the gear. |
| **Markets in R$** | IBOV, DXY, USD, USDT, BTC, ETH and SOL with 24h change. |
| **Live prices** | Crypto ticks over Binance's public WebSocket. No API key. |
| **Rain at a glance** | Six-hour forecast with the chance of rain, UV, sunrise and sunset. |
| **Calm motion** | One short entrance, then stillness. Inspired by [emilkowalski/skills](https://github.com/emilkowalski/skills). |
| **Stays on** | A tiny muted video loop keeps the TV from dropping into its screensaver while the board is open. |
| **Safe** | No root, nothing removed. Uninstall and the TV is as before. |

## How it works

```mermaid
flowchart LR
  subgraph TV[LG webOS TV]
    A[Web app, ES5] -->|luna| S[On-TV Node service]
  end
  A -->|WebSocket| B[Binance]
  A -->|HTTPS| F[AwesomeAPI and Open-Meteo]
  S -->|allow-listed HTTPS| Y[Yahoo Finance]
  PC[Your computer] -->|Developer Mode SSH: install| TV
  PC -->|local control API| TV
```

## Live quotes

| Quote | Source | How fresh |
|---|---|---|
| BTC, USDT | Binance public WebSocket, BRL pairs | Every second the price moves |
| ETH, SOL | Binance WebSocket, `XUSDT x USDTBRL` | Every second (the direct BRL pairs trade about once a minute) |
| USD, DXY | [AwesomeAPI](https://docs.awesomeapi.com.br), DXY computed from its six-currency basket | Every 30 s |
| IBOV | Yahoo Finance, through the app's own service on the TV | Every 60 s (B3's free feed runs about 15 min late) |

No API keys, no accounts. The screen repaints only the numbers, at most once a second, so the TV's chip stays cool.

## Updating and tools

Bump `version` in `webos/appinfo.json`, then reinstall (webOS keeps the old page otherwise):

```bash
python webos/build.py && python webos/install.py <TV IP> --uninstall && python webos/install.py <TV IP>
```

Developer Mode expires in about 40 days; `webos/renew.py` extends it.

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

## Roadmap

- [ ] Confirm on hardware that the TV stays awake through long idle periods
- [ ] Test on more LG models and webOS versions
- [ ] Choose quotes and apps from the settings screen
- [ ] English screenshots and UI walkthrough

Ideas are welcome in [issues](https://github.com/MHX-Digital/mhx-tv/issues).

## Security

Report vulnerabilities [privately](https://github.com/MHX-Digital/mhx-tv/security/advisories/new), never in a public issue. See the
[security policy](SECURITY.md) and [privacy notice](PRIVACY.md). The repository has secret scanning with push protection and
Dependabot alerts enabled.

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
