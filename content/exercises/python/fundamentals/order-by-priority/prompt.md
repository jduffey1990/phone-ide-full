Make `Job` sortable: by `priority`, then by `name`.
`payload` never takes part in comparisons, so two jobs with the same priority and name are equal whatever their payloads.
Change the class definition only.
