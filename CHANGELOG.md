# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [2.0.10] - 2026-12-30

### Added
- Ready-to-install `.ipk` in the release (`webos/build.py --mhx`), with no personal settings.
- Navigation demo in the README.
- Open-source governance: security, privacy, contribution, conduct, support and governance documents.
- CodeQL and check workflows with pinned actions (disabled until hosted runners are available), Dependabot, and
  `tools/ci-local.sh`.

### Fixed
- The web checks broken by the fork (load-time dependencies in `data.js` and `service.js`).

### Removed
- The inherited website publishing workflow.

## [2.0.9] - 2026-12-07

### Fixed
- BRL quotes show `R$` whatever the TV region.

## [2.0.8] - 2026-12-07

### Changed
- ETH and SOL follow their USDT pairs; USD and USDT show four decimals, ETH shows cents.

## [2.0.7] - 2026-12-07

### Added
- Live crypto prices over Binance's public WebSocket.

### Fixed
- TV resting inside the app: muted media loop.

## [2.0.6] - 2026-12-07

### Changed
- Design polish of the one-screen board.

### Fixed
- Blank board after restart caused by cached empty prices.

## [2.0.5] - 2026-12-07

### Fixed
- Screensaver hold in one-screen mode; settings tooltip behind the apps.

## [2.0.4] - 2026-12-07

### Added
- One-screen board.

## [2.0.3] - 2026-12-07

### Fixed
- Quote cards stopping at three.

## [2.0.2] - 2026-12-07

### Added
- All seven quotes, USDT instead of USDC, rain probability.

## [2.0.0] - 2026-12-07

### Added
- Fork of Free My TV: four-app shelf, BRL quotes, `webos/ssap.py`, debloat guide.

### Removed
- HDMI inputs, extra shelf apps.

[Unreleased]: https://github.com/MHX-Digital/mhx-tv/compare/v2.0.10...main
[2.0.10]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.10
[2.0.9]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.9
[2.0.8]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.8
[2.0.7]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.7
[2.0.6]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.6
[2.0.5]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.5
[2.0.4]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.4
[2.0.3]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.3
[2.0.2]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.2
[2.0.0]: https://github.com/MHX-Digital/mhx-tv/releases/tag/v2.0.0
