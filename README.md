# Phone IDE: full problem set

The complete Phone IDE catalog as it stood on 2026-12-21: 1,046 exercises, 1,270 variants.
The app itself now ships a smaller free set, and this repo holds everything.

Connect it in the app under Your repos as `owner/name` once it is public on GitHub.
The app reads `content/exercises.json` and nothing else.

## Working on it

```
cd content/tools && npm ci
python3 content/tools/pack.py      # rebuild content/exercises.json
python3 content/tools/verify.py    # every solution passes, every stub fails
```

`content/AUTHORING.md` describes the exercise format.
Imported exercises carry `"source": "imported"` in place of their original path.
