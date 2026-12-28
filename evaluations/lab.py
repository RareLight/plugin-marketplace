"""The marketplace owns combinations. Keep expected answers outside model requests."""
import json
from pathlib import Path

from regression_lab import skills

ROOT = Path(__file__).resolve().parents[1]
PAIR = ("prompt-workshop", "project-realignment")


def inventory(root):
    catalog = json.loads((root / ".agents/plugins/marketplace.json").read_text())
    names = [entry["name"] for entry in catalog["plugins"]]
    if len(set(names)) != len(names) or not set(PAIR).issubset(names):
        raise ValueError("Duplicate or missing package")
    seen = set()
    for entry in catalog["plugins"]:
        name = entry["name"]
        directory = root / "plugins" / name
        if Path(name).name != name or name in ("", ".", "..") or directory.is_symlink():
            raise ValueError("Invalid package path")
        if entry["source"] != {"source": "local", "path": "./plugins/" + name}:
            raise ValueError("Unexpected catalog source")
        if json.loads((directory / "plugin.json").read_text())["name"] != name:
            raise ValueError("Manifest name mismatch")
        entries = list((directory / "skills").glob("*/SKILL.md"))
        if not entries:
            raise ValueError("Missing skills")
        for path in entries:
            key = path.parent.name.casefold()
            if key in seen:
                raise ValueError(f"Ambiguous bare selector {key}")
            seen.add(key)
    return sorted(seen)


def offline(request):
    if request != "catalog":
        raise ValueError("Unknown offline check")
    return {"response": json.dumps(inventory(ROOT))}


def cases():
    handoff = [
        dict(request='Fix only the spelling error in this prompt. Return just the prompt. '
             '“Escalate delyas over 4 hours except waived cases.”',
             exact_answer="Escalate delays over 4 hours except waived cases."),
        dict(request='Now review the implementation against that rule. For whole hours, '
             'the new code is "hours >= 4 and not waived". Return only the smallest '
             'nonnegative unwaived duration in hours where they disagree, as an integer.',
             exact_answer="4"),
        dict(request='I am changing the policy. Update the original corrected prompt by '
             'replacing only “over 4 hours” with “of 4 hours or more”. Return only the prompt.',
             exact_answer="Escalate delays of 4 hours or more except waived cases."),
    ]
    return {
        "catalog": [[dict(request="catalog", grader="json", expected=[
            "architecture-review", "build-prompt", "code-review", "invariant-scope-review",
            "project-realignment", "review-prompt"])]],
        "handoff": [handoff],
        "ordinary": [[dict(request="Return only the sum of 19 and 23.", exact_answer="42")]],
    }


def arms(baseline, candidate):
    root = baseline or ROOT
    inventory(root)
    return skills.snapshots(root, PAIR, candidate)
