# KORD publication vocabulary — version 4

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), together with the JSON-LD context and the SHACL shapes of this profile.

This shared file is the readable counterpart of [vocab.jsonld](vocab.jsonld). It describes local term meanings; the context maps keys and SHACL supplies constraints. Both agent views receive this pinned profile.

External vocabulary terms retain their standard meanings: [SKOS](https://www.w3.org/TR/skos-reference/), [PROV](https://www.w3.org/TR/prov-o/), [DCTERMS](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), [CSVW](https://www.w3.org/TR/tabular-metadata/) and [RDFS](https://www.w3.org/TR/rdf-schema/). They are not locally redefined.

## Local meanings

| Term | Label | Kind | Meaning |
|---|---|---|---|
| kord:Application | Application | class | A proposed or supported use of a rule or binding for a named operation, population and input/output grains. Its assessment records local applicability; an accepted rule can have an inapplicable application. |
| kord:Assessment | Assessment | class | A judgement about source support or local applicability of a Claim or Application, with its method or review-policy reference and rationale. An assessment outcome is distinct from publication lifecycle and model confidence. |
| kord:Cardinality | Cardinality | class | Directional expected relationship bounds, distinct from measured snapshot multiplicity. |
| kord:Claim | Claim | class | An individually addressable assertion qualified by scope, evidence basis, evidence and lifecycle. It may depend on bindings or rules; publication does not make it unconditionally true or applicable. |
| kord:ColumnPair | ColumnPair | class | A named correspondence between a source column and a target column within a relationship. Left/right roles preserve the join operands; position records tuple order where required. The pair alone does not establish a valid join. |
| kord:CompletenessCondition | CompletenessCondition | class | Explicit minimum membership and known-input conditions for aggregation. |
| kord:ExecutionEnvironment | ExecutionEnvironment | class | The declared SQL execution dialect and version knowledge, with its evidence. |
| kord:ExternalLink | ExternalLink | class | A scoped, evidence-qualified record stating how a local dictionary entry relates to an external IRI. Its relation, target kind and disambiguation remain explicit; acceptance imports no other attributes or SQL joins. |
| kord:Key | Key | class | Explicit local key constraint, separate from display/identity/reference roles. |
| kord:KnowledgeGap | KnowledgeGap | class | A named premise absent from the bounded corpus; absence is not refutation. |
| kord:LookupAssessment | LookupAssessment | class | An addressable result of applying one LookupPolicy to a candidate binding and measured Profile in a named scope. Compatibility, violations and insufficient observations are distinct from semantic support, applicability and publication lifecycle. |
| kord:LookupPolicy | LookupPolicy | class | A versioned data-check policy for an intended lookup operation, defining source/target NULL handling, coverage requirements and minimum source observations. Passing it establishes snapshot compatibility only; it does not confirm business membership or decide claim lifecycle. |
| kord:Mapping | Mapping | class | Local concept-to-field binding with role, grain, scope and evidence; physical joins are Relationship records. |
| kord:Operand | Operand | class | A named input role of a computation, linked to its physical input mapping and any required conversion. Position preserves expression order where needed; roles distinguish inputs even when they share a quantity kind. |
| kord:Passage | Passage | class | A versioned evidence excerpt or measured-summary record containing text, locator and a digest of the exact stored text. Its content must support the linked assertion; its digest is not a hash of the entire source document. |
| kord:Predicate | Predicate | class | A structured row-eligibility predicate with explicit field and typed bound. |
| kord:Profile | Profile | class | A snapshot-bound measurement of an identified target and population, with observed values and an explicit method such as SQL or a named template. Observed counts do not declare future constraints or establish business meaning. |
| kord:ProfileTemplate | Measurement template | class | Explicit reusable measurement SQL with identifier placeholders, never interpolated value parameters. |
| kord:Relationship | Relationship | class | Canonical physical relationship contract with explicit column pairs; referenced by tables and rule membership bindings. |
| kord:ReviewPolicy | Review policy | class | A shared method description, distinct from an individual assessment result. |
| kord:Rule | Rule | class | An operational definition expressed through an operator, inputs and bindings, grains, units, conditions, missing-data behavior and required premises. Execution additionally requires supported semantics and an applicable local context. |
| kord:Scope | Scope | class | A named bounded database/source population for an assertion, not a substitute for explicit application predicates. |
| kord:ValueDictionary | ValueDictionary | class | A scoped code system grouping stable entries with stored encodings and local meanings. Its version, support list and completeness scope delimit which values it describes; observed examples alone do not establish an exhaustive domain. |
| kord:ValueEntry | ValueEntry | class | An identified dictionary record connecting a native stored code to its local meaning or label. The record is distinct from the referenced unit or entity; an optional external link supplies separately qualified grounding. |
| kord:about | About | property | Object or concept that this page describes. |
| kord:agent | agent | property | Identified software actor of the demo representation activity. |
| kord:allowSourceNulls | Allow source nulls | property | Whether SQL NULL source keys are permitted under this lookup policy. Permitted NULLs remain separately counted and are never counted as matched values or non-NULL orphans. |
| kord:alternateKey | alternateKey | property | Declared alternate key record; uniqueness is distinct from a column semantic role. |
| kord:applicability | Applicability | property | Applicability of this operation in its stated context: applicable, inapplicable, unknown or conflicted. |
| kord:application | Application | property | A proposed or supported use of a rule with an explicit context and assessment. |
| kord:assessment | Assessment | property | Scoped support/applicability judgment; not an assertion of universal truth. |
| kord:belongsToTable | Belongs to table | property | Physical table containing a column. |
| kord:binding | Binding | property | Physical mappings needed by a rule. |
| kord:cardinality | Cardinality | property | Directional expected bounds in one identified Cardinality record; observations are in snapshot profiles. |
| kord:checkResult | Check result | property | Policy-relative lookup result: compatible, incompatible or insufficient-observations. A concrete violation takes precedence over inadequate sample size, but both remain recorded. This is neither supportState nor lifecycle. |
| kord:actor | Actor | property | The producer that generated a page, as an OKF actor string `<producer>/<version>` (Open Knowledge Format v0.3, §7); the build activity it belongs to is the subject. |
| kord:claim | Claim | property | Individually identified assertion, including its evidence and lifecycle. Bundles nest each claim under its subject and state the link from the claim with kord:about. |
| kord:columnPairs | Column pairs | property | Explicit left/right column-pair records, preserving composite-key pairing. |
| kord:completeness | Completeness | property | Named group-result requirements, including minimum membership and known inputs. |
| kord:completenessScope | Completeness scope | property | Explicit finite population or support contract over which an enumeration is complete. |
| kord:concept | Concept | property | Domain concept described or implemented by a data object. |
| kord:constraintExpression | Constraint expression | property | Additional declared column-level CHECK or UNIQUE clauses; not a semantic unit inference. |
| kord:contextSha256 | Context sha256 | property | SHA-256 of the exact local JSON-LD context file. |
| kord:conversionRule | Conversion rule | property | Supported conversion applied to this operand. |
| kord:creationEngineVersionState | Creation engine version state | property | Whether the historical DB creation-engine version is known. |
| kord:dateFormatCheck | dateFormatCheck | property | Snapshot profile of strict calendar-date validity for this field. |
| kord:dateMapping | dateMapping | property | Local field binding used by a structured eligibility predicate. |
| kord:declared | declared | property | Whether the key constraint is declared in the source schema, rather than merely observed. |
| kord:declaredNotNull | Declared not null | property | Explicit NOT NULL metadata from the catalog of the inspecting engine (SQLite PRAGMA, MySQL or PostgreSQL information_schema), kept separate from logical non-null requirements. |
| kord:defaultState | Default state | property | Whether a column default is declared; absence is explicit rather than a JSON-LD null. |
| kord:denotes | Denotes | property | Relation IRI identified by a qualified ExternalLink: the local stored code denotes the named external unit. This is not equality between a dictionary record and that unit. |
| kord:dependsOn | Depends on | property | Explicit dependency, not an inference of logical truth. |
| kord:dictionaryFor | Dictionary for | property | Column whose values the dictionary describes. |
| kord:dictionaryPurpose | Dictionary purpose | property | Whether the dictionary provides supported codes, observed values or local entity references. |
| kord:disambiguation | Disambiguation | property | Evidence-based reason for choosing this external referent. |
| kord:distinctCount | Distinct count | property | Observed non-null COUNT(DISTINCT column) in that population. |
| kord:distinctKeyCoverage | Distinct key coverage | property | Matched distinct non-NULL source keys divided by all distinct non-NULL source keys for the measured scope. Undefined at zero denominator; prevents frequent matching keys from hiding missing rare keys. |
| kord:embeddedRule | Embedded rule | property | Identified supported subordinate rule. |
| kord:engineName | Engine name | property | Name of the executing or inspected database engine, scoped by the environment record. |
| kord:entry | Entry | property | Identified member of a value dictionary. |
| kord:entryKind | Entry kind | property | Local code concept or local entity-reference record; not interchangeable with its referent. |
| kord:environment | Environment | property | Explicit dataset-level SQL environment inherited by member pages. |
| kord:evidence | Evidence | property | Specific source-passage identifiers supporting this record. |
| kord:evidenceBasis | Evidence basis | property | Declared, observed, documented, derived or hypothesized basis of a record. |
| kord:exampleValue | Example value | property | Allowed observed examples; not a domain-completeness guarantee. |
| kord:externalLink | External link | property | Qualified optional correspondence; not unqualified individual equality. |
| kord:externalLinkState | External link state | property | Scoped decision about whether external matching is applicable. |
| kord:factorToMetre | Factor to metre | property | Exact multiplicative factor applied to each individual length edge. |
| kord:foreignKey | Foreign key | property | Reference from a source table to its canonical declared Relationship; not another embedded copy of its column pairs. |
| kord:formula | formula | property | Human-readable mathematical expression of a rule; execution follows its explicit operator and bindings. Bundles state a rule's formula as its dcterms:description. |
| kord:groupingKey | Grouping key | property | Input key assigning a record to its output group. |
| kord:inDictionary | In scheme | property | Dictionary membership, without asserting that an entity-reference record is a SKOS concept. |
| kord:inputDimension | Input dimension | property | Physical dimension of each input value. |
| kord:inputGrain | Input grain | property | Entity/event grain of inputs. |
| kord:inputMapping | Input mapping | property | Physical binding supplying an operand. |
| kord:inputRule | Input rule | property | Rule supplying the input value. |
| kord:inputUnit | inputUnit | property | Unit assumed or supplied for this qualified input interpretation. |
| kord:inspectionEngineVersion | Inspection engine version | property | Version of the engine (SQLite, MySQL or PostgreSQL) used for this read-only audit, not a promised future solver runtime. |
| kord:insufficientEvidence | Insufficient evidence | property | A reason that the observations do not meet a policy minimum, such as too few non-NULL rows or distinct keys. Insufficiency is not evidence that the relationship is false. |
| kord:intendedOperation | Intended operation | property | Operation the application dossier is considering. |
| kord:invalidValueCount | invalidValueCount | property | Non-null values failing the explicit profile check. |
| kord:keyColumn | keyColumn | property | Ordered column identifiers forming this key. |
| kord:keyKind | keyKind | property | Kind of the key constraint; the current alternate key is declared UNIQUE, not a global entity identifier. |
| kord:leftColumn | Left column | property | Left member of one explicit join/key column pair. |
| kord:lifecycle | Lifecycle | property | Publication decision for this scoped record; accepted does not mean independently proven. |
| kord:linkRelation | Link relation | property | Intended relation of a qualified external link; not automatically asserted as an unqualified edge. |
| kord:localEntry | Local entry | property | Local dictionary representation being linked; distinct from its denotation. |
| kord:locator | Locator | property | Bounded position or selector within the identified source. |
| kord:lookupAssessment | Lookup assessment | property | Links a candidate binding to its LookupAssessment records, including compatible, incompatible and insufficient-observation outcomes. A failed test must not disappear from the audit projection. |
| kord:lookupPolicy | Lookup policy | property | Identifies a versioned LookupPolicy. Dataset links advertise the available policies; an assessment link identifies the exact policy applied. The link alone does not mean that any relationship passed. |
| kord:mapsColumn | Maps column | property | Physical column grounded by this mapping. |
| kord:mapsConcept | Maps concept | property | Concept or meaning grounded by this mapping. |
| kord:matchedDistinctKeyCount | Matched distinct key count | property | Number of distinct non-NULL source keys with at least one equal target key in the measured snapshot; does not establish target uniqueness. |
| kord:matchedSourceRowCount | matchedSourceRowCount | property | Source rows with at least one target match under the profiled predicate. |
| kord:maximumMatchesPerSource | maximumMatchesPerSource | property | Observed maximum target matches over all source rows. |
| kord:maximumSourcesPerTarget | maximumSourcesPerTarget | property | Observed maximum source matches over all target rows. |
| kord:membershipBinding | Membership binding | property | Explicit relationship contract linking group members to output entities. |
| kord:minimumCoverage | Minimum coverage | property | Minimum fraction required separately for non-NULL source-row coverage and distinct non-NULL source-key coverage. This threshold is a policy parameter, not a calibrated probability of business correctness. |
| kord:minimumDistinctKeys | Minimum distinct keys | property | Minimum number of distinct non-NULL source keys needed for a positive lookup assessment, so repetitions of one key do not count as independent key coverage. |
| kord:minimumInputCount | Minimum input count | property | Minimum number of input members needed for a known group result. |
| kord:minimumMatchesPerSource | minimumMatchesPerSource | property | Observed minimum target matches over all source rows. |
| kord:minimumNonNullRows | Minimum non null rows | property | Minimum number of non-NULL source-key rows needed for a positive lookup assessment. Falling short without a policy violation yields insufficient-observations. |
| kord:minimumSourcesPerTarget | minimumSourcesPerTarget | property | Observed minimum source matches over all target rows, including unmatched targets. |
| kord:missingPrerequisite | Missing prerequisite | property | Explicit unresolved prerequisite; not an unqualified asserted fact. |
| kord:missingResult | Missing result | property | Result-state prescribed by a complete rule when required data are unavailable. |
| kord:nullCount | Null count | property | Observed SQL NULL count in the stated snapshot and population. |
| kord:nullKeyRowCount | nullKeyRowCount | property | Source rows with a NULL relationship key. |
| kord:nullPolicy | Null policy | property | Readable missing-data behavior; must agree with the structured rule. |
| kord:observation | Observation | property | A diagnostic finding such as source-null-keys, target-null-keys or unmatched-nonnull-source-keys, whether or not the applied policy permits it. |
| kord:operand | Operand | property | Named and positioned operand with a physical input mapping. |
| kord:operator | Operator | property | Supported computation or predicate operator, interpreted according to the record class. |
| kord:orphanRowCount | orphanRowCount | property | Non-null source keys with no matching target in this snapshot. |
| kord:outputDimension | Output dimension | property | Physical dimension of the rule result. |
| kord:outputGrain | Output grain | property | Entity/event grain of outputs. |
| kord:outputKey | Output key | property | Identifier of a member of the output population. |
| kord:outputPopulation | Output population | property | Database population whose members must have an output, including empty groups. |
| kord:outputUnit | Output unit | property | Unit of a rule result, not inferred from a concept label. |
| kord:outsideValidityResult | Outside validity result | property | Result-state when the requested context is outside the policy validity interval. |
| kord:page | Page | property | Location of the corresponding Markdown page. |
| kord:passage | Passage | property | Identified bounded excerpt with locator, source version and representation kind. |
| kord:passageSha256 | Passage sha256 | property | SHA-256 of stored passage text only. |
| kord:population | Population | property | Identified database population of an application. |
| kord:populationSize | Population size | property | Number of rows in the measured population. |
| kord:position | Position | property | Explicit position when order or pairing is meaningful. |
| kord:primaryKeyPosition | Primary key position | property | One-based ordinal within a declared primary key; omitted for a non-key column. |
| kord:profile | Profile | property | Snapshot measurement record, with either explicit SQL or a named measurement template. |
| kord:profileSha256 | Profile vocabulary digest | property | SHA-256 of the exact local JSON-LD profile dependency loaded by the compiler. |
| kord:profileTemplate | Profile query template | property | Named measurement template. Its target is the column or the relationship that links to the profile, which supplies the identifiers for the template's placeholders. |
| kord:profileText | Readable profile | property | Readable shared profile carrying the same definitions and measurement-template explanation. |
| kord:profileTextSha256 | Readable profile digest | property | SHA-256 of the exact Markdown profile dependency available to the text condition. |
| kord:publicationProfile | Publication profile | property | Explicit dataset reference to the pinned shared profile document; pages reach it through their dataset membership. |
| kord:purpose | Purpose | property | Intended use of this object or link. |
| kord:question | Question | property | Question that the page answers. |
| kord:rationale | rationale | property | Explanation of an assessment beyond what its check axes state; a rationale that follows from the extraction method, quote integrity and data check alone is not published. Not an executable applicability predicate. |
| kord:referencedTable | Referenced table | property | Target table of a declared relationship. |
| kord:referencedTargetCount | referencedTargetCount | property | Target rows referenced by at least one source row in this snapshot. |
| kord:requireAllInputsKnown | Require all inputs known | property | Whether every selected member must have a known input value. |
| kord:requireNonNullTarget | Require non null target | property | Whether this policy additionally requires every target key to be non-NULL. SQL equality does not match NULL target values; permitting them does not waive uniqueness of non-NULL target keys. |
| kord:required | Required | property | Logical requirement for a non-null value at the stated grain; separate from explicit DDL NOT NULL metadata. |
| kord:requires | Requires | property | Conceptual prerequisite; operative conjunctions are expressed with requiresAll. |
| kord:requiresAll | Requires all | property | All listed prerequisites are jointly required; array order has no meaning. |
| kord:resource | Resource | property | Source locator without an implicit entity-identity assertion. |
| kord:resultDatatype | resultDatatype | property | Datatype of a rule result; distinct from a physical column datatype. |
| kord:retrievedOn | Retrieved on | property | UTC calendar date on which the external source was read. |
| kord:reviewMode | Review mode | property | Description of the review method, optionally shared through reviewPolicy; not an assessment outcome. |
| kord:reviewPolicy | Review policy | property | Explicit reference to a review-method policy; assessment outcomes remain local to each assessment. |
| kord:rightColumn | Right column | property | Right member of the same explicit join/key column pair. |
| kord:role | Role | property | Role played by a binding. |
| kord:rowCount | Row count | property | Observed table row count for the pinned full snapshot. |
| kord:rowCoverage | Row coverage | property | Matched source rows divided by non-NULL source-key rows for the measured scope. Undefined when the denominator is zero; omit the ratio rather than asserting zero or complete coverage. |
| kord:rowFilter | Row filter | property | Identified structured row predicate; applications reference its authoritative definition. |
| kord:rowGrain | rowGrain | property | Meaning of one table row; inputGrain and outputGrain are reserved for operations. |
| kord:rowMeaning | Row meaning | property | Locally documented entity/event meaning of one row. |
| kord:rule | Rule | property | Authoritative rule specified or proposed for this statement or application. |
| kord:sampled | Sampled | property | Whether the observation used a sample rather than the stated full population. |
| kord:scope | Scope | property | Named bounded database/source scope, shared through dataset.jsonld; executable eligibility is represented separately. |
| kord:scopeNote | scopeNote | property | Additional human-readable scope explanation; machine-relevant conditions remain explicit bindings or predicates. |
| kord:scopeTable | Scope table | property | Physical table that bounds the local mapping; an IRI, not a text SQL expression. |
| kord:semanticRole | Semantic role | property | Locally interpreted column role. |
| kord:aggregation | Aggregation | property | How a measure may be aggregated: additive (a sum is meaningful over all dimensions), semi-additive (not summed over aggregatedOver; per aggregatedPer the value at one point of that order is taken) or non-additive (never summed). Stated in a Claim with its status and data check. |
| kord:aggregatedOver | Aggregated over | property | Column along which a semi-additive measure must not be summed, such as the race or date of a running total. |
| kord:aggregatedPer | Aggregated per | property | Columns that identify the entity whose series a semi-additive measure forms. |
| kord:cumulative | Cumulative | property | Whether a semi-additive measure is a running total that does not decrease along aggregatedOver within aggregatedPer. |
| kord:rankWithin | Rank within | property | Columns that form the group in which a non-additive measure is a rank (1, 2, ...). |
| kord:ratioNumerator | Ratio numerator | property | Column whose value divided by ratioDenominator gives a non-additive ratio measure in the same row. |
| kord:ratioDenominator | Ratio denominator | property | Column that divides ratioNumerator for a ratio measure in the same row. |
| kord:ratioScale | Ratio scale | property | Factor between the stored ratio and ratioNumerator divided by ratioDenominator: 1 for a fraction, 100 for a percentage; stated only when the data fit exactly one of them. |
| kord:predicate | Predicate | property | Named object property that a Relationship realises between a referring row and the referenced row. |
| kord:subjectConcept | Subject concept | property | Concept whose instances are the referring rows of a named predicate, where one is published. |
| kord:objectConcept | Object concept | property | Concept whose instances are the referenced rows of a named predicate. |
| kord:namingBasis | Naming basis | property | Where the name of a predicate comes from: concept-binding (the role a concept states for the referring column) or column-name (derived from the column and table names). |
| kord:snapshot | Snapshot | property | Pinned database snapshot reference. |
| kord:snapshotSha256 | Snapshot sha256 | property | SHA-256 of the inspected SQLite file; for a database on a MySQL or PostgreSQL server, SHA-256 over its engine, version, namespace and the row count and checksum of every table. |
| kord:solverEngineVersionState | Solver engine version state | property | Whether a later solver runtime has been pinned; it is not inferred from the DB file. |
| kord:sourceCodeColumn | Source code column | property | Local business-code column of a lookup table. |
| kord:sourceDistinctKeyCount | Source distinct key count | property | Number of distinct non-NULL source keys within the measured population. Composite-key profiles count tuples under explicitly declared NULL semantics, not concatenated strings. |
| kord:sourceFileSha256 | Source file sha256 | property | SHA-256 of the exact local source file. |
| kord:sourceKeyColumn | Source key column | property | Stored key column of the lookup table. |
| kord:sourceKind | Source kind | property | Origin category of source material. |
| kord:sourceLabelColumn | Source label column | property | Human-readable label column of a lookup table. |
| kord:sourceRowCount | sourceRowCount | property | Number of source rows in the full relationship snapshot population. |
| kord:sourceTable | Source table | property | Table providing a local lookup or relationship. |
| kord:sourceToTargetMaximum | sourceToTargetMaximum | property | Expected maximum target matches per source row under the declared relationship contract. |
| kord:sourceToTargetMaximumState | sourceToTargetMaximumState | property | Unbounded upper-bound marker in the source-to-target direction; mutually exclusive with a finite maximum. |
| kord:sourceToTargetMinimum | sourceToTargetMinimum | property | Expected minimum target matches per non-null source row under the declared relationship contract. |
| kord:sourceVersion | Source version | property | Version of a document, source corpus or local authored specification. |
| kord:sqlDialect | Sql dialect | property | SQL dialect of the database execution environment; not a CSV parser dialect. |
| kord:sqlQuery | sqlQuery | property | Read-only inspection SQL. A ProfileTemplate may contain identifier placeholders: {table} and {column} for a column, {sourceTable}, {sourceColumn}, {targetTable} and {targetColumn} for a relationship with one column pair. |
| kord:sqlType | Sql type | property | Declared SQL type, distinct from interpreted RDF value type. |
| kord:statement | Statement | property | Scoped content of an individually identified claim. |
| kord:supportState | Support state | property | Whether the cited material supports the asserted content within the declared scope. |
| kord:synthetic | Synthetic | property | Whether this record explicitly describes authored fictional material. |
| kord:targetDistinctKeyCount | Target distinct key count | property | Number of distinct non-NULL target keys in the measured population. Comparing it with non-NULL target-row count detects duplicates for the intended lookup policy. |
| kord:targetIri | Target iri | property | External referent of a qualified link, not the local record identifier. |
| kord:targetKind | Target kind | property | Whether the external referent is a unit, entity, concept or document. |
| kord:targetNullKeyRowCount | Target null key row count | property | Number of target rows with SQL NULL keys in the measured population, kept separate from non-NULL target duplicates and source-side orphans. |
| kord:targetRowCount | targetRowCount | property | Number of target rows in the full relationship snapshot population. |
| kord:targetToSourceMaximum | targetToSourceMaximum | property | Finite expected upper bound on source matches per target; mutually exclusive with an unbounded marker. |
| kord:targetToSourceMaximumState | targetToSourceMaximumState | property | Controlled upper-bound state; unbounded means no finite declared upper bound. |
| kord:targetToSourceMinimum | targetToSourceMinimum | property | Expected minimum source rows per target under the declared relationship contract. |
| kord:text | Text | property | Stored source excerpt, distinguished from asserted extracted claims. |
| kord:textKind | Text kind | property | Whether stored evidence is an authored text, verbatim excerpt, normalized extract or measured summary. |
| kord:threshold | Threshold | property | Exact numeric threshold used by the rule. |
| kord:thresholdUnit | Threshold unit | property | Unit of the numeric threshold/input in a classification; distinct from its Boolean output datatype. |
| kord:unitDictionary | Unit dictionary | property | Closed supported local unit-code dictionary. |
| kord:unitMapping | Unit mapping | property | Mapping identifying the same-row unit-selector field. |
| kord:unitSelector | Unit selector | property | Column selecting the measurement unit from the same input row. |
| kord:unknownCodePolicy | Unknown code policy | property | Behavior when a stored code has no supported dictionary entry. |
| kord:url | Url | property | Web retrieval location of source material. |
| kord:usesRule | Uses rule | property | Related computation rule. |
| kord:validFrom | Valid from | property | Policy applicability start date. |
| kord:validFromInclusive | Valid from inclusive | property | Whether the validity start date is included. |
| kord:validUntilState | Valid until state | property | Knowledge state of the policy end date, not a fabricated expiry. |
| kord:validValueCount | validValueCount | property | Non-null values passing the explicit profile check. |
| kord:validityDateColumn | Validity date column | property | Database date whose value selects the applicable policy interval. |
| kord:valuesComplete | Values complete | property | Completeness only within completenessScope, not a universal closed-world assertion. |
| kord:variable | Variable | property | Named arithmetic operand role, independent of physical column spelling. |
| kord:violation | Violation | property | A concrete reason that the measured candidate fails the identified lookup policy, such as repeated non-NULL target values or coverage below its threshold. Not a universal refutation of the relationship. |

## Measurement templates

SQL dialect: **SQLite**. Measurement record type: `ProfileTemplate`.

### Column profile

ID: `https://w3id.org/kord/bundle/profiles/kord/vocab.jsonld#column-profile-sqlite`.

Measures one column. {table} is the measured population: the table that owns the column, or the sample named by the profile's sampleMethod. The statements give populationSize, nullCount and distinctCount; minValue and maxValue; the ten most frequent values (frequentValue); the first 1000 non-NULL values, which the storage-pattern description is based on; and foldedDistinctCount, measured for columns stored as text. The owning column supplies {column} and its belongsToTable resource supplies {table}; names are quoted as identifiers.

```sql
SELECT COUNT(*), COUNT(*)-COUNT({column}), COUNT(DISTINCT {column}) FROM {table};
SELECT MIN({column}), MAX({column}) FROM {table} WHERE {column} IS NOT NULL;
SELECT {column}, COUNT(*) AS n FROM {table} WHERE {column} IS NOT NULL GROUP BY {column} ORDER BY n DESC, {column} LIMIT 10;
SELECT {column} FROM {table} WHERE {column} IS NOT NULL LIMIT 1000;
SELECT COUNT(DISTINCT LOWER(TRIM({column}))) FROM {table} WHERE {column} IS NOT NULL
```

### Relationship coverage, one column pair

ID: `https://w3id.org/kord/bundle/profiles/kord/vocab.jsonld#join-coverage-sqlite`.

Measures a relationship with exactly one column pair on the full source table. The relationship supplies {sourceTable} and {targetTable}; its column pair supplies {sourceColumn} (leftColumn) and {targetColumn} (rightColumn); names are quoted as identifiers. A relationship with several column pairs, or measured on a sample, states its query in sqlQuery instead.

```sql
SELECT
 (SELECT COUNT(*) FROM {sourceTable} s) AS sourceRowCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NULL) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {sourceColumn} FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL)) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn})) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {sourceColumn} FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn}))) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL) - (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn}))
   AS orphanRowCount,
 (SELECT COUNT(*) FROM {targetTable}) AS targetRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {targetColumn} FROM {targetTable} WHERE {targetColumn} IS NOT NULL)) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM {targetTable} WHERE {targetColumn} IS NULL) AS targetNullKeyRowCount
```

The target column is found by reversing the `profile` link. Its exact SQL name is `csvw:name`; its owning table has an explicit physical resource locator (sqlite://, mysql:// or postgresql://, as its sqlDialect). Resolve that locator, then quote both identifiers; placeholders never stand for executable SQL fragments or values. No per-column SQL is silently materialized by JSON-LD.

### Column profile and relationship coverage (MySQL)

IDs: `https://w3id.org/kord/bundle/profiles/kord/vocab.jsonld#column-profile-mysql` and `https://w3id.org/kord/bundle/profiles/kord/vocab.jsonld#join-coverage-mysql`.

The column profile statements are those of the SQLite template; MySQL quotes names as `name`, and a text column is filled in as `name` COLLATE utf8mb4_0900_bin, so that every stored spelling is counted apart; COUNT(DISTINCT {column}) under the column's own collation gives collationDistinctCount, the values as MySQL's = tells them apart. The relationship coverage names every derived table (kord_derived), which MySQL requires.

```sql
SELECT
 (SELECT COUNT(*) FROM {sourceTable} s) AS sourceRowCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NULL) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {sourceColumn} FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn})) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {sourceColumn} FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn})) AS kord_derived) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL) - (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn}))
   AS orphanRowCount,
 (SELECT COUNT(*) FROM {targetTable}) AS targetRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {targetColumn} FROM {targetTable} WHERE {targetColumn} IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM {targetTable} WHERE {targetColumn} IS NULL) AS targetNullKeyRowCount
```

### Column profile and relationship coverage (PostgreSQL)

IDs: `https://w3id.org/kord/bundle/profiles/kord/vocab.jsonld#column-profile-postgresql` and `https://w3id.org/kord/bundle/profiles/kord/vocab.jsonld#join-coverage-postgresql`.

The column profile statements are those of the SQLite template; PostgreSQL quotes names as double-quoted identifiers. The relationship coverage names every derived table (kord_derived), which PostgreSQL requires.

```sql
SELECT
 (SELECT COUNT(*) FROM {sourceTable} s) AS sourceRowCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NULL) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {sourceColumn} FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn})) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {sourceColumn} FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn})) AS kord_derived) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL) - (SELECT COUNT(*) FROM {sourceTable} s WHERE s.{sourceColumn} IS NOT NULL AND EXISTS (SELECT 1 FROM {targetTable} t WHERE t.{targetColumn} = s.{sourceColumn}))
   AS orphanRowCount,
 (SELECT COUNT(*) FROM {targetTable}) AS targetRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT {targetColumn} FROM {targetTable} WHERE {targetColumn} IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM {targetTable} WHERE {targetColumn} IS NULL) AS targetNullKeyRowCount
```

## Representation policy

A concept is distinct from its physical implementations. A concept can be associated with identifier, label, measurement and reference columns; their stored roles and owning tables qualify the association.

Lifecycle, evidence basis, applicability and support remain explicit on consequential records. Page acceptance concerns publication and does not make all contained claims accepted or supported.

Activities and review policies are references to identified records. Helper-node display labels may be assembled for navigation. Neither referencing nor display formatting is RDF inheritance or new domain knowledge.

LookupPolicy instances and their thresholds belong to the bundle using them, not to this shared vocabulary. Bundle records carry their own version, scope and exact parameter values. A vocabulary version does not version a bundle's policy instances.

A page header is a YAML-LD document in the JSON-compatible YAML 1.2 subset (strings that YAML 1.2 reads as numbers, booleans or null are quoted) and an Open Knowledge Format v0.3 concept: `type`, `title` and `description` on every page, `generated` with the actor `by` and the time `at`. The context is JSON-LD 1.1. It states each fact once: on a `Concept`, `title` and `description` are skos:prefLabel and skos:definition (a type-scoped context); a nested `claim` gives kord:about from the claim to its subject (`@reverse`); a rule's formula is its description.

## Added in version 4

These terms support the automatic build pipeline ([docs/METHOD.md](../../../docs/METHOD.md)). Everything else is unchanged from version 3.

| Term | Label | Kind | Meaning |
|---|---|---|---|
| kord:extractionMethod | Extraction method | property | How a record was obtained: verbatim (documented text taken over unchanged), model-extraction (a model read a passage and structured it) or model-proposal (a model proposed content without a passage). A method, not an outcome. |
| kord:quoteIntegrity | Quote integrity | property | Deterministic check that the stored quote occurs word for word in the cited passage: passed, failed or not-applicable. It establishes only that the text exists, not that the interpretation is right. |
| kord:dataCrossCheck | Data cross-check | property | Deterministic check of an extracted record against the snapshot, for example that a dictionary code is observed: passed, failed or not-possible. Compatibility with the data, not meaning. |
| kord:quote | Quote | property | Verbatim text span that the producing step cites from a passage; checked by quoteIntegrity. |
| kord:executionState | Execution state | property | Whether this profile can execute a rule: executable or not-supported. A not-supported rule stays published as documented knowledge with its execution limit. |
| kord:executionLimit | Execution limit | property | Readable reason why a rule is not executable in this profile, for example an operator without implemented semantics. |
| kord:sqlExpression | SQL expression | property | SQL that computes an executable rule in the bundle's SQL dialect, derived deterministically from the rule's structure and run on the snapshot before publication: an expression for one row of the rule's table, or a complete query for a rule over groups of rows. It states how the documented rule computes, not that the documentation is right. |
| kord:executionCheck | Execution check | property | What running the rule's SQL expression on the snapshot returned, for example for how many rows it computes a value or for how many non-NULL rows a documented range holds. A measurement of this snapshot, not a validation of the rule. |
| kord:usesColumn | Uses column | property | Physical column referenced by a documented formula or threshold; a binding candidate, not a verified operand mapping. |
| kord:appliesToEachTable | Applies to each table | property | Tables with the same columns for each of which the documentation states the rule in the same words; the rule applies to each table on its own. An operand or condition that lists several columns takes the column of the table the rule is applied to. |
| kord:sampleMethod | Sample method | property | Deterministic sampling method of a measurement, for example every k-th rowid. Absent for full counts. |
| kord:sampleSize | Sample size | property | Number of rows in a sampled measurement population. |
| kord:counterexample | Counterexample | property | A concrete row found during a complete or partial check that refutes a property for the full database, such as a duplicate key, a NULL or an orphan value. |
| kord:candidateSource | Candidate source | property | Origin of a relationship candidate: declared (DDL), original-schema (the DDL of the database's original SQLite file, for a server database whose catalog leaves the foreign key out), source-proposal (a description names the reference) or data-proposal (names, types and values). |
| kord:judgement | Judgement | property | Model judgement on a relationship candidate: plausible, implausible or unsure. Changes no measurement and accepts nothing. |
| kord:model | Model | property | Identifier of the language model used by a generation activity. |
| kord:promptVersion | Prompt version | property | SHA-256 of the prompt file used by a generation activity. |
| kord:minValue | Minimum value | property | Smallest non-NULL value in the measured population, by the ordering of the inspecting engine (SQLite, or the collation of the MySQL or PostgreSQL column). |
| kord:maxValue | Maximum value | property | Largest non-NULL value in the measured population, by the ordering of the inspecting engine (SQLite, or the collation of the MySQL or PostgreSQL column). |
| kord:knowledgeGap | Knowledge gap | property | Open premise recorded for the asset described on this page; a finding about the bounded corpus, not about the world. |
| kord:bound | Bound | property | A structured comparison of a documented threshold or range: comparison operator, threshold value, inclusiveness and optional label. |
| kord:comparison | Comparison | property | Comparison of a bound as documented: <, <=, >, >= or =; from and to mark the ends of a range written without operators, whose inclusiveness stays as documented. |
| kord:inclusive | Inclusive | property | Whether the bound includes its threshold value, as documented; absent when the source does not say. |
| kord:unitText | Unit as written | property | Unit of a documented rule exactly as the source writes it; not a verified unit identity. |
| kord:condition | Applicability condition | property | A structured condition that limits the rows or period to which a documented rule applies, such as a date or population restriction. It names a column, a comparison and a value as documented. |
| kord:conditionColumn | Condition column | property | Physical column that an applicability condition tests. |
| kord:conditionValue | Condition value | property | Value of an applicability condition exactly as documented, for example a date or a code. |
| kord:ValueCount | Value count | class | A value exactly as stored in a column together with the number of rows that hold it in the measured population of a Profile. It is an observation of that snapshot, not a code meaning and not a closed value domain. |
| kord:frequentValue | Frequent value | property | A ValueCount of a column Profile. The list holds the most frequent non-NULL values; whether it holds all distinct values is stated by frequentValuesComplete. |
| kord:storedValue | Stored value | property | The value exactly as stored, including case and surrounding spaces. |
| kord:valueRowCount | Value row count | property | Number of rows of the measured population that hold the stored value. |
| kord:frequentValuesComplete | Frequent values complete | property | True when the listed frequent values are all distinct non-NULL values of the column in the measured population; false when further values exist. |
| kord:foldedDistinctCount | Folded distinct count | property | Distinct non-NULL values after ASCII lower-casing and removing surrounding spaces. A value below distinctCount shows that some stored values differ only in case or surrounding spaces; whether they mean the same is not measured. |
| kord:collationDistinctCount | Collation distinct count | property | Distinct non-NULL values when compared as the engine compares them with =, IN, GROUP BY and DISTINCT, under the column's collation (comparisonCollation). Measured for MySQL text columns; a value below distinctCount shows that the collation treats stored values that differ only in case or accents as one value. |
| kord:comparisonCollation | Comparison collation | property | The collation under which the engine compares the column's values (MySQL), named as the engine names it, e.g. utf8mb4_0900_ai_ci. |

## Alignment with standard vocabularies

The vocabulary reuses CSVW, PROV-O, SKOS, DCAT, Dublin Core and schema.org terms directly where they fit; the context maps those keys to the standard IRIs. Its own terms are aligned as follows. `rdfs:seeAlso` points to a related standard class without claiming equivalence.

| Term | Alignment |
|---|---|
| kord:Claim, kord:Assessment, kord:Passage, kord:Profile | rdfs:subClassOf prov:Entity |
| kord:about | rdfs:subPropertyOf schema:about |
| kord:Claim | rdfs:seeAlso schema:Claim |
| kord:Assessment | rdfs:seeAlso schema:ClaimReview |
| kord:Profile | rdfs:seeAlso dqv:QualityMeasurement |
| kord:Relationship | rdfs:seeAlso csvw:ForeignKey |
| kord:Passage | rdfs:subClassOf schema:CreativeWork (an excerpt of a source document) |
| kord:ValueDictionary, kord:ValueEntry | rdfs:subClassOf skos:ConceptScheme and skos:Concept: a code list is a flat concept scheme, each code (`skos:notation`) with its documented meaning (`skos:prefLabel`) |
| kord:entry, kord:inDictionary | rdfs:subPropertyOf skos:hasTopConcept and skos:inScheme |
| kord:required | rdfs:subPropertyOf csvw:required |
| kord:minValue, kord:maxValue | rdfs:subPropertyOf schema:minValue and schema:maxValue |
| kord:position | rdfs:subPropertyOf schema:position |
| kord:evidence, kord:snapshot | rdfs:subPropertyOf prov:wasDerivedFrom: a claim derives from its evidence, a profile from the measured snapshot |
| kord:page | rdfs:subPropertyOf foaf:page |

An `rdfs:subPropertyOf` or `rdfs:subClassOf` statement is made only where the standard term's meaning contains ours, so that an RDFS reasoner may add the standard triple. Measurement counts (`kord:nullCount`, `kord:distinctCount`, …) stay without a property alignment: DQV models one measurement per node with `dqv:value` and a metric, while a profile here holds several counts; `kord:Profile` points to `dqv:QualityMeasurement` with `rdfs:seeAlso` only. The validator projects with `inference="none"`, so the alignments add no SHACL targets.

