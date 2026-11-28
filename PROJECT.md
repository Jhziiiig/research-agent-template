# Project definition

Status: DRAFT

## Identity

- Name: `{{PROJECT_NAME}}`
- Owner: `{{OWNER}}`
- Purpose: `{{PROJECT_PURPOSE}}`

## Research question

State the main question in ordinary language. Explain what would be learned if it were answered and what the project does not claim.

## Desired outcomes

- TODO

## Non-goals

- TODO

## Success conditions

Define observable conditions for project success. Separate scientific evidence from software completion.

- TODO

## Scientific boundaries

Record fixed inputs, prediction or analysis targets, allowed labels, prohibited leakage, populations, exclusions, and claim limits.

- TODO

## Data and artifact classifications

| Class | Examples | Allowed locations | May enter Git? | May be public? |
| --- | --- | --- | --- | --- |
| Public | Published references, public code | TODO | TODO | TODO |
| Internal | Drafts, aggregate development results | TODO | TODO | TODO |
| Restricted | Raw records, identifiable data, secrets | TODO | No by default | No |

Unknown material is treated as restricted until classified by the owner.

## Repository boundaries

Describe where source code, data, experiment evidence, manuscripts, private machine configuration, and external storage live. Do not place real secrets in this document.

- TODO

## Where work may run

Fill in the rows used by this project. An approved destination for one activity can differ from that for another. Keep machine identities and credentials in the project's designated private configuration.

| Activity | Allowed execution location | Permitted inputs | Outputs and allowed destination |
| --- | --- | --- | --- |
| Editing and document review | TODO | TODO | TODO |
| Dependency checks, synthetic tests, and pilot | TODO | TODO | TODO |
| Full analysis and figures | TODO | TODO | TODO |
| Publication | TODO | TODO | TODO |

## Data descriptions and manuscript preferences

For consequential fields record what the source documentation says, how the reader interprets the field, and what was verified against the data. Include units, timing, missing values, and the version of any approved mapping. A changed mapping needs a new reference and a record of affected results.

A compact data note can use one row per consequential field:

| Field and source definition | Reader's interpretation | Verification, missingness, and remaining uncertainty |
| --- | --- | --- |
| Example: reference mass in grams, recorded after loading | Evaluation label for the corresponding load | Match on instrument and load ID. Count unmatched loads before computing accuracy. Check the recording time before considering any predictive use. |

Name the author's writing guide, manuscript source, preferred preview, and any convention for marking changes. For each revision identify the source version and protected passages. Keep private guides and paths in the appropriate project environment.

## Working commands

Add only commands that have been verified in this repository.

```text
Setup: TODO
Fast checks: TODO
Full checks: TODO
Build or render: TODO
```

## Resource limits

Record limits for compute time, paid services, external tools, and long-running experiments.

- TODO

## Collaboration and approvals

State who may approve scientific direction changes, data access, external actions, publication, and destructive operations.

- TODO

## Known unknowns

- TODO
