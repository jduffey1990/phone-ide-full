Idiom: strptime (string -> object) then strftime (object -> string)

WHAT YOU ARE WRITING
--------------------
    reformat(s) -> str

    s looks like "03/15/2022" (month/day/year).
    Return it as "2022-03-15".

THE MECHANISM
-------------
    You can't rearrange the string safely (what if it's "3/5/2022"?), so go
    through an object:
        obj = datetime.strptime(s, "%m/%d/%Y")   # the format MUST match s
        return obj.strftime("%Y-%m-%d")
    strptime accepts "3/5/2022" and "03/05/2022" alike; strftime always
    zero-pads.

EXAMPLES
--------
    reformat("03/15/2022") == "2022-03-15"
    reformat("3/5/2022")   == "2022-03-05"
