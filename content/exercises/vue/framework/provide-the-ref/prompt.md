`AppShell` shares the theme with every component below it.
A button deep in the tree does this:

```js
const { theme, toggleTheme } = inject(ThemeKey)
```

and shows `{{ theme }}`.
After a toggle the shell's class changes, but the button still says "dark".

The line to fix is the `provide` call.
Fix it, and make sure descendants can change the theme only through `toggleTheme`.
