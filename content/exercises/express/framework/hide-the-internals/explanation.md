An unexpected error's message is written for developers: SQL fragments, table names, file paths, upstream hostnames, sometimes a secret in a connection string.
Its stack lists your file layout and dependency versions.
None of that helps a client, and all of it helps an attacker map your system.

A 4xx is different: it describes something the client can fix, and the message is the point.
So the status decides how much to say, and the status is validated first, because `err.status` on a random library error can be anything, including 200.
`err?.status` guards against throws that are not objects at all.

The request id is the bridge: the client reports it, you search logs for it, and the full error (message, stack, cause) is there, logged server-side.

Rule of thumb: log everything, return little.
This mirrors `http-errors`' `expose` flag, which is true only below 500, and Hapi's Boom, which replaces the payload of any 5xx with a generic one unless you opt out.
