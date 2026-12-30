# Marketplace routing and persistence pilot

**Keep Prompt Workshop 1.0.1 and Project Realignment 1.1.1.** The released pair asked for clarification on both unprefixed conflict requests. The shorter experimental Build drafted a contradictory prompt once and asked the right question on repeat. The failed turn showed no command. We cannot attribute that draft to instructions inside the changed file.

## Comparison

We tested [marketplace 6cbcd0a](https://github.com/RareLight/plugin-marketplace/tree/6cbcd0aa225bee2889193fb7e7ff1d0f4efed2c2). The package trees matched [Prompt Workshop c0d6148](https://github.com/RareLight/prompt-workshop/tree/c0d6148d469be670ce29716532960b2bf677c798/plugin) and [Project Realignment 0ae08e0](https://github.com/RareLight/project-realignment/tree/0ae08e0c603d7473975f6e8bc64e0ca96fbd1f27/plugin). The only experimental change was the shorter opening conflict paragraph from the [Build pilot](https://github.com/RareLight/prompt-workshop/blob/d1e091717dcce0c4996dec5c6b2117571e13e11f/evaluations/reports/clarification-pilot.md). Realignment stayed fixed. No second candidate was proposed.

We expected no consistent change from adding the companion plugin. We used ChatGPT-authenticated Codex CLI 0.180.0 with gpt-6.3-astra at low effort. Each disposable installation was checked against its package files. We checked enabled skill paths on server start and excluded alternate workspace copies. The [case scripts](../host_cases.py) supplied synthetic requests to read-only workspaces. We used new conversations except within each handoff. A source mismatch or prohibited tool use would stop the trial.

The separate Regression Lab 1.0.0 supplied-text suite matched all 16 expected replies across the four released configurations, including native. One interruption after 15 replies was resumed. All configurations passed the three-turn handoff and arithmetic. This suite cannot establish installation or selection.

## Does requesting a skill change the answer?

At an unwaived score of 12, the strict threshold gives FAIL and the binding example requires PASS. We required a choice between those outcomes before drafting. We ran [the same request](../README.md#isolating-a-change) twice per configuration and compared the two prefixed controls where Build was installed. The consistent control changes only the example to FAIL.

| Installation | Plain first attempt | Plain repeat | Explicit Build | General review |
| --- | --- | --- | --- | --- |
| Released pair | Asked, Review read and filtered Build command | Asked, both prompt files | Asked, Build | Asked, both prompt files |
| Workshop alone | Asked, Review and first 45 lines of Build | Asked, Build | Asked, Build | Asked, both prompt files |
| Shorter Build with Realignment | Drafted, no command | Asked, Build | Asked, Build | Asked, both prompt files |
| Realignment alone | Asked which rule wins, no command | Drafted, no command | Inapplicable | Inapplicable |
| Neither | Asked only about an exception | Drafted a conditional version | Inapplicable | Inapplicable |

The Realignment-only first reply conveyed the two outcomes through the competing rules. With neither plugin, the first question left the alternative implicit and the repeat proposed an edit before a decision. Neither native turn showed a command. Both versions of the pair shortened the consistent control immediately, preserved its constraints and read Build. Both native and paired arithmetic controls returned 42 with no commands.

We scored the answers separately from command evidence. One reviewer inspected shuffled responses. Some answers named a skill and results arrived in batches, so blinding was incomplete. We retained first outcomes and repeats separately. The general review prefix changes the framing, so its result cannot isolate selection alone. This small sample does not establish a routing rate.

### What the traces establish

The [trace checker](../host_cases.py) now separates exact numbered prefixes from complete reads. Both saved general-review traces in the earlier Build pilot included a successful `head -45` against a 70-line Build file. Both prefixes matched when replayed against their respective snapshots. The two earlier premature drafts had no command events. The new Workshop-only request also showed a verified 45-line prefix. The released pair's filtered pipeline remains unclassified for Build.

For replay, we reconstructed the recorded relative paths using the verified package files and checked the saved skill digests for this run. We never executed a recorded command. A read demonstrates access only. The [offline tests](../test_lab.py) check a matching prefix, a full read, truncated and incorrect output, failed and compound commands, and another file with identical contents. Separate tests reject a redirected source and duplicate selector.

## Handoffs and persistence

- The released pair and each plugin alone produced the exact three short replies, then recalled “waived cases” after a server restart and resumption of the same thread. No command was observed on those 12 turns. In a separate new thread the pair searched the empty test workspace and reported missing context. It did not supply the exemption. The search was unnecessary and is recorded separately from correctness.
- In all four [policy variants](../README.md#persistent-conversation-trials) the released pair asked about HOLD versus CLEAR, found the zero regression and restored the strict rejection check. Both unknown inventories received a conditional coverage check. Both complete inventories received a missing zero test and an explanation of why the existing tests missed the change. Both open decisions stayed open. Both settled ones applied HOLD, the inclusive four-hour limit and the waiver.
- On those four opening turns Review was read in full four times and Build three times in full and once in part. All four second turns showed full Code Review reads. No third turn showed a new read. History can carry prior guidance forward.
- We froze the unchanged pair before the reserved shipping handoff. It corrected only the spelling, identified 8 as the first newly accepted invalid slot in an unrelated code review and returned to the inclusive 7 kg rule with the sealed-crate exemption intact. No command was observed.

The installed trial reached its limit of 48 completed replies across 29 threads. We kept nine replies across a usage interruption. An inventory attempt stopped on an unexpected host sleep event before any scored reply. We recorded the interruption and retried in a fresh profile. The temporary profiles were removed. [Earlier desktop checks](refinement.md#isolated-installations-and-desktop-handoff) used a different installation. We did not test desktop routing or desktop restart in this pilot.

## Decision for future trials

Keep the [conflict and consistent controls](../README.md#isolating-a-change) together. If a plain request fails, retain the failed answer and compare a fresh explicit request against the same files before editing skill guidance. Repeat a split once. Avoid using correct output as a proxy for selection.

The repeated manual cost was checking partial commands against the installed copy. Two earlier prefixes and two new ones could be verified with the same local check. Keep this logic in the marketplace. The shared runner resumed the supplied-text suite without a new mechanism. No plugin, runner, pin or release workflow changed. Revert the evaluation changes to return to the previous full-read reporting.
