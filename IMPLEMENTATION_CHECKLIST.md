# Plugin Marketplace implementation checklist

The draft register separates [skill access](DECISIONS.md#skill-selection-and-partial-file-reads) from [conversation continuity and desktop restart](DECISIONS.md#handoff-continuity-and-desktop-restart).

**Completed pilot.** The [routing report](evaluations/reports/routing.md) records the installed comparisons, interruptions and decision to retain both released packages. Use the [Regression Lab plan](https://github.com/RareLight/regression-lab/blob/main/IMPLEMENTATION_CHECKLIST.md) for matched comparisons. Keep installation, routing evidence, persistent conversations and publication checks in the marketplace.

## 1. Freeze the comparison

- [x] Review the [previous handoffs](evaluations/reports/refinement.md). Define protected behavior, unacceptable side effects, stop conditions and limits on repeats. Reserve a fresh handoff before tuning. Treat previously observed requests as regression controls.
- [x] Record source commits, marketplace revision, package trees, installed versions, enabled selectors and host settings. Verify the installed files against the tested sources. Exclude duplicate skill sources from disposable profiles.
- [x] Start with the released pair. Change one plugin at a time while keeping its companion fixed, then test the proposed pair. Use each plugin alone and a no-plugin control to isolate interactions. Reuse identical requests and settings where the host permits.

## 2. Check offline controls and source comparisons

- [x] Run the [catalog and integration checks](evaluations/README.md) for inventory, source paths, selector collisions and coexistence. Challenge the checker with a wrong source, an ambiguous selector and a valid control.
- [x] Verify [trace classification](evaluations/host_cases.py) against a successful installed read, a different path with the same filename, partial output and a failed command. Leave unobserved selection unresolved.
- [x] Use the shared runner for authorized supplied-text comparisons. Preserve first outcomes, matched repeats and missing evidence. Keep the source results separate from installed behavior.

## 3. Observe installed behavior

- [x] Run [single-turn cases](evaluations/README.md#isolating-a-change) in fresh conversations. Separate explicit selection, automatic selection opportunities and ordinary requests. Record answer quality, observed file reads and unintended actions independently.
- [x] Run the [persistent handoff](evaluations/README.md#persistent-conversation-trials). Start with a prompt edit, switch to code review and return to the prompt. Vary unknown versus complete test inventories and pending versus settled policy decisions. Check that the boundary and exception survive.
- [x] Check recall in the same thread, after an actual host restart and in a fresh unrelated thread. Distinguish continuity from leakage. Record CLI and desktop evidence separately, including unavailable traces or untested restart behavior. Use authorized synthetic sessions and clean up only those test sessions.
- [x] Minimize failures by changing one package or host condition. Repeat consequential differences within budget. Route skill defects to the source project, integration faults to this repository and reproducible shared execution faults to Regression Lab.

## 4. Verify the decision

- [x] Freeze the candidate pair and verify it with the reserved handoff. If the example informs an edit, replace it before independent confirmation. Add a minimal regression and a nearby valid control to the appropriate local suite or host procedure.
- [x] Record a sanitized matrix of package identities, host, outcome, observed selection, persistence, limitations and decision. Share repeated procedural costs with the framework review. Keep raw traces and review keys private.
- [x] Verify the offline job needs no model login or publication credentials. Run release simulations for affected changes. For any approved release, compare published trees and ZIP contents with the tested source commits and record rollback revisions.

## Evidence and limits

The [case guide](evaluations/README.md) and [offline tests](evaluations/test_lab.py) cover matched requests, catalog faults and the difference between full, partial and unverified reads. The [pilot](evaluations/reports/routing.md#handoffs-and-persistence) reached 48 installed replies and the supplied-text suite completed 16. Only Build had a proposed edit. No second candidate, release or new ZIP comparison applied. The [earlier desktop evidence](evaluations/reports/refinement.md#isolated-installations-and-desktop-handoff) predates this pair.

## Stage 24 desktop verification

- [x] Match both enabled packages to the catalog before and after restart. Compare the same 12 requests in six conversations per host on desktop and the bundled CLI.
- [x] Verify application restart, original thread identity, correct recall and a separate fresh-thread control. Archive all six synthetic desktop threads.
- [x] Record [answer quality and observed reads](evaluations/reports/desktop.md) separately. Add [offline controls](evaluations/test_lab.py) for desktop output truncation and the restart questions. Leave the unobserved automatic selection unresolved.

On interruption, record the last completed configuration and next decision here. Keep private run and session identifiers under `evaluations/runs/`. Recheck package identities before resuming.

## Stage 25 — Preserve meaning across a handoff

- [x] Add [label and pause conversations](evaluations/host_cases.py) with an identical intervening review. Score clarification, repair, test advice and the final edit separately.
- [x] Repeat the affected contrast and compare one temporary change with the released pair. [Retain the handoff and both releases](evaluations/reports/meaning.md). Leave cross-model transfer and independent adjudication for Stage 26.

## Stage 32 — Selection and workflow interactions

- [x] Compare four isolated profiles, repeat automatic and explicit splits and inspect the installed desktop pair. Archive only the authorized test threads.
- [x] Preserve the [retention handoff and fresh control](evaluations/host_cases.py). Check the answer and visible file access independently.
- [x] [Retain the pair](evaluations/reports/selection.md). Unobserved access leaves the cause open. Reuse the earlier restart evidence only for the earlier trial.
