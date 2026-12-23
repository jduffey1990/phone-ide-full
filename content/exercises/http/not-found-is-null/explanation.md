The status code is the only thing that tells one unsuccessful answer from another, so the question is what each status means to the caller.

404 on a lookup by id means "the server is fine and the thing does not exist".
That is data: the caller can show "no such user" and move on.

500 means the server failed, 401 and 403 mean you are not allowed to know, 429 means slow down.
In each of those the question was never answered.
Turning them into "no user" tells the caller the user does not exist when nobody actually checked, and a missing-user branch gets taken during an outage.

So look at the status, handle exactly 404, and let everything else fail.

Rule of thumb: map a status to a value only when you can say what it means for the caller; let the rest raise.
