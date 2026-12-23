`ticker.start(schedule)` hands a callback to `schedule`, which calls it later, possibly many times.
Every call should add one to `ticker.count`.

Right now the callback crashes when it runs.
