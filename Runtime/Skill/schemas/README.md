# Takeaway output schema history

- `takeaway_output_v1.3.0.schema.json` is the frozen v1.3.0 five-field contract copied unchanged from the supplied v1.3.0 skill package.
- `takeaway_output_v1.4.0_unversioned.schema.json` is the frozen six-field Recommendations-enabled schema used by v1.4.0. That schema did not contain a root `schema_version`.
- `takeaway_output_v2.0.0.schema.json` is the frozen six-review contract `2.0.0`.
- `../takeaway_output_schema.json` is the current contract `3.0.0` with five semantic reviews and deterministic unscored links, used by skill package `1.5.0`.

Do not edit the frozen schemas. Add a new versioned snapshot for future breaking changes. The skill package version and serialized contract version are independent.
