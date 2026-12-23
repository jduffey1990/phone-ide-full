`createSearch(search, show)` returns `run(query)`, which calls the async `search` and passes its results to `show`.

The user types `v`, then `vue`.
The server answers `vue` quickly and `v` slowly, so the list ends up showing the results for `v`.

Fix `run` so the list only ever shows results for the most recent query.
