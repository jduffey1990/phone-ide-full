The router guard sends signed-out users to `/login?redirect=<where they were going>`.
After login the app goes to `redirect`, and anyone can craft that link.

Write `safeRedirect(target)`: return the target when it stays inside this app, else `"/"`.

```js
safeRedirect("/orders?page=2")         // "/orders?page=2"
safeRedirect("https://evil.example")   // "/"
safeRedirect(undefined)                // "/"
```
