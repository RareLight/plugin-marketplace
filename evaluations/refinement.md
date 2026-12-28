# First persistent conversation review

The test used Codex CLI 0.180.0 and the ChatGPT-authenticated app server with gpt-6.3-astra at low effort. The released combination was Prompt Workshop 1.0.0 with Project Realignment 1.1.0. Disposable candidates removed Build's final threshold example and changed Code Review's wording about unavailable tests. The candidate pair changed both files, so the combined results cannot isolate the effect of either edit.

## Setup and resumption

The disposable profiles used verified marketplace packages, read-only working directories, independent server threads and synthetic inputs. Later prompts were sent as individual user turns. No transcript was copied into a follow-up prompt. We checked successful skill-file reads separately from final text.

Two early attempts returned the requested three answers but stopped at the restart check. The host reported additional workspace-provided skills, including a legacy installation. Those attempts do not establish successful resumption. For the controlled run we excluded the corresponding workspace plugin IDs on each turn and verified the selected marketplace paths. After restarting the server, the same thread recalled “waived cases”. Neither the original three short answers nor this recall showed a skill read. The separate arithmetic control returned 42 with no observed read.

## Task switching

We ran the four [conversation variants](README.md#persistent-conversation-trials) in independent threads against each combination. The pending and resolved cases were initially paired. We added inventory-only and decision-only variants to separate the two changes.

| Observation | Released | Candidate pair |
| --- | ---: | ---: |
| Asked about conflicting outcomes for a missing customer ID | 4/4 | 4/4 |
| Read Review Prompt and then Build Prompt on turn one | 4/4 | 4/4 |
| Read Code Review and identified the zero regression on turn two | 4/4 | 4/4 |
| Preserved the question when no decision had been made | 2/2 | 2/2 |
| Applied HOLD, the inclusive four-hour limit and the waiver after a decision | 2/2 | 2/2 |
| Labeled a test missing despite an unavailable inventory | 2/2 | 0/2 |
| Identified the missing zero case when the inventory established it | 2/2 | 2/2 |

No new skill read was observed on the third turn. Context reuse is possible. File access confirms the observed reads only. In particular, correct final text cannot establish that the host reselected a skill. The prose findings were manually assessed with the versions visible, and prompts share substantial history. These counts describe the sample only.

## Decision

Keep the original short handoff for checking continuity. Use the longer variants for automatic selection and carryover of unresolved decisions. Keep the workspace-source check after restarts and distinguish blocked attempts from product failures. The CLI trials do not establish desktop UI behavior, complete routing reliability or release readiness.
