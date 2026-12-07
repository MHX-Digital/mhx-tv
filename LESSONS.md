# MHX TV: what we built and what we learned

A custom home screen for an LG 65QNED70BSA (webOS 11.2, Brazil), built in December 2026 as a fork of two open
projects. This file is the project's memory: where the code came from, what the TV allows, every bug we hit with its
root cause, and the habits that would have saved time. Read it before starting any other TV app (a LexNotify app
for webOS or Tizen, for example).

## Origins

| Project | License | What we took |
|---|---|---|
| [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv) | MIT | The base: the ES5 web app (`web/`), the LG packager and installer (`webos/build.py`, `webos/install.py`, `webos/renew.py`), the on-TV Node service, i18n, weather, the shelf and the navigation model. |
| [danielthejoker18/FreeMyTvWebOS](https://github.com/danielthejoker18/FreeMyTvWebOS) | MIT | Reference only (`third_party/freemytv-webos-daniel/`): webOS-specific ideas compared against the base. |

Both licenses stay in the tree (`LICENSE`, `third_party/freemytv-webos-daniel/LICENSE`).

## What the MHX fork adds

- **One-screen board** (`one_screen=true`): big clock on the left, four apps on the right (Netflix, YouTube, Prime
  Video, Disney+), the settings gear in the corner, seven quote cards and the weather below. No drawer, no scroll.
  Only the four apps and the gear take focus; quotes and weather are read-only.
- **Seven quotes**: IBOV, DXY, USD/BRL, USDT/BRL, BTC/BRL, ETH/BRL, SOL/BRL, all keyless:
  - Binance 24h ticker (BTC, ETH, SOL, USDT against BRL).
  - AwesomeAPI (`economia.awesomeapi.com.br`): USD/BRL, and the six currencies for DXY.
  - DXY computed locally: `50.14348112 * USDJPY^0.136 * USDCAD^0.091 * USDSEK^0.042 * USDCHF^0.036 / (EURUSD^0.576 * GBPUSD^0.119)`.
  - Yahoo Finance `^BVSP` for IBOV, through the TV's own Node service (Yahoo sends no CORS header).
- **Weather with rain probability**: Open-Meteo hourly `precipitation_probability`, the peak on the card
  ("Chuva 94%") and the chance under each forecast hour.
- **No rest inside the app**: in one-screen mode the app never starts its own screensaver and always holds the TV's.
- **Network control client** (`webos/ssap.py`): pairing, toast, launch, close, screen off, read settings.
- **Developer Mode renewal**: Windows Task Scheduler task `MHTV-DevModeRenew`, weekly (Sunday 12:00), running
  `webos/renew.py`. Developer Mode lasts about 40 days; if it lapses the TV deletes developer apps.
- **Manual debloat guide**: `docs/debloat-manual-65QNED70BSA.md` (Live Plus, ad and tracking agreements, Quick
  Start+), since the API cannot write those settings on this firmware.
- **Design polish** following [emilkowalski/skills](https://github.com/emilkowalski/skills) (see Design below).

## What this TV allows (verified, not assumed)

| Capability | Result on 65QNED70BSA, webOS 11.2 |
|---|---|
| Root | Not viable. No public exploit for this firmware; the risk (brick, warranty, update lock) was rejected. |
| Developer Mode SSH | `prisoner@<ip>:9922`, sandboxed: no sudo, `luna-send` blocked. Key server on port 9991 gives the key once, with the on-screen passphrase. |
| SSAP / ThinQ API (`wss://<ip>:3001`) | Pairs with an on-screen prompt and returns a client key. Control works (launch, close, toast, screen off, volume). **Settings write is denied.** Reads work. |
| `listLaunchPoints` from a Developer Mode app | Denied on webOS 6+. The app asks its own Node service, which speaks SSAP from `file://`. |
| Page origin | Each app page has its own origin, so the remote API answers "invalid origin" to the page; the service connects instead. |
| "Last watched" artwork for the background | Not readable without root. Not offered. |
| Screen capture | `ssap://tv/executeOneShot` works from a paired client and returns a JPEG URL. |
| Cross-origin fetch from the page | Only to hosts that send CORS headers (Binance, AwesomeAPI, Open-Meteo). Everything else goes through the service's allow-listed HTTPS proxy (`webos/service/service.js`, `ALLOWED`). |

## Bugs and lessons

Each entry: what we saw, the real cause, the fix, and the lesson to carry forward.

### 1. Only 3 of the 7 quotes showed
- **Seen**: IBOV, DXY and USD only, across several builds.
- **Cause**: `Data.quoteValue()` referenced a `CURRENCY` global that was never defined. Formatting a BRL quote whose
  price was still `NaN` (the crypto quotes load later) threw, and the throw aborted the render loop at index 3.
- **Fix**: use `Place.currency`.
- **Lesson**: an exception inside a render loop silently truncates the UI, it does not crash visibly. Reproduce in the
  browser preview and test each item's accessors (`quoteValue(3)`) directly instead of guessing.

### 2. Cards never filled in after the prices arrived
- **Cause**: the cards were built once when the drawer opened; `Data.onChange` re-rendered the weather but not them.
- **Fix**: `updateDrawerQuotes()` refreshes the values in place on every data change (no rebuild, focus kept).
- **Lesson**: map every view to the event that must refresh it; "renders once on open" is a bug for live data.

### 3. Blank board (no apps, no quotes) after a restart
- **Cause**: prices are cached in `localStorage`. `JSON.stringify(NaN)` is `null`, and `isNaN(null)` is `false`, so a
  quote that had failed once came back as `null`, reached `fmt()`, threw inside `renderAll`, and nothing after it drew.
- **Fix**: restore coerces any non-number to `NaN` (`num()`), and `fmt()` returns a dash for any non-number.
- **Lesson**: validate types when restoring anything from storage or an API; `isNaN` is not a type check.

### 4. A reinstall did not change what the TV showed
- **Cause**: webOS keeps the running page and its cache; reinstalling the same version reopened the old one.
- **Fix**: bump `webos/appinfo.json` version, close the app over SSAP, `--uninstall`, then install. Uninstalling also
  clears the app's `localStorage`.
- **Lesson**: before debugging a "fix that didn't work", prove the new build is the one running.

### 5. The debug overlay never appeared
- **Cause**: same as 4: the TV was still running an older build.
- **Lesson**: put a version marker where you can see it during development; a missing debug line is evidence too.

### 6. IBOV had no data
- **Cause**: Yahoo Finance sends no CORS header, so the page cannot read it.
- **Fix**: an `http` method in the on-TV Node service: HTTPS GET only, hosts allow-listed by regex, 10 s timeout,
  1 MB cap.
- **Lesson**: on webOS, the app's own service is the escape hatch for CORS and for TV APIs the page cannot reach. Keep
  it narrow (allow-list) so the page cannot make the TV fetch anything.

### 7. The browser preview crashed on start after removing the HDMI inputs
- **Cause**: the non-webOS branch of `TV.inputs()` set `list[2..4].connected` with fixed indices.
- **Fix**: loop over what exists.
- **Lesson**: when removing items from a list, search for fixed indices into it.

### 8. The TV went to rest while the app was open
- **Cause**: the app held the TV's screensaver only when its own screensaver would show (clock mode, or photos). With
  the photo screensaver and no photos it released the TV's.
- **Fix**: in one-screen mode, hold the TV's screensaver always and never start the app's.
- **Lesson**: read the screensaver contract (`holdScreenSaver`) before changing idle behavior.

### 9. "Configurações" appeared behind the apps
- **Cause**: the round button's tooltip was positioned for the original layout.
- **Fix**: hidden in one-screen mode.
- **Lesson**: moving a component means checking its satellites (tooltips, focus rings, shadows).

### 10. Layout requests were misread twice
- **Cause**: building from a verbal description without showing the result first.
- **Fix**: an ASCII mock, then a browser screenshot of the build, before installing.
- **Lesson**: for UI, show before you ship. The preview below makes that cheap.

### 11. The TV still rested inside the app after the screensaver hold
- **Cause**: on webOS 11 the `registerScreenSaverRequest` hold does not keep a Developer Mode app awake.
- **Fix** (2.0.7): a 2 KB black H.264 loop (`web/awake.mp4`), muted, 2 px and nearly transparent (not
  `display:none`), playing while the board is on screen and paused in the background.
- **Lesson**: on a TV, active media playback is the dependable way to keep the screen awake.
- **Status**: installed; needs the owner's check after 15+ minutes idle.

### 12. Quotes felt late, and ETH and SOL barely moved
- **Cause**: prices were polled every 5 minutes. On the live stream, ETHBRL and SOLBRL change about once a
  minute on Binance (thin BRL books), against 16 a minute for BTCBRL and 12 to 42 for the USDT pairs.
- **Fix** (2.0.7, 2.0.8): Binance's public WebSocket (`data-stream.binance.vision`, `@miniTicker`), repainting the
  values only, at most once a second. ETH and SOL in BRL = `XUSDT x USDTBRL`. USD and USDT with four decimals, ETH
  with cents. USD and DXY poll every 30 s (AwesomeAPI has no stream); IBOV every 60 s (B3's free feed is about 15
  minutes late anyway).
- **Lesson**: measure the tick rate per pair before choosing a source; a thin direct pair is worse than a liquid
  cross. Live data needs its own light repaint path, never the full re-render.
- **Verified** on the TV with two `ssap://tv/executeOneShot` captures 4 s apart (it returns a capture URL from
  the TV; the first call can show a connect prompt on the screen).

## Debugging workflow that worked

1. `python webos/build.py --preview` writes the app to `out/webos/`.
2. Open it with agent-browser, **file access first** (the daemon keeps the flags of the first command that starts it;
   without file access the icon masks from `file://` do not load and the gear and weather icons look missing):
   ```bash
   agent-browser --allow-file-access open "file:///<repo>/out/webos/index.html"
   agent-browser set viewport 1920 1080
   agent-browser screenshot out/shot.png
   ```
3. The browser build takes about 10 s before the apps and cards exist (`TV.apps` falls back to sample apps).
4. Inspect state with `agent-browser eval`: `Data.activeCoins()`, `Data.quoteValue(i)`, element counts.
5. Remote keys: the app reads `e.keyCode`, which the `KeyboardEvent` constructor ignores. Define it:
   ```js
   var e = new KeyboardEvent('keydown', {bubbles: true});
   Object.defineProperty(e, 'keyCode', {get: function () { return 40; }});   // 37 left, 38 up, 39 right, 40 down
   document.dispatchEvent(e);
   ```
6. Capture runtime errors with a `window` `error` listener inside `eval`; `agent-browser errors` did not report them.
7. IBOV shows a dash in the browser (it needs the TV's service) and money shows `$` (the browser has no Brazilian
   time zone); both are correct on the TV.

## Design (after emilkowalski/skills)

Applied in `.one` rules in `web/home.css`:
- Only `transform` and `opacity` animate. Old webOS Chromium has no CSS variables, so the curve is inlined:
  `cubic-bezier(0.23, 1, 0.32, 1)` (strong ease-out). No `ease-in`, no `transition: all`, no `scale(0)`.
- Entrance on cold start only (`body.enter`): clock, apps 50 ms apart, quotes 45 ms apart, weather last. The class is
  removed once the board is in, so data refreshes and reopens never animate. Data the user reads never moves for style.
- Focusable tiles fade only during the entrance, so the animation never holds their focus transform.
- Remote focus is frequent, so it is short and contained: 180 ms, scale 1.08 with a 6 px lift, no overshoot.
- Quote cards read like a terminal: small tracked label, 30 px tabular figure, change in color with a triangle.
- Reduced motion falls back to opacity.

## Reuse checklist for the next TV app (LexNotify on webOS, for example)

- Start from `webos/build.py`, `webos/install.py`, `webos/renew.py` and the service pattern; they need no LG SDK.
- Need a host without CORS or a TV API? Add a narrow method to the service, allow-listed.
- Keep the page ES5 and animate only `transform`/`opacity`.
- Bump the version and uninstall before every test install.
- Validate everything restored from `localStorage`.
- Build a `--preview` and screenshot it before touching the TV.
- Schedule `renew.py` on day one, or the TV deletes the app after about 40 days.
- A screenshot of the real TV screen: `ssap://tv/executeOneShot`, then fetch the returned URL (self-signed TLS).
- Live market data: prefer a public WebSocket; check each pair's tick rate first.
- Notifications on the TV: the SSAP toast (`system.notifications/createToast`) works from a paired client.

## Operations

- Install or update: `python webos/build.py` then `python webos/install.py <ip>` (first time needs the passphrase
  typed by the owner in their own terminal; it is never stored).
- The unlocked SSH key lives in `~/.ssh/freemytv_webos_<ip>`; the SSAP client key in `~/.ssh/freemytv_ssap_<ip>.json`.
- `config.properties` holds the city, the shelf and the flags, and is git-ignored.
- Versions: 2.0.0 base, 2.0.3 quote fix, 2.0.4 one-screen board, 2.0.5 no rest and no tooltip, 2.0.6 design polish
  and the cached-null fix.
  2.0.7 media keep-awake and live crypto stream, 2.0.8 ETH and SOL through USDT, four-decimal USDT, 2.0.9 the
  quotes always show R$ (they are priced in reais whatever the TV region).
