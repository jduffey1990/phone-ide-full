The starting code posts an order and retries when the request times out.

Customers are being charged twice.
A timeout does not mean the server did nothing: often the order was created and only the response was lost.
The server ignores a repeat that carries an `Idempotency-Key` header it has already seen, and answers with the order it created the first time.

Fix it so a retry can never create a second order.
