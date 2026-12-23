A timeout on the client says nothing about the server.
The request may never have arrived, or it may have been processed fully and only the response got lost on the way back.
The client cannot tell which, so a plain retry of a POST is a coin flip between "fixed it" and "charged twice".

An idempotency key turns the POST into "create this, unless you already created it for this key".
The server stores the key with the result, and a repeat with the same key returns the stored result instead of acting again.

That only works if the key identifies the intent, the one order the user clicked, so it is made once, before the loop, and reused by every attempt.
Making a new key inside the loop gives each attempt a new identity, and the server dutifully creates a new order each time.

Payment APIs commonly accept an `Idempotency-Key` header for this reason.
The practice API behind Run ignores it and fakes the create, so Run only shows the request shape.

Rule of thumb: generate the idempotency key where the user's intent is created and pass it down; never generate it inside a retry loop.
