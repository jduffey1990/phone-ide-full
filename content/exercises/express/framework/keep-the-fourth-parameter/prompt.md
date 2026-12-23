`errorHandler` turns errors into JSON responses, but Express never calls it: errors still come out as Express's default 500 page.
Its `next` parameter was removed because lint flagged it as unused.

Fix it so Express treats it as an error handler.

Also, if the response has already started (`res.headersSent`), a second response is impossible: hand the error to Express's default handler instead, which closes the connection.
