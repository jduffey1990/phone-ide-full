`saveAll` should save every item one at a time, in order, and resolve only when the last save is done.

If a save fails, `saveAll` rejects with that error and does not try the remaining items.

Right now it resolves before anything is saved.
