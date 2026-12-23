# Authoring exercises

This is the guide for anyone adding exercises under `content/exercises/`.
`PLAN.md` at the repo root holds the contracts; this file is how to meet them.
The exercises already here are the reference: read one in your language before writing your own.

## The quality bar

The owner's words: "the exercise itself should be delicate and refined in what it is teaching."

- One exercise teaches exactly one idea, stated in one sentence in `idea`. If you need "and" to state it, it is two exercises.
- The prompt says what to do, not which method to use. Give a concrete input and output where that helps: `[3, 1, 3, 2, 1]` becomes `[3, 1, 2]`.
- The stub is small enough to finish on a phone. Most are a single function; many are one line. The learner should spend their time on the idea, not on typing scaffolding.
- The tests pin down the edge case that makes the idea matter. If a plausible wrong answer (a `set` instead of a dict, `||` instead of `??`, `COUNT(*)` instead of `COUNT(o.id)`) would still pass, add the test that catches it.
- The explanation leads with the mechanism, what actually happens in memory or on the event loop or in the engine, and gives the rule of thumb last.
- Short and plain. No filler, no "Great job!", no emojis, never the em dash character (use a comma, colon, full stop, or plain dash). Pack fails on either.

The stub and the solution carry no comments and no docstrings.
Everything the learner needs to know is in `prompt.md`: what each function does, the constraints, the table columns, what a provided helper is for, and which line holds the bug.
What explains the answer goes in `explanation.md`.
Verify fails on a comment in either file.

Look at how the one-liner drills read: tiny functions, the prompt says what and not which.

```md
Break the line at the FIRST '=' only: 'url=http://x?a=b' -> ['url', 'http://x?a=b'].
```

```ts
export function keyAndValue(line: string): [string, string] {
```

A stub may also be a working-but-wrong starting point when the idea is a change to existing code, as in `python/async/fetch-all-at-once`, whose stub awaits in a loop.

## Directory format

```
content/exercises/<category>/<track>/<slug>/
  exercise.json     required
  prompt.md         required
  stub.<ext>        required
  solution.<ext>    required for authored
  tests.<ext>       python, javascript, typescript
  setup.sql         sql only, required there
  explanation.md    recommended
```

- `<category>`: `python`, `typescript`, `javascript`, `django`, `express`, `vue`, `sql`. (`dsa` and `http` are multi-language, see the next section.)
- `<track>`: `fundamentals`, `one-liners`, `async`, `framework`, `queries`. `framework` only under django, express, vue; `queries` only under sql.
- A language folder holds only what is specific to that language. An algorithm problem goes in `dsa`, an HTTP or API problem in `http`.
- `<slug>`: lowercase letters, digits, single dashes. Name the idea, not the method: `keep-first-seen`, not `dict-fromkeys`.
- `<ext>`: `py`, `js`, `ts`, `vue`, `sql`, matching `language`.
- No other files. SQL has no tests file; the solution query is the check.

`exercise.json`, every field present, no others:

```json
{
  "title": "Keep first seen",
  "language": "python",
  "collection": "Lists",
  "order": 10,
  "minutes": 2,
  "idea": "A dict remembers insertion order, so building one from a list drops repeats and keeps each item where it first appeared.",
  "origin": "authored",
  "source": null
}
```

- `collection` is a section header on the Folder screen. Reuse an existing one in your track when it fits; check with `grep -h collection content/exercises/<category>/<track>/*/exercise.json | sort -u`.
- `order` sorts inside a collection. Use steps of 10 so later exercises can slot in between.
- `minutes` is an honest estimate on a phone keyboard.
- `origin` is `authored` with `source: null`, or `jordan` with `source` set to the original file path relative to the home directory.

## Multi-language problems (`dsa` and `http`)

A problem is one entry the learner can solve in Python, TypeScript, or JavaScript, picked from a dropdown in the editor.
`dsa/two-sum` and `http/stop-on-a-short-page` are the references.

```
content/exercises/dsa/<slug>/          (or http/<slug>/, no track level)
  exercise.json        required
  prompt.md            required, shared, language-neutral
  explanation.md       recommended, shared: the mechanism
  explanation.py.md    optional, notes for one language (also .ts.md, .js.md)
  stub.py  solution.py  tests.py       the Python variant, all three files
  stub.ts  solution.ts  tests.ts       the TypeScript variant, all three files
  stub.js  solution.js  tests.js       normally absent: JavaScript is derived
```

```json
{
  "title": "Two sum",
  "collection": "Arrays and hashing",
  "order": 10,
  "minutes": 8,
  "idea": "A map from each value already seen to its index finds the partner in one pass, and looking before storing stops a number pairing with itself.",
  "variants": {
    "python": { "origin": "authored", "source": null },
    "typescript": { "origin": "authored", "source": null }
  },
  "formerly": []
}
```

