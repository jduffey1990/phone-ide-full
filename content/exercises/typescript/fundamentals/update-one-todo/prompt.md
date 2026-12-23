Return a new state where todo `todoId` in list `listId` has `done: true`.

The old state must not change. Everything the update did not touch must be the very same object as before, because the UI decides what to re-render by comparing references.

The stub copies everything, which breaks that.
