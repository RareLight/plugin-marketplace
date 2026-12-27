"""Create an installable ZIP and GitHub Release for each published version increase."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

from publish import git, manifest, version


def archive(tree, path):
    git("archive", "--format=zip", f"--output={path}", tree)
    with ZipFile(path) as package:
        files = {p for p in package.namelist() if not p.endswith("/")}
        if package.testzip() or files != set(git("ls-tree", "-r", "--name-only", tree).splitlines()):
            raise ValueError("ZIP inventory or integrity mismatch")


def gh(*args, check=True):
    return subprocess.run(["gh", "release", *args], check=check, text=True,
                          stdout=subprocess.PIPE, stderr=None if check else subprocess.PIPE)


def packages(sha):
    catalog = json.loads(git("show", f"{sha}:.agents/plugins/marketplace.json"))
    for entry in catalog["plugins"]:
        name = entry["name"]
        yield manifest(f"{sha}:plugins/{name}", name)


def release(before, sha):
    # Each source repository publishes one package. Its ID and directory can change together.
    previous = {p["repository"]: p["version"] for p in packages(before)}
    for plugin in packages(sha):
        name = plugin["name"]
        folder = f"plugins/{name}"
        old = previous[plugin["repository"]]
        new = plugin["version"]
        if version(new) <= version(old):
            continue
        tag = f"{name}-v{new}"
        title = plugin["extensions"]["com.openai"]["interface"]["displayName"]
        notes = f"{plugin['description']}\n\n[Package](https://github.com/RareLight/plugin-marketplace/tree/{sha}/{folder})"
        with tempfile.TemporaryDirectory() as tmp:
            asset = Path(tmp) / f"{tag}.zip"
            archive(f"{sha}:{folder}", asset)
            existing = gh("view", tag, "--json", "isDraft,targetCommitish", check=False)
            if existing.returncode == 0:
                record = json.loads(existing.stdout)
                if record["targetCommitish"] != sha:
                    raise ValueError(f"{tag} already targets another commit")
                if record["isDraft"]:
                    gh("upload", tag, str(asset), "--clobber")
                    gh("edit", tag, "--draft=false")
                continue
            gh("create", tag, str(asset), "--target", sha,
               "--title", f"{title} {new}", "--notes", notes)
            print(f"Released {tag}")


if __name__ == "__main__":
    release(os.environ["BEFORE"], os.environ["GITHUB_SHA"])
