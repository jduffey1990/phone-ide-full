`withDefaults(defaults)` returns a settings object that reads through to `defaults` for anything it has not set itself.

- Setting a key on the settings object must not change `defaults`.
- A default changed later still shows through on settings that never overrode it.
- `Object.keys(settings)` lists only what was set on it directly.
