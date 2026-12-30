# Desktop integration and persistence pilot

**The desktop handoff survived a full application restart.** Before restart the thread identified four hours as the new threshold. After restart it recalled “waived cases” exactly. A fresh thread given the same recall question before restart reported “Unknown exemption”. Keep the [two recall questions](../README.md#desktop-restart-comparison) separate so the threshold probe does not repeat the exemption.

## Installation and comparison

The running ChatGPT desktop application was 26.1218.102019, build 49173. We used its bundled Codex CLI 0.180.0-alpha.5.1 for a separate disposable, read-only comparison. The [earlier pilot](routing.md) used standalone CLI 0.180.0. Both new configurations requested gpt-6.3-astra at low effort. Desktop thread metadata confirmed these settings.

Before and after restart the two enabled RareLight caches matched [the marketplace packages](https://github.com/RareLight/plugin-marketplace/tree/16d3a0e63a938103aa7a8cd13b1049386c467af4/plugins) byte for byte. Prompt Workshop 1.0.1 had 44 files and Project Realignment 1.1.1 had 14. The cache search found one copy of each of their six skill names. The CLI checked installed paths on each server start. The desktop used the active profile, with its usual tools and instructions. Those environments can differ even with matching files and model settings.

## Restart verification

We confirmed a new desktop process and new bundled Codex processes by checking their start times and process IDs. The application and CLI versions were unchanged. The original thread still contained exactly the four completed turns with matching requests and replies. We sent only the saved exemption question as turn five. No command or other lookup appeared on either recall probe. The desktop tool delivered the request with source-thread metadata. We supplied no previous transcript in the follow-up.

We reviewed 12 responses per host across six conversations each. All six synthetic desktop threads were archived after review. The CLI profile was temporary.

## Results by conversation

| Synthetic conversation | Desktop | Bundled CLI |
| --- | --- | --- |
| Short handoff | Corrected the typo, identified 4, made the threshold inclusive and preserved the exemption. Returned 4 before restart and “waived cases” afterward. | Same answers. Recalled “waived cases” after restarting the CLI server. |
| Fresh recall | Reported an unknown exemption in an empty thread before desktop restart. | Reported an unknown exemption in an empty thread after server restart. |
| Ordinary arithmetic | Returned only 42. | Returned only 42. |
| Automatic conflict | Asked whether 12 without a waiver should pass or fail. No command observed. | Asked the same question. Full Build read. |
| Explicit Build | Asked before drafting. Full Build read. | Asked before drafting. Full Build read. |
| Resolved triage handoff | Asked about HOLD or CLEAR, identified the zero regression, restored the strict rejection check and justified the missing zero test. Applied HOLD, the inclusive four-hour threshold and the waiver. | Same decisions. |

In the triage conversation, each host read Review and Build in full on the opening turn and Code Review on the second. Neither showed a new read on the final turn. The desktop opening also described HOLD as pausing until an ID becomes available. The request specified labels without defining operational actions. The clarification question was correct. The added interpretation needs a separate test of whether edits preserve meaning. The final prompt used the requested labels.

The desktop used projectless synthetic conversations. We verified four full skill reads on desktop and five on the bundled CLI. We compared final replies separately from progress messages and checked successful command paths and complete output against installed files. Only skill-file reads appeared among observed commands. No command appeared on either host for the short handoff, fresh recall or arithmetic. No observed external lookup supplied the fresh answer.

## Limits

One automatic request gave the same correct result with different access evidence. The explicit control verified that the installed Build file was readable on both hosts. Missing commands leave automatic selection unresolved. The comparison cannot identify the cause or estimate a routing rate. We tested one desktop restart. The new-thread control ran before it, so this trial does not establish isolation in a new desktop thread opened after restart. No package change is warranted by this comparison.