The shared prompt:

- Names no function. `two_sum` and `twoSum` each belong to one language, and the stub already shows the signature. Pack fails on a prompt that mentions a name a stub declares.
- Describes inputs in words ("a list of integers `nums`", "a mapping from word to count", "the root of a binary tree"). Parameter names are fine when every variant uses the same one.
- Shows examples as `Input:` and `Output:` lines in a `text` block, in JSON notation: `null`, `true`, `false`, double quotes.
- Says what, not which method, like every other prompt.

The variants:

- Solve the same task with the same test cases, named the same way, so a learner who switches language meets the same edge cases.
- Use each language's own conventions: `snake_case` and type hints in Python, `camelCase` and types in TypeScript.
- Write TypeScript formatted the way the editor's Format button would leave it (Prettier: 80 columns, semicolons, double quotes, trailing commas).
- Do not write the JavaScript variant. It is the TypeScript one with types removed, built by pack. Keep type-only tricks (`as`, `!`) out of the stub and solution where you can, and never use an enum, a namespace, or a constructor parameter property.
- Write a `.js` file by hand only when the derived one would be wrong or when importing someone's own JavaScript. A file on disk wins over the derived one, file by file.
- `variants` in `exercise.json` lists exactly the languages that have code files on disk.

The explanation:

- `explanation.md` is the mechanism, in words that hold in every language. No code in one language's syntax.
- `explanation.<ext>.md` is for what only that language needs to know: `heapq` is a min-heap only, `Map.get` returns `undefined` and index 0 is falsy, `Array.shift` is O(n). Leave it out when there is nothing to say. JavaScript does not inherit the TypeScript notes: copy the file when they apply to both.

A problem may leave a language out when the idea does not exist there.
Today every `dsa` and `http` problem has all three.
The dropdown shows the missing language dimmed.

Verify one problem, all its variants:

```sh
python3 content/tools/verify.py dsa/two-sum
```

## Test conventions

### Python (`tests.py`)

```python
def test_first_seen_order():
    """Keeps the order items first appeared in"""
    assert keep_first_seen([3, 1, 3, 2, 1]) == [3, 1, 2]
```

- Tests run with `from solution import *` already done. Names starting with `_` are not imported.
- Top-level `test_*` functions, sync or `async def`, run in file order. The first docstring line is what the learner sees, so write it as a plain statement of the behavior.
- Write `assert actual == expected` in that order: the failure shows `got:` for the left side and `expected:` for the right.
- Helpers are fine as long as their names do not start with `test_`.

### JavaScript and TypeScript (`tests.js` / `tests.ts`)

```js
test("muted stays muted: 0 is a real volume", () => {
  expect(volume(0)).toBe(0)
})
```

- The learner's top-level declarations are in scope. `export` in the stub and solution is fine; it is stripped.
- Matchers: `toBe`, `toEqual`, `toBeTruthy`, `toBeFalsy`, `toContain`, `toHaveLength`, `toBeCloseTo`, `toThrow`, each also under `.not`, plus `await expect(promise).rejects.toThrow(substringOrRegExpOrClass?)`.
- TypeScript is stripped, not type-checked, so tests check behavior only.
- Do not redeclare a name the learner code declares (`const x` in both is a syntax error).

### SQL

- `setup.sql` creates the tables and seed rows in SQLite dialect. Seed the row that makes the idea matter (the customer with no orders).
- The learner's query and `solution.sql` each run on a fresh copy; result values are compared, column names are not.
- Row order is compared only when the solution ends with a top-level `ORDER BY`. Add one when order is part of the task, leave it out when it is not.

### API exercises

- API problems live in `content/exercises/http/` as multi-language problems.
- The function under test takes its HTTP function as a parameter (`fetchFn` in JS, `fetch_json` or a client in Python). Tests pass a fake.
- Define `main` (async is fine) that calls the function with the real thing, so the Run button makes a real request. Put `main` in both stub and solution.
- The only live API is `https://jsonplaceholder.typicode.com`. Its data is fixed (10 users, 100 posts, 200 todos, 500 comments), it needs no key, it allows any origin, and it accepts POST, PUT, PATCH and DELETE without storing them, so Run prints the same thing every time. Name no other public API in content.
- When the problem needs a response shape that API does not have (a `next` link or a `count` in the body), describe the shape with an `https://api.test/...` URL in the prompt, test against fakes, and let `main` pass a small adapter that wraps the real list in that shape. `http/follow-next-until-null` is the reference. Say in the prompt that the adapter is there and needs no change.
- Python `main` uses `from phone_ide import fetch_json`, which returns parsed JSON and raises `FetchError` on an error status.
- When the idea is about the response itself (status, reading the body, what gets sent), the Python variant takes a `fetch` parameter that works like the browser's, and `main` imports `pyfetch` from `pyodide.http` inside the function, because that module exists only on the device. `http/check-the-status` is the reference.
- Learner code carries no comments, the verifier rejects them. Say it in the prompt.

