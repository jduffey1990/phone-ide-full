`save(doc, hooks)` returns `doc.id`, first calling `hooks.onSave(doc)` if there is such a hook.

`hooks` may be missing, or present without `onSave`.
Neither is an error.
