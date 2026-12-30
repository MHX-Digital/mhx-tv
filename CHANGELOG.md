# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Open-source governance: security, privacy, contribution, conduct, support and governance documents.
- CodeQL, Dependabot and pinned CI actions.

### Fixed
- The web checks broken by the fork (load-time dependencies in `data.js` and `service.js`).

### Removed
- The inherited website publishing workflow.

## [2.0.9] - 2026-12-07

First MHX release.

### Added
- One-screen board: clock, four apps, seven quotes and the weather with rain probability.
- Live BTC, ETH, SOL and USDT through Binance's public WebSocket.
- `webos/ssap.py` network control client.

### Fixed
- Quote cards stopping at three, a blank board after restart, and the TV resting inside the app (media loop).
- BRL quotes show `R$` whatever the TV region.

### Removed
- HDMI inputs from the LG build.

[Unreleased]: https://github.com/MHX-Digital/mhx-tv/compare/v2.0.9...main
[2.0.9]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.9
