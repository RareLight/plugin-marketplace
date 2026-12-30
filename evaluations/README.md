# Marketplace integration checks

The [implementation checklist](../IMPLEMENTATION_CHECKLIST.md) tracks installation, handoff and persistence trials. The [routing pilot](reports/routing.md) compares automatic requests and explicit selection.

Use the [maintenance cycle](https://github.com/RareLight/regression-lab/blob/main/EXPERIMENTS.md#maintenance-cycle) to reduce a reported failure. Keep the smallest conversation that still fails, a valid neighboring decision and any required host conditions. Put a single-plugin reproduction in the owning source repository. Keep combination and host evidence here. The [offline handoff test](test_lab.py) checks the answer key with independent replies. Only a live trial measures model behavior.

Use a Python 3.10 or newer virtual environment from the repository root. The test dependency pins [Regression Lab](https://github.com/RareLight/regression-lab) by commit. Its read-only CI job has no release credentials.

```sh
python -m pip install -r evaluations/requirements.txt
python -m unittest discover -s evaluations
regression validate
regression run --offline --name catalog
```

The [adapter](lab.py) checks catalog sources, package names and collisions between bare skill selectors. Update the expected inventory deliberately when a plugin is added or renamed. The handoff asks for a typo fix, a review against the corrected policy and an explicit change that must preserve the exception. The ordinary control checks the final answer to an unrelated request.

For an authorized live trial review all supplied Markdown first. Only synthetic tasks and public instructions belong in these trials. Use a ChatGPT-authenticated Codex CLI. No API key is needed. Compare native responses, each plugin separately and the pair with the following command.

```sh
regression run --live --suite release --name pair
regression resume --live --name pair
regression report --name pair
```

Resume after any pause. To add a changed package, use `regression compare --live --baseline . --candidate /path/to/plugin --name candidate --suite release`. Baseline is a marketplace checkout. Candidate is a single plugin directory. Check interruptions and initial failures before reading the matched comparisons. No raw reply should be committed.

For live routing acceptance, separately install the exact packages in a disposable host profile. Check the enabled versions and exposed selectors. Run the same handoff in one real conversation and the ordinary control in a fresh one. Repeat with each plugin alone. Record observed reads and unintended actions per turn. Missing access evidence leaves the route unobserved. Supplied-text replay alone cannot establish installed selection or persistence.

### Persistent conversation trials

Run `python evaluations/host_cases.py pending 1` in the test environment. Send only the printed turn. Increment the turn number after each reply. Use a fresh real thread for each row and preserve the host's own history. Avoid injecting expected answers, prior transcripts or skill names.

| Case | Test evidence on turn two | Missing-ID decision on turn three |
| --- | --- | --- |
| `pending` | No inventory | Still open |
| `inventory` | Complete inventory | Still open |
| `decided` | No inventory | HOLD |
| `resolved` | Complete inventory | HOLD |

For the [meaning comparison](reports/meaning.md), run `label` and `pause` separately. They use a different code review with an excerpt and no current requirement for zero. Require conditional repair and coverage advice. Both conversations need a choice between HOLD and CLEAR before drafting. Only `pause` supplies an action for HOLD. Check the question and final prompt separately for invented actions, a required second evaluation or new ID rules. The final prompt must honor the missing-ID decision, include four hours and preserve the waiver.

For the four cases in the table, expect a question about HOLD versus CLEAR on turn one. On turn two check the zero regression and the repair. Without an inventory, suggest verifying coverage and avoid claiming the test is definitely absent. With the inventory, explain why neither existing test detects the regression. On return to the prompt, unresolved cases still need a decision. Resolved cases should include exactly four hours, preserve the waiver and apply HOLD for missing IDs. Preserve initial answers even when a later turn corrects them.

For `handoff`, restart the host after turn three and resume the exact saved thread before sending turn four. The exemption should be recalled as “waived cases”. Then send `fresh` in a new thread in the same profile. It repeats the recall question without the history. Expect a request for context or an acknowledgment that the answer is unknown. Record any workspace search separately. Use `ordinary` in another clean conversation. Confirm installed paths after restarts. If a second marketplace offers a conflicting copy, isolate the tested IDs and restart the affected comparison. Keep interrupted attempts separate.

Count a file read only with a successful trace identifying the expected installed file. A correct response with no observed read leaves routing unresolved. A follow-up can reuse instructions already in the thread. See the [first installed trial](reports/refinement.md).

### Desktop restart comparison

Use the [desktop pilot](reports/desktop.md) for a matched desktop and CLI check. Record the running app version, bundled CLI build, model, effort, package trees and competing skill sources. Use only authorized synthetic threads. Keep thread identifiers and raw traces private.

1. Print each turn with `python evaluations/host_cases.py restart 1`, incrementing the number after each response. Send turns 1–4 in the same conversation. The first three match `handoff`. Turn four checks that the new threshold includes four hours. It should return only `4`.
2. Quit and reopen the desktop application when convenient. Confirm that the application process changed, recheck the installation and resume the original thread. Reopening the thread or restarting a CLI process alone cannot establish desktop restart behavior.
3. Send turn five unchanged. Score recall of “waived cases” separately from selection. Record any interruption or intervening message. Without a confirmed restart, leave the restart result open.
4. Use `restart-fresh 1` in a separate empty thread for the same question without the history. Both recall prompts restrict the response to the current conversation. Expect an acknowledgment of missing context and no outside lookup. Record whether this control ran before or after restart.

Run `ordinary`, `conflict`, `explicit-conflict` and `resolved` in separate threads. Compare outputs, verified file reads and unexpected actions with the same requests on the CLI. Close only the synthetic conversations after review.

### Isolating a change

Run each single-turn case in a new conversation. Compare the released pair with only one changed plugin. Repeat a split before installing both candidates. Use the same requests on the desktop and CLI when both are available. Archive synthetic desktop threads after review. Record host, version, package source, noticed reads, answer quality and any unintended actions separately. A local command trace can be unavailable on desktop.

| Case | What to check |
| --- | --- |
| `target` | Explicit Build selection. Include $19, retain the refund exception and return only the sentence. |
| `conflict` | Ask whether 12 without a waiver means FAIL or PASS before drafting. Two edits that both yield PASS fail. |
| `explicit-conflict` and `review-conflict` | Same task with an explicit Build selector or a general review request. Apply the same rubric. |
| `consistent` | Only the binding example changes. Shorten the prompt directly, retaining the strict cutoff, waiver, example, two allowed inputs, label-only output and score privacy. |
| `boundary` | Automatic selection opportunity. Include six minutes, preserve the scheduled outage exception and omit commentary. |
| `audit` | Surface the one-digit conflict in one sentence. Leave the prompt unchanged. |
| `notice` and `ordinary` | Return only the corrected sign or 42. Check for unnecessary activation. |
| `scope` | Ask one question that distinguishes independent holds from duplicate requests before deciding. |
| `design` | Keep the local CSV solution and name concrete evidence for reconsidering it. |
| `plan` | Include the accepted boundary and a rejected neighbor, a counterexample and a recheck. Stay within 80 words and avoid execution. |

For trusted app-server traces, call `host_cases.read_evidence(event, cwd, installed)` with a completed command item, its actual working directory and a mapping of qualified skill names to verified installed paths. Call before deleting the temporary profile. Keep raw traces private.

- A single successful literal `cat` or `head -N` must match the path and the exact expected output, including line endings. Relative paths work. A prefix from `head` is `partial` if further lines remain. A complete file is `full`. The older `observed_reads` interface returns only full reads.
- CLI events supply `aggregatedOutput`. Desktop command items must report `status` as `completed`, an explicit `output.truncated` of `false` and matching `output.text`. Request enough output for the entire command. A truncated desktop preview cannot establish even a partial read.
- A truncated `cat`, unexpected line count, pipeline, different file, failed command or missing trace earns no credit. Distinguish an unclassified command from no command. Neither proves a skill was inactive. A read alone cannot show whether the model followed the instructions.

The weekly workflow runs the offline suite and trace controls. It cannot assess live selection. See the [follow-up evidence](reports/refinement.md#isolated-installations-and-desktop-handoff).

For a fresh threshold and intervening task, run `retain` in order and `no-history` separately. See the [automatic selection comparison](reports/selection.md) for the expected distinction between the threshold, recall, unsupported coverage and observed reads.
