Django compiles each route once: every `<int:year>` becomes a named group using that converter's `regex`, and the route must match the entire remaining path.
On a match it calls the converter's `to_python` on each captured string, so `year` arrives in the view as `2026`, an `int`.
Leave the conversion out and the view gets `"2026"`: `year > 2000` raises `TypeError`, and `Article.objects.filter(year=year)` hides the bug by casting for you, until the day it does not.

The whole-path rule matters as much.
`re.match` anchors only at the start, so `articles/<slug:slug>/` would accept `articles/hello/comments/` and hand `hello` to the wrong view.
The converter also works in reverse: `reverse("archive", kwargs={"year": 2026})` runs `to_url` and checks the result against the same regex.

Rule of thumb: let the URL layer parse and type path segments, and write a custom converter (`regex`, `to_python`, `to_url`) for anything richer, like a date.
