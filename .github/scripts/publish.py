"""Publish a validated plugin tree from its main branch without running source code."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


def git(*args, data=None, env=None):
    return subprocess.check_output(["git", *args], input=data, env=env, text=True).strip()


def version(value):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", value):
        raise ValueError(f"Expected MAJOR.MINOR.PATCH, got {value!r}")
    return tuple(map(int, value.split(".")))


def manifest(tree, name):
    plugin = json.loads(git("show", f"{tree}/plugin.json"))
    if plugin["name"] != name:
        raise ValueError(f"Expected plugin {name}")
    version(plugin["version"])
    return plugin


def update_link(readme, repository, old, new, sha):
    url = f"https://github.com/{repository}/tree/"
    pattern = rf"\[{re.escape(old)}\]\({re.escape(url)}[0-9a-f]{{40}}/plugin\)"
    result, count = re.subn(pattern, f"[{new}]({url}{sha}/plugin)", readme)
    if count != 1:
        raise ValueError(f"Expected one {repository} version link in README.md")
    return result


def build_commit(base, repository, sha, name):
    folder = f"plugins/{name}"
    current = manifest(f"{base}:{folder}", name)
    source = manifest(f"{sha}:plugin", name)
    old, new = current["version"], source["version"]
    if version(new) <= version(old):
        print(f"{name} {new} does not advance marketplace version {old}. Skipping.")
        return None
    if source["repository"] != f"https://github.com/{repository}":
        raise ValueError("Unexpected source repository")
    tree = git("rev-parse", f"{sha}:plugin")
    if any(not line.startswith("100644 blob ") for line in git("ls-tree", "-r", tree).splitlines()):
        raise ValueError("Expected regular, non-executable plugin files")
    readme = update_link(git("show", f"{base}:README.md") + "\n", repository, old, new, sha)

    # Use a separate Git index so removed files disappear and the checkout stays untouched.
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
        git("read-tree", base, env=env)
        git("rm", "-qrf", "--cached", "--", folder, env=env)
        git("read-tree", f"--prefix={folder}/", tree, env=env)
        blob = git("hash-object", "-w", "--stdin", data=readme)
        git("update-index", "--cacheinfo", f"100644,{blob},README.md", env=env)
        result = git("write-tree", env=env)
    if git("rev-parse", f"{result}:{folder}") != tree:
        raise ValueError("Marketplace package differs from the validated tree")
    return git("commit-tree", result, "-p", base, "-m", f"Publish {name} {new} from {repository}@{sha}")


def publish(repository, sha):
    names = {"RareLight/prompt-workshop": "prompt-workshop",
             "RareLight/project-realignment": "rl-project-realignment"}
    name = names[repository]
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Invalid source commit")
    git("fetch", "--no-tags", f"https://github.com/{repository}.git", "refs/heads/main")
    git("merge-base", "--is-ancestor", sha, "FETCH_HEAD")
    for attempt in range(3):
        git("fetch", "--no-tags", "origin", "refs/heads/main")
        base = git("rev-parse", "FETCH_HEAD")
        commit = build_commit(base, repository, sha, name)
        if not commit:
            # Exercise the deploy key during a manual no-op run without updating a ref.
            git("push", "--dry-run", "origin", f"{base}:refs/heads/main")
            return
        # Never force push. Rebuild on the new tip if another release won the race.
        try:
            git("push", "origin", f"{commit}:refs/heads/main")
            print(f"Published {name} at {commit}")
            return
        except subprocess.CalledProcessError:
            if attempt == 2 or git("ls-remote", "origin", "refs/heads/main").split()[0] == base:
                raise


if __name__ == "__main__":
    publish(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_SHA"])
