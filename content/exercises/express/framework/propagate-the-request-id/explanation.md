A request id is useful only if every service that touches the request logs the same one, so a gateway or the frontend creates it and each hop passes it along in `X-Request-Id`.
Echoing it in the response lets a client or support ticket quote it.

But the header is whatever the client chose to send.
It goes straight into every log line for the request, and from there into log search, dashboards, and maybe an HTML log viewer.
A newline forges extra log lines, quotes and braces break structured log parsing, a megabyte-long value bloats every line, and markup can turn into stored XSS in a viewer.
An allow-list regex with a length cap accepts every legitimate id format (UUIDs, ULIDs, hex) and nothing else; anything that fails gets a fresh id.

Rule of thumb: everything from the request is input, headers included, even the ones that only feed your own tooling.
Hapi gives every request `request.info.id` already; API Gateway and Lambda give you `requestContext.requestId`, and AWS's own tracing uses `X-Amzn-Trace-Id`.
