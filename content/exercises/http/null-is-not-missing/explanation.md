"The company, or an empty object if there is none" reads like one case and is two.
A default value attached to a lookup is used only when the key is not there at all.
Here the server sends `"company": null`: the key is present, the lookup succeeds, the default is skipped, and the next step reaches into null and crashes.

So the fallback has to be applied to the value after the lookup, where "absent" and "null" have both become "nothing here".

Keep that fallback narrow.
A fallback that fires on any falsy value is fine for the company, which is an object when it exists, and wrong for a count, where `0` is a real answer.

Rule of thumb: treat "missing" and "null" as two cases until you have checked that both lead to the same answer.
