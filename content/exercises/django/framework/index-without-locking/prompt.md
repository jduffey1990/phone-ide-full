`order` has 80 million rows and takes writes all day.
As written, this migration blocks every insert and update on the table until the index is built, about 20 minutes.

Rewrite it so the app keeps writing during the build.
The database is PostgreSQL.
