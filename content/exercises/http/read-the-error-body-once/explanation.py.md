`pyodide.http.pyfetch` hands back a wrapper around the same response, with the same one-shot body.
`await res.json()` reads the whole body and then calls `json.loads`, so on an HTML page it raises `ValueError` with the body already spent.
The `await res.text()` in the `except` block then raises `OSError: Response body is already used`.

`json.loads` on a string you already hold can fail freely, so read with `text()` and parse yourself.
