`provide` stores the value in this component's `provides` object, whose prototype is its parent's `provides`.
`inject` is a prototype lookup up that chain, and it returns the exact value that was provided.
Neither step adds reactivity.

`theme.value` is the string `"dark"` at the moment `provide` runs, so the descendant gets a string forever.
Passing the ref itself hands down the box; the descendant's template reads `.value` through it, tracks it, and re-renders when the shell toggles.

`readonly(theme)` wraps the ref in a proxy that rejects writes, with a warning in development, so a descendant cannot set `theme.value` and bypass `toggleTheme`.
The `Symbol` key cannot collide with another library's key, and it is exported from a plain `<script>` block because `<script setup>` cannot export.

Rule of thumb: provide refs and functions, never `.value`; make the ref read-only when the provider owns the changes.
