`contact_imports` received the same contact several times from a CRM sync.
For each `external_id`, keep the most recently updated row.
If two rows share the latest `updated_at`, the one with the higher `id` wins, since it was imported later.

Columns: `external_id`, `email`, ordered by `external_id`.

Tables:

- `contact_imports(id, external_id, email, updated_at)`
