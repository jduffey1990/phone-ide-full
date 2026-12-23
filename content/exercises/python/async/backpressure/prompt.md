A fast producer reads from `source` and a slow consumer handles each item.
On a large source the whole thing runs out of memory: the producer reads everything before the consumer handles anything.

Change `produce_consume` so the producer never reads more than `size + 2` items ahead of the consumer, whatever the size of `source`.
Every item is still handled, in order.
