---
type: value_dictionary
title: Codes of budget.event_status
description: Documented stored codes of budget.event_status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': values/budget-col-event-status
'@type': ValueDictionary
isPartOf: ./
page: values/budget-col-event-status.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/budget#col-event-status
valuesComplete: true
entry:
- '@id': values/budget-col-event-status#code-closed-entry
  '@type': ValueEntry
  code: Closed
  prefLabel: It means that the event is closed. The spent and the remaining won't change anymore.
  inScheme: values/budget-col-event-status
  claim:
  - '@id': values/budget-col-event-status#code-closed
    '@type': Claim
    statement: Stored code Closed means It means that the event is closed. The spent and the remaining won't change anymore. in budget.event_status.
    about: values/budget-col-event-status#code-closed-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#budget-event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Closed: It means that the event is closed. The spent and the remaining won''t change anymore.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/budget-col-event-status#code-open-entry
  '@type': ValueEntry
  code: Open
  prefLabel: It means that the event is already opened. The spent and the remaining will change with new expenses.
  inScheme: values/budget-col-event-status
  claim:
  - '@id': values/budget-col-event-status#code-open
    '@type': Claim
    statement: Stored code Open means It means that the event is already opened. The spent and the remaining will change with new expenses. in budget.event_status.
    about: values/budget-col-event-status#code-open-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#budget-event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Open: It means that the event is already opened. The spent and the remaining will change with new expenses.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/budget-col-event-status#code-planning-entry
  '@type': ValueEntry
  code: Planning
  prefLabel: The event is not started yet but is planning. The spent and the remaining won't change at this stage.
  inScheme: values/budget-col-event-status
  claim:
  - '@id': values/budget-col-event-status#code-planning
    '@type': Claim
    statement: Stored code Planning means The event is not started yet but is planning. The spent and the remaining won't change at this stage. in budget.event_status.
    about: values/budget-col-event-status#code-planning-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#budget-event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Planning: The event is not started yet but is planning. The spent and the remaining won''t change at this stage.'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `budget.event_status`

Source passage: `references/database-description#budget-event-status`. All 3 distinct values stored in `budget.event_status` are documented here. Each row states that the stored code has this meaning in `budget.event_status`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Closed` | It means that the event is closed. The spent and the remaining won't change anymore. | accepted, documented, model-extraction, data check passed | “Closed: It means that the event is closed. The spent and the remaining won't change anymore.” |
| `Open` | It means that the event is already opened. The spent and the remaining will change with new expenses. | accepted, documented, model-extraction, data check passed | “Open: It means that the event is already opened. The spent and the remaining will change with new expenses.” |
| `Planning` | The event is not started yet but is planning. The spent and the remaining won't change at this stage. | accepted, documented, model-extraction, data check passed | “Planning: The event is not started yet but is planning. The spent and the remaining won't change at this stage.” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
