To the database, `customers c` and `customers r` are two independent scans of the same rows.
The aliases are what make the roles different: `c` is the customer being listed, `r` is the referrer, and `r.id = c.referred_by` points from one to the other.

Getting the direction backwards, `r.referred_by = c.id`, answers "whom did this customer refer" instead.
An inner join would drop Ada and Ken, whose `referred_by` is `NULL` and so matches nobody.

Rule of thumb: name self-join aliases after their role, and read the `ON` as a sentence: "the referrer's id is this customer's referred_by".
