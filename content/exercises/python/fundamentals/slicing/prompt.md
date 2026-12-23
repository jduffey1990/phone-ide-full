Topic: [::-1], [::2], [1::2], [-n:] in one go

WHAT YOU ARE WRITING
--------------------
    slice_report(seq) -> dict

    Given a list `seq`, return a dict showing four classic slices:
        {
          "reversed":   seq reversed            (seq[::-1]),
          "evens":      every item at an even index, 0,2,4,...  (seq[::2]),
          "odds":       every item at an odd index, 1,3,5,...   (seq[1::2]),
          "last_three": the last three items     (seq[-3:]),
        }

THE PYTHONIC MOVE
-----------------
    Slices are `seq[start:stop:step]`. A negative step walks backwards
    (`[::-1]` reverses); a step of 2 skips every other; a negative start
    counts from the end. None of these mutate `seq` - each returns a NEW list.

REQUIREMENTS
------------
    - Do not mutate the input.
    - Slicing is forgiving: on a short list `seq[-3:]` just returns what's
      there (no IndexError), so no length guards needed.

EXAMPLE
-------
    slice_report([10, 20, 30, 40, 50]) == {
        "reversed":   [50, 40, 30, 20, 10],
        "evens":      [10, 30, 50],
        "odds":       [20, 40],
        "last_three": [30, 40, 50],
    }
