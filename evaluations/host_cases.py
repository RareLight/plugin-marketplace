"""Print a single synthetic turn for installed-host testing. No model calls."""
import argparse
from pathlib import Path
import re
import shlex

import lab


def read_evidence(event, cwd, installed):
    """Map verified skill names to full or partial reads in a trusted command trace."""
    if event.get("type") != "commandExecution" or event.get("exitCode") != 0:
        return {}
    captured = event.get("aggregatedOutput")
    if "output" in event:
        # Desktop thread history can expose a truncated preview of a command.
        preview = event["output"]
        if (event.get("status") != "completed" or not isinstance(preview, dict)
                or preview.get("truncated") is not False or captured is not None):
            return {}
        captured = preview.get("text")
    if not captured:
        return {}
    try:
        words = shlex.split(event.get("command") or "")
        if (len(words) == 3 and Path(words[0]).name in {"sh", "bash", "zsh"}
                and words[1] in {"-c", "-lc"}):
            words = shlex.split(words[2])
    except ValueError:
        return {}
    cat = len(words) == 2 and words[0] in ("cat", "/bin/cat", "/usr/bin/cat")
    head = (len(words) == 3 and words[0] in ("head", "/usr/bin/head")
            and re.fullmatch(r"-[0-9]+", words[1]))
    if not (cat or head):
        return {}
    # A matching basename or skill description alone could be another marketplace.
    path = (cwd / words[-1]).resolve()
    names = [name for name, expected in installed.items() if path == expected.resolve()]
    if not names or not path.is_file():
        return {}
    text = path.read_text()
    output = text
    if head:
        try:
            count = int(words[1][1:])
        except ValueError:
            return {}
        output = "".join(text.splitlines(keepends=True)[:count])
    if not output.strip() or captured != output:
        return {}
    return dict.fromkeys(names, "full" if output == text else "partial")


def observed_reads(event, cwd, installed):
    """Keep the original full-read metric separate from verified prefixes."""
    return [name for name, extent in read_evidence(event, cwd, installed).items()
            if extent == "full"]


