PUT replaces the whole resource with the body; PATCH changes only what the body mentions.
A field left out of a PATCH means "leave it alone", and a field present with `null` means "set it to null".
So the body is a precise list of edits, and both missing fields and extra fields change the outcome.

The test for each field is "is the new value different from the old one", a comparison of two values.
The obvious shortcut is to keep the fields whose new value is truthy, and it drops edits to `0`, `""`, `false`, and `null`, which are exactly the edits that clear things.

A field that is new has no old value at all, and "no old value" must not compare equal to any real new value, `null` included.

Rule of thumb: decide "changed" by comparing values and treat "absent" as its own case, never by truthiness.
