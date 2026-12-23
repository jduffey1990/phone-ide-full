Call `fn` until it succeeds, at most `attempts` times in total.

Between tries, wait `100`, then `200`, then `400` ms and so on, using `sleep`. Do not wait after the last try.
If every try fails, reject with the last error.

With `attempts = 3` and `fn` failing twice then succeeding, `sleep` is called with `100` and `200`.
