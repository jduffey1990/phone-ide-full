Build the per-course lists with `[[] for _ in range(n)]`.
`[[]] * n` repeats one list object n times, so every course would share the same dependents.
A recursive depth-first sort on a 5,000-course chain passes Python's default limit of about 1,000 nested calls.
