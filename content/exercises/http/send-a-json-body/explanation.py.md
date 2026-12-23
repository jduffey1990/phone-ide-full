`pyodide.http.pyfetch` passes its keyword arguments straight to `fetch` as the options object.
A dict given as `body` crosses into JavaScript as a plain object, and `fetch` sends it as `[object Object]`, the same as in the browser.

`json.dumps(todo)` makes the text, and `headers={"Content-Type": "application/json"}` labels it.
Clients with a `json=` parameter do both steps for you; this one does not have it.
