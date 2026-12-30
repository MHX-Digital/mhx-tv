# Privacy

MHX TV has no accounts, no analytics and no server of its own. The app talks directly from your TV to these
services, which see your IP address and the request:

| Destination | When | What is sent |
| --- | --- | --- |
| Binance (`stream.binance.com`, `data-stream.binance.vision`, `api.binance.*`) | Quotes on | The trading pairs |
| AwesomeAPI (`economia.awesomeapi.com.br`) | Quotes on | The currency pairs |
| Yahoo Finance | Quotes on | The Ibovespa symbol |
| Open-Meteo (`*.open-meteo.com`) | Weather on | Your city's coordinates, or the city name you search |
| TMDB, TVmaze, Trakt, Watchmode, RPDB | Only for the optional upstream features you enable | Titles, and your own key for that service |

**Kept on the TV** (in the app's storage): settings, the city, cached quotes, weather and recommendations, and the
pairing key of the TV's local remote API. Uninstalling the app removes them.

**Kept on your computer:** `config.properties` (git-ignored), the Developer Mode SSH key and the pairing key under
`~/.ssh/`. Delete those files to remove them.

Each service applies its own privacy policy. Questions: contato@mhxdigital.com.
