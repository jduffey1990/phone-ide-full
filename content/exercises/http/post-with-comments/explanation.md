There are two ways to trim a record: copy it and delete what you do not want, or build a new one from the fields you do want.
They give the same result today and different results the day the API changes.
A delete list only knows about the fields that existed when it was written, so a new field passes straight through to whoever consumes your output.
A keep list builds each comment from scratch with four named fields, so anything unnamed, now or later, is simply never copied.

The post is the opposite case on purpose: it is passed through whole and only gains a field.
The comments endpoint is a nested resource, `/posts/ID/comments`, which returns the children of one parent.

Rule of thumb: when the shape of your output matters, name what you keep, not what you remove.
