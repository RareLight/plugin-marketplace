"""Print a single synthetic turn for installed-host testing. No model calls."""
import argparse

import lab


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
