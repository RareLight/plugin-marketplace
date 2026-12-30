# Plugin Marketplace decisions

Draft for the historical review pilot. Use the topic heading as the permanent link. The reports contain the trial details.

## Skill selection and partial file reads

**2026-12-28 · Adopted** — Record answer quality independently of command evidence. Keep verified prefixes separate from full reads in the [trace checker](evaluations/host_cases.py). Counting only full reads hid genuine access to part of the instructions.

- **Current.** A correct answer cannot establish skill selection. A file read shows access but cannot establish that the model followed the guidance.
- **Conditional.** The [routing pilot](evaluations/reports/routing.md#what-the-traces-establish) verified numbered prefixes against the tested CLI installations. The [trace controls](evaluations/test_lab.py) accept an exact requested prefix and reject a truncated full-file command. The [desktop comparison](evaluations/reports/desktop.md#results-by-conversation) also verified four full reads from complete command outputs. The automatic conflict answer had no visible command.
- **Reconsider when** a host changes its trace format or exposes stronger selection evidence. Check a verified read, an identical file at another path and a failed read before interpreting new traces. Preserve earlier results under their original definitions.

### 2026-12-28 Earlier full-read rule

**Superseded for partial evidence.** The [earlier checker](https://github.com/RareLight/plugin-marketplace/blob/6cbcd0aa225bee2889193fb7e7ff1d0f4efed2c2/evaluations/host_cases.py) left partial reads unverified to avoid crediting another installation or truncated output. Two earlier general-review commands actually returned the requested first 45 of 70 Build lines. The [revised rule](#2026-12-28-prefix-verification) accounts for that evidence separately.

### 2026-12-28 Prefix verification

**Current.** [`read_evidence`](evaluations/host_cases.py) supplements the [earlier full-read metric](#2026-12-28-earlier-full-read-rule). Verify the installed path, successful exit and exact expected output of a literal `cat` or numbered `head`. Only a matching prefix from `head` counts as a verified partial read. A filtered pipeline remains unclassified. `observed_reads` still returns full reads only. The old checker stripped surrounding whitespace, so compare like definitions before combining results.

**Conditional.** In the [F18 comparison](evaluations/reports/routing.md#does-requesting-a-skill-change-the-answer) the released pair asked for clarification twice. The shorter Build drafted on the first plain request without a command and asked on repeat with a verified read. All explicit Build requests asked and showed a Build read. The two [earlier premature drafts](https://github.com/RareLight/prompt-workshop/blob/d1e091717dcce0c4996dec5c6b2117571e13e11f/evaluations/reports/clarification-pilot.md#installed-checks) also had no command events in the [replayed traces](evaluations/reports/routing.md#what-the-traces-establish). The cause remains unresolved. Preserve the initial answer, then try the [explicit and consistent controls](evaluations/README.md#isolating-a-change) before proposing a skill edit.

## Handoff continuity and desktop restart

**2026-12-28 · Retained** — For Prompt Workshop 1.0.1 and Project Realignment 1.1.1, use the [short handoff](evaluations/README.md#persistent-conversation-trials) for recall, the longer variants for policy and coverage, and a new thread for leakage. Check enabled sources again after restarting.

| Evidence | Supported conclusion |
| --- | --- |
| [Early CLI attempts](evaluations/reports/refinement.md#setup-and-resumption) | **Historical.** The trial began with Workshop 1.0.0 and Realignment 1.1.0. Extra workspace copies interrupted two restart checks. Preserve the initial replies and exclude those attempts from restart conclusions. The isolated retry recalled the exemption. |
| [Released pair and each plugin alone](evaluations/reports/routing.md#handoffs-and-persistence) | **Conditional.** In Codex CLI 0.180.0 the three installations recalled “waived cases” after server restart in the original thread. No commands appeared on those 12 turns. The paired fresh thread searched the empty workspace and reported missing context. Recall does not identify a selected skill. |
| [Earlier desktop profile](evaluations/reports/refinement.md#isolated-installations-and-desktop-handoff) | **Historical.** Same-thread recall worked without a restart. Visible history lacked read evidence. |
| [Desktop restart verification](evaluations/reports/desktop.md#restart-verification) | **Conditional.** On ChatGPT 26.1218.102019, build 49173, the original thread recalled the exemption after a confirmed application restart. The fresh thread tested before restart reported missing context. No command was observed on either recall question. |

**Reconsider when** the host, package pair or source configuration changes. Verify the installed pair against the marketplace files on both sides of the restart. Compare recall before and after a real restart with the same question in a new thread. Record an unavailable trace separately from an incorrect reply.

### Preserving a changed rule

**2026-12-28 · Conditional** — Retain the [label and pause conversations](evaluations/reports/meaning.md) alongside the short handoff. The [source comparison](https://github.com/RareLight/regression-lab/blob/35768b7bf8281ca204546660fd73d087836a6c7e/MODEL_COMPARISON.md#results-by-task) exposed a lost threshold and added actions even when shorter edits passed. This narrows the answer-quality claim. The earlier restart evidence still concerns recall on those specific hosts.

Recheck the long conversations when either companion or the model changes. A stale cutoff and a dropped waiver have distinct consequences. Preserve both in the [offline handoff check](evaluations/test_lab.py) and check the actual host separately for a release.

## Automatic selection under conflicting examples

**2026-12-29 · Retained** — Keep the catalog and both plugin descriptions. The [matched comparison](evaluations/reports/selection.md) found correct explicit answers and variable automatic results. The initial paired miss had no observed read and both automatic retries succeeded. Reopen on repeated failures with evidence identifying which guidance ran or with stronger host instrumentation.
