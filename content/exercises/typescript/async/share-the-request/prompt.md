Wrap `load` so that calls for the same key made while a load is still in flight share that one load.

Once the load settles, the next call for that key starts a fresh one.
A failed load rejects every caller that was waiting on it, and is not remembered.
