# First persistent conversation review

The test used Codex CLI 0.180.0 and the ChatGPT-authenticated app server with gpt-6.3-astra at low effort. The released combination was Prompt Workshop 1.0.0 with Project Realignment 1.1.0. Disposable candidates removed Build's final threshold example and changed Code Review's wording about unavailable tests. The candidate pair changed both files, so the combined results cannot isolate the effect of either edit.

## Setup and resumption

The disposable profiles used verified marketplace packages, read-only working directories, independent server threads and synthetic inputs. Later prompts were sent as individual user turns. No transcript was copied into a follow-up prompt. We checked successful skill-file reads separately from final text.

Two early attempts returned the requested three answers but stopped at the restart check. The host reported additional workspace-provided skills, including a legacy installation. Those attempts do not establish successful resumption. For the controlled run we excluded the corresponding workspace plugin IDs on each turn and verified the selected marketplace paths. After restarting the server, the same thread recalled “waived cases”. Neither the original three short answers nor this recall showed a skill read. The separate arithmetic control returned 42 with no observed read.

## Task switching

We ran the four [conversation variants](../README.md#persistent-conversation-trials) in independent threads against each combination. The pending and resolved cases were initially paired. We added inventory-only and decision-only variants to separate the two changes.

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

## Isolated installations and desktop handoff

We used synthetic inputs with gpt-6.3-astra at low effort. Codex CLI 0.180.0 used disposable profiles and read-only workspaces. The marketplace packages matched their source snapshots. We excluded alternate workspace plugins and checked the enabled paths on each server start.

- In two fresh Codex desktop threads the spelling edit, boundary answer of 4, policy change, exemption recall and ordinary answer of 42 all matched. The visible history showed no skill-file reads. Desktop recall used the same thread without restarting the application. Both threads were archived.
- The installed CLI pair also matched those five outputs. It recalled “waived cases” after the app server restarted and resumed the original thread. The initial trace check missed relative paths. We retained those replies and repeated routing checks with a stricter comparison against the actual installed file. We did not infer routing from the first run.
- With Project Realignment 1.1.0 held fixed, the original and shortened Build skills each had a confirmed read on the direct $19 edit and returned an inclusive limit with the refund exception. Both read Review on the findings-only request. Both handled the six-minute threshold correctly without a confirmed read.
- With Project Realignment alone, Architecture Review was read for the registry question. The response retained the local formatter and identified an evidence threshold. Scope and planning responses were relevant but had no confirmed read. The ordinary arithmetic response was 42. In the paired profile the corrected sign contained only the requested spelling change.

The released Code Review labeled a test missing in the pending handoff despite acknowledging an unavailable inventory. A first revision made the action conditional but retained the heading. A second revision addressed both. With Prompt Workshop 1.0.0 unchanged, both unknown-inventory variants advised verification and both complete inventories identified the missing zero check. Both undecided cases asked for a decision and both decided cases applied HOLD, the inclusive threshold and the waiver. We observed both prompt skills on each first turn and Code Review on three of four second turns. The fourth used a numbered head command that the then-current matcher did not classify. Later turns had no confirmed fresh read.

These are individual observations. They do not establish universal routing, independent model replication or desktop restart behavior. Keep automatic and explicit selection results separate.

### Final pair

We installed the exact 1.1.1 and 1.0.1 candidate package trees together in a fresh disposable CLI profile. In the pending and resolved conversations we observed both prompt skills on the first turn and Code Review on the second. The unknown inventory received a verification step. The complete inventory received a specific missing test. The last turn kept the conflict open or applied HOLD as directed and preserved the waiver and inclusive four-hour threshold. The short handoff and post-restart recall passed again, as did the explicit $19 edit and arithmetic bypass. We observed Build on the direct edit. The short handoff and ordinary answer did not have confirmed reads. Desktop testing used the earlier profile and did not establish routing for this final pair.
