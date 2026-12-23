On the first render, the template's render effect reads `todos` and, through the proxy, its length and indexes.
That subscribes the render to the first, empty array's proxy.

`todos = reactive(...)` is a plain JavaScript assignment to a local variable.
No proxy sees it, the old array never changes, so nothing tells the component to re-render.
The new data shows up only if something unrelated triggers a render later, which makes the bug look intermittent.

A `ref` keeps one box for the life of the component.
`todos.value = data` goes through the ref's setter, which triggers everything that read `.value`, and the template unwraps the ref for you.
With `reactive`, the equivalent is to mutate the same proxy: `todos.splice(0, todos.length, ...data)`.

Rule of thumb: use `ref` for anything you will replace wholesale, which is most data that comes from an API.
