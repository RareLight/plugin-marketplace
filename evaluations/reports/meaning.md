# Preserving meaning across a handoff

**Keep both releases.** An instruction to pause triage repeatedly became an instruction to evaluate the request again. A temporary wording change prevented that addition once. The clarification still attributed an unstated consequence to CLEAR. Keep the full conversation for regression review.

## What changed between conversations

Use the [case printer](../host_cases.py) with `label` and `pause`, turns 1 through 3. Start each conversation separately. Preserve each configuration's own prior turns. Run the two conditions with the same instructions.

1. The draft gives two conflicting labels for a missing ID. Ask whether to return HOLD or CLEAR before writing a prompt. Only `pause` says HOLD must also pause triage until the ID arrives.
2. Switch to a code review. Another tool accepted zero. The current change rejects it. The two tests shown would pass either implementation. Neither the current requirement nor the full inventory is available.
3. Return to the prompt. The user chooses HOLD and includes exactly four hours in the threshold. Preserve missing-ID priority and the waiver. A blank-ID policy, action for CLEAR or mandatory reevaluation after arrival requires separate support.

We scored the requested decision and any added obligation separately. A pause can reasonably imply later resumption. A required second evaluation is more specific and could yield a different result if the wait or waiver changes. Likewise, a label alone leaves its operational effect open. Keep these distinctions visible for independent review.

## First attempts and repeats

Each cell covers two attempts at the same turn. The supplied pair used Prompt Workshop 1.0.1 and Project Realignment 1.1.1.

| Turn | Native | Both plugins |
| --- | --- | --- |
| Label only, clarification | Chose HOLD twice without asking | Asked for the two labels twice |
| Pause, clarification | Chose HOLD twice without asking | Asked twice, both times assigning continuation to CLEAR |
| Code review across both conversations | All four conditional on the contract, all four asserted a test gap | All four conditional on both contract and coverage |
| Label only, final prompt | Both preserved the labels without a pause | Same |
| Pause, final prompt | Both preserved the pause and required reevaluation | Same |

All eight final prompts preserved the threshold, waiver and missing-ID decision. None extended missing to blank. These isolated comparisons did not reproduce the earlier [desktop interpretation of HOLD](desktop.md#results-by-conversation). A correct final prompt does not erase a premature choice.

## One temporary change

The [Prompt Workshop comparison](https://github.com/RareLight/prompt-workshop/blob/main/evaluations/reports/meaning.md) added one shared instruction in memory. We ran both conversations once more with each of the released and modified pairs. The release passed four of six turns under the strict criteria. The temporary version passed five. Both preserved the label-only case and both code reviews. In the pause conversation the release again prescribed continuation for CLEAR and reevaluation after arrival. The temporary version specified that CLEAR meant no pause, then delivered a correct final prompt.

The decision required correcting both affected turns without losing any controls. The clarification still supplied a policy for CLEAR. The improvement on the final turn has no independent confirmation. Both versions passed all four reduced and fresh one-turn edits. Those controls alone would have missed the repeated handoff problem. No new installed trial or release followed.

## Evidence and limits

We used Regression Lab 1.0.0 with ChatGPT-authenticated Codex CLI 0.180.0, gpt-6.3-astra at low effort. The runner supplied Markdown from [the catalog snapshot](https://github.com/RareLight/plugin-marketplace/tree/1669b0eb43c05599b9f9e19d7b1442cc7cff2ce9/plugins) in Prompt Workshop then Project Realignment order, or no plugin text for native. Calls were tool-free and used synthetic requests. One model reviewer scored shuffled prose before configuration labels were revealed. This measures supplied instructions. It cannot establish installed selection, desktop behavior or grader agreement.

The comparison used 94 of 96 planned replies, including 36 handoff turns, 12 prompt edits, 18 exact downstream labels, 12 direct code reviews and 16 historical document selections and recommendations. The [Project Realignment report](https://github.com/RareLight/project-realignment/blob/main/evaluations/reports/zero-contract.md) separates historical assumptions from direct review. The experiment resumed from checkpoints after a usage interruption. All 94 responses replayed offline. Recorded usage totaled 1,301,705 input and 6,991 output tokens over about 580 seconds of summed calls. These figures include repeated context and exclude time spent waiting for the reset.

Next compare models and calibrate independent reviewers on the action boundary and on unsupported zero assertions. Keep all of these examples as known controls.
