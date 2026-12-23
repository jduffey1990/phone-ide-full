Return the saved volume, or `50` when nothing was saved.

A saved volume of `0` means the user muted the app, so it has to stay `0`.

- `volume(30)` is `30`
- `volume(0)` is `0`
- `volume(undefined)` is `50`
- `volume(null)` is `50`

One line.