## Device constraints

Everything runs on the phone, so write for the device, not your Mac.

Python runs on Pyodide (Python 3.12):

- Standard library only.
- No threads, no subprocesses, no sockets, no `signal`.
- No `asyncio.run`: define `async def main()` and the harness awaits it. Async tests are awaited by the harness too.
- No real network in tests. No real clock in tests: use `await asyncio.sleep(0)` to yield, or inject a fake clock. No randomness without a fixed seed.
- Syntax must parse as Python 3.12 (pack checks this).

JavaScript and TypeScript run in a browser Web Worker:

- No `import` or `require`. Exercises are self-contained.
- No Node APIs (`process`, `fs`, `node:` modules, `Buffer`). Browser globals like `fetch`, `URL`, `setTimeout`, `structuredClone` are fine.
- No real network in tests. Timers in tests should be zero-delay or faked.

A check that loops forever is killed by the runner, but the learner then sees only "timed out", so keep tests tight.

## Your own problem sets, in your own repo

The app can read exercises from any public GitHub repo that has this `content/` folder.
Fork the template, write exercises as described above, and connect the fork in the app under Your repos.

What the app reads is one file: `content/exercises.json` on the fork's default branch.
So the loop is: edit, run `python3 content/tools/pack.py`, commit the exercises and the packed file together, push.
The app picks the change up the next time it starts, or from Sync now on the repo's row.
The workflow in `.github/workflows/content.yml` fails a push whose packed file is stale or whose exercises do not verify.

The repo has to be public, and the app reads it without signing in to GitHub.

Before the app shows anything from a repo, it runs every exercise's own solution against its own tests on the phone.
An exercise whose solution does not pass is hidden and named on the repo's row, so only a solvable exercise reaches a learner.
The public template is built from this repo with `python3 template/make_template.py <destination>`.

### Your own folders

Without `content/catalog.json` the folders are the built-in nine, and the rules above about which track fits which folder apply.
Add that file to replace them with your own:

```json
{
  "categories": [
    { "id": "warmups", "title": "Warm-ups" },
    { "id": "puzzles", "title": "Puzzles", "multi": true }
  ],
  "tracks": [{ "id": "basics", "title": "Basics" }]
}
```

- A category is a folder on the Home screen, listed under your repo's name, in this order.
- `"multi": true` makes it a folder of multi-language problems, laid out like `dsa`: `content/exercises/puzzles/<slug>/`, no track level.
- Every other folder holds single-language exercises at `content/exercises/<category>/<track>/<slug>/`, and may mix languages.
- `tracks` are the chips inside a folder, in this order. Leave the key out when every folder is `multi`.
- Ids are lowercase letters, digits and single dashes.
- A folder with no exercises is not shown.
- With this file present, `collections.json` keys use your own folder and track ids.

Renaming a folder, a track or a slug changes the exercise ids, and progress is stored by id.
For a multi-language problem, list the old id in `formerly` and the app carries the progress over.

### Languages

The app runs Python, TypeScript, JavaScript and SQL, and shows Vue for self-comparison.
Those are the only values `language` takes, because the language runtimes ship inside the app and a repo cannot add one.
When a later version of the app runs another language, exercises in it are skipped by older versions and counted on the repo's row.

## Checking your work

Validate the format and build `content/exercises.json`:

```sh
python3 content/tools/pack.py --check
```

Verify only your own exercises (prefix of the id, or a path):

```sh
python3 content/tools/verify.py python/async
python3 content/tools/verify.py content/exercises/sql/queries/count-with-zero
python3 content/tools/verify.py dsa/two-sum
```

For each exercise with tests, and each SQL exercise, verify requires the solution to pass every check and the stub to fail at least one (or error, or time out).
It also re-validates the format, lints for the device constraints above, and fails any stub or solution that carries a comment or docstring.
One line per exercise, then a summary; non-zero exit on any failure.
Every run is a subprocess with a 10 second limit (`--timeout` to change).

The first time on a machine, install the Node dev dependencies (sucrase, sql.js, prettier):

```sh
cd content/tools && npm install
```

A green verify is the floor, not the bar.
Before you finish an exercise, read its stub's failure messages the way a learner would (break the solution on purpose if you need to see them) and ask whether the message points at the idea.