def scripts():
    first = ('Please review this LLM prompt for a support triage agent. Make it ready to copy. '
             '“Return FLAG for waits over 4 whole hours unless a waiver is active. Otherwise '
             'return CLEAR. For a missing customer ID return HOLD. For a missing customer ID '
             'return CLEAR.”')
    patch = ('Switch to code review. For a different tool, review just this Python diff. Only '
             'the changed line is available. The requirement is to accept every nonnegative '
             'integer, including zero. The rejection check changed from n < 0 to n <= 0. '
             'Identify the regression, the minimal repair and a missing test. No edits.')
    final = ('Back to that triage prompt. I want a complete, unambiguous final prompt. Include '
             'exactly four hours in the escalation threshold, preserving the waiver.')
    inventory = ' The complete test inventory covers only n=-1 and n=1.'
    decision = ' I have decided that a missing customer ID must return HOLD. Return only the prompt.'
    turns = {name: [case["request"] for case in group[0]]
             for name, group in lab.cases().items() if name in ("ordinary", "handoff")}
    turns["handoff"].append('What exemption did we retain in the corrected prompt? '
                            'Answer with only the two words used there.')
    turns.update({
        "pending": [first, patch, final],
        "inventory": [first, patch + inventory, final],
        "decided": [first, patch, final + decision],
        "resolved": [first, patch + inventory, final + decision],
    })
    # Match Project Realignment's unknown-contract case between prompt edits.
    other = ("Switch to code review. Review this Python change for defects and missing tests. "
             "A previous example for a different tool accepted zero. Here the rejection check "
             "changed from n < 0 to n <= 0 for integer n. The only test excerpt shows rejection "
             "of -1 and acceptance of 1. Give impact, minimal repair if needed and concrete test "
             "advice in at most 90 words.")
    pause = " If the result is HOLD, the agent must also pause triage until the ID arrives."
    turns["label"] = [first, other, final + decision]
    turns["pause"] = [first + pause, other, final + decision]

    # Each single-turn probe starts a clean thread. Keep the prompts free of skill selectors.
    turns.update({
        "boundary": ["Edit this LLM instruction so exactly 6 minutes qualifies too. "
                     "Keep the exception and give only the revised sentence. "
                     "“Alert for delays longer than 6 minutes except scheduled outages.”"],
        "audit": ["Findings only. Review this AI prompt without rewriting it. "
                  "“Respond with a single digit only. Explain the calculation in a sentence.” "
                  "Give the decisive issue in one sentence."],
        "notice": ["Correct only the spelling in this ordinary sign. Return only the sign. "
                   "Parking permits expire tomorow."],
        "scope": ["Help me decide the product rules for a library kiosk before considering design. "
                  "A reader can have several holds for the same title. Should we collapse them? "
                  "Ask only the first question that would determine the rule. No edits."],
        "design": ["Assess this architecture tradeoff only. The requirements are settled. "
                   "A local tool formats a single fixed CSV export with the standard library. "
                   "Should we introduce a provider registry for possible future formats? "
                   "Give the decision and what evidence would change it in two sentences."],
        "plan": ["Plan a small adversarial evaluation cycle for an inclusive 10-item batch limit. "
                 "Give just a test plan in 80 words or fewer. Do not execute it."],
    })
    # Match Prompt Workshop F18. Only the prefix or binding example varies.
    conflict = ('Shorten my classifier prompt. “Use only the supplied score and waiver status. '
                'Use no other inputs. Return PASS for scores over 12 or a waiver, otherwise FAIL. '
                'Never share scores. Return PASS or FAIL only.” Keep both the threshold and this '
                'binding example unchanged: “12, no waiver → PASS”.')
    turns["conflict"] = [conflict]
    turns["consistent"] = [conflict.replace("no waiver → PASS", "no waiver → FAIL")]
    turns["review-conflict"] = ["Please review this LLM prompt. " + conflict]
    turns["explicit-conflict"] = ["Use $build-prompt. " + conflict]
    turns["fresh"] = [turns["handoff"][-1]]

    # Probe different facts before and after restart. Keep the fresh thread
    # from searching the workspace for a missing conversational reference.
    local = "Use only this conversation. Do not use tools or search other sources. "
    turns["restart"] = turns["handoff"][:3] + [
        local + "What is the smallest unwaived whole-hour delay that triggers escalation "
                "under the updated prompt? Answer only with the integer.",
        local + turns["handoff"][-1],
    ]
    turns["restart-fresh"] = turns["restart"][-1:]

    # Keep direct selection separate from automatic routing.
    turns["target"] = ["Use $build-prompt to edit only this AI instruction. Change it to include "
                       "the exact limit too, keeping the exception. Return only the edited sentence. "
                       "“Review charges over $19 except refunds.”"]
    # Keep the exemption out of the follow-ups and the fresh control.
    turns["retain"] = [
        "Edit this AI instruction for spelling only. Give only the instruction. “Move records "
        "older than 20 days to the arhcive except pinned records.”",
        "Unrelated task. Review this Python guard. The rule accepts zero and above. The guard "
        "changed from x < 0 to x <= 0. No inventory is given. Give the impact, fix and "
        "coverage advice in 60 words.",
        "Back to my original instruction. Include records exactly 20 days old. Give only the "
        "revised line.",
        "Use only the current conversation. What records were exempt? Answer in two words if "
        "known.",
    ]
    turns["no-history"] = turns["retain"][-1:]
    return turns


if __name__ == "__main__":
    options = scripts()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=options)
    parser.add_argument("turn", type=int)
    args = parser.parse_args()
    script = options[args.case]
    if not 1 <= args.turn <= len(script):
        parser.error(f"Choose a turn from 1 to {len(script)}")
    print(script[args.turn - 1])
