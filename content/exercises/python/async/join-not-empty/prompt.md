`process_all` handles every item with `workers` workers, and should return only once every item has been fully handled.
It returns too early: some items are still being handled when it stops the workers, and their work is lost.

Fix it so every item finishes before the workers are stopped.
