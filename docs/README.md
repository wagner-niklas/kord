# KORD documentation

Start with the guide that matches what you want to do:

- [Use an existing bundle](TUTORIAL-USE.md) to read its pages, query the graph and prepare context for a language model. The examples work with the published bundles and Python, without a database connection or model key.
- [Build and evaluate bundles](TUTORIAL-BUILD.md) to describe your own SQLite database, run the BIRD examples or reproduce a published build from recorded responses.
- [Understand the construction method](METHOD.md) for the stages, evidence checks and publication rules behind each bundle.

For the graph's terms and constraints, see the [vocabulary reference](../bundles/profiles/kord/vocab.md) and its [SHACL shapes](../bundles/profiles/kord/shapes.ttl).

## Finding a topic in the method guide

| Topic | Where to look |
|---|---|
| Bundle layout and page format | [The bundle](METHOD.md#0-the-bundle) |
| Sources and model context | [Inputs](METHOD.md#1-inputs-and-boundaries) and [model calls](METHOD.md#4-model-calls) |
| Claims, evidence and lifecycle | [Publication decisions](METHOD.md#5-decision) |
| Join discovery and coverage | [Relationships](METHOD.md#6-relationships) |
| RDF/OWL representation | [Conceptual model](METHOD.md#8a-conceptual-model) |
| Validation and release checks | [Acceptance](METHOD.md#9-acceptance-of-a-bundle) |
| SQLite, MySQL and PostgreSQL | [Dialect handling](METHOD.md#10-three-dialects-one-semantic-layer) |
| Reproducible builds | [Replay](METHOD.md#12-reproduction) |
| Scale and current scope | [Large databases](METHOD.md#12a-large-databases) and [known limits](METHOD.md#13-known-limits) |

The [project README](../README.md) introduces KORD and reports the evaluated results. The [bundle catalog](../bundles/catalog.jsonld) lists the published collection.
