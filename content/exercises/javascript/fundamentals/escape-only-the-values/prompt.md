`html` is used as a template tag: `` html`<p>${name}</p>` ``.

It returns the finished string with every interpolated value escaped and the literal markup left as written.

With `name = "<b>Tom & Jerry</b>"`, the result is `"<p>&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;</p>"`.

`escape` is provided: it makes the characters that matter in HTML text safe.
