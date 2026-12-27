"""Offline tests using a disposable Git repository and a fake GitHub release API."""
import json
import os
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from publish import build_commit, git, version
from release import release


REPO = "RareLight/project-realignment"
NAME = "project-realignment"
FOLDER = f"plugins/{NAME}"


class PublishTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        env = patch.dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull,
                         GIT_AUTHOR_NAME="Test", GIT_COMMITTER_NAME="Test",
                         GIT_AUTHOR_EMAIL="test@example.invalid", GIT_COMMITTER_EMAIL="test@example.invalid")
        env.start()
        self.addCleanup(env.stop)
        git("init", "-q")
        self.write(".agents/plugins/marketplace.json", json.dumps({"plugins": [{"name": NAME}]}))
        self.write("README.md", f"[0.9.2](https://github.com/{REPO}/tree/{'1' * 40}/plugin)\n")
        self.write("plugins/other/file", "unchanged")
        self.write(FOLDER + "/plugin.json", self.manifest("0.9.2"))
        self.write(FOLDER + "/obsolete", "removed upstream")
        self.base = self.commit()
        self.write("plugin/plugin.json", self.manifest("0.9.10"))
        self.write("plugin/skills/review/SKILL.md", "Review")
        self.source = self.commit()

    def manifest(self, number, name=NAME):
        return json.dumps({"name": name, "version": number, "repository": f"https://github.com/{REPO}",
                           "description": "Test", "extensions": {"com.openai": {"interface": {
                               "displayName": "Project Realignment"}}}})

    def write(self, path, data):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(data)

    def commit(self):
        git("add", ".")
        git("commit", "-qm", "Fixture")
        return git("rev-parse", "HEAD")

    def test_snapshot_retry_and_downgrade(self):
        first = build_commit(self.base, REPO, self.source, NAME)
        self.assertEqual(git("rev-parse", f"{first}:{FOLDER}"), git("rev-parse", f"{self.source}:plugin"))
        self.assertEqual(git("show", f"{first}:plugins/other/file"), "unchanged")
        self.assertIn(f"[0.9.10](https://github.com/{REPO}/tree/{self.source}/plugin)",
                      git("show", f"{first}:README.md"))
        self.assertIsNone(build_commit(first, REPO, self.source, NAME))
        self.write("plugin/plugin.json", self.manifest("0.10.0"))
        second = build_commit(first, REPO, self.commit(), NAME)
        self.assertIsNone(build_commit(second, REPO, self.source, NAME))
        self.assertEqual(git("status", "--porcelain"), "")

    def test_reject_invalid_inputs(self):
        for value in ("1.2", "0.09.1", "1.2.3-rc1", "1.2.3/other"):
            with self.assertRaises(ValueError):
                version(value)
        Path("plugin/link").symlink_to("plugin.json")
        with self.assertRaisesRegex(ValueError, "regular"):
            build_commit(self.base, REPO, self.commit(), NAME)

    @patch("release.gh")
    def test_rename_uses_previous_repository_version_and_new_tag(self, gh):
        old = "legacy-review"
        Path(FOLDER).rename(f"plugins/{old}")
        self.write(".agents/plugins/marketplace.json", json.dumps({"plugins": [{"name": old}]}))
        self.write(f"plugins/{old}/plugin.json", self.manifest("0.9.2", old))
        before = self.commit()
        release(before, self.base)
        gh.assert_not_called()
        sha = build_commit(self.base, REPO, self.source, NAME)
        gh.return_value = SimpleNamespace(returncode=1)
        release(before, sha)
        self.assertEqual([c.args[:2] for c in gh.call_args_list],
                         [("view", f"{NAME}-v0.9.10"), ("create", f"{NAME}-v0.9.10")])

    @patch("release.gh")
    def test_release_and_retry(self, gh):
        sha = build_commit(self.base, REPO, self.source, NAME)
        tag = f"{NAME}-v0.9.10"

        def fake(command, name, *args, **kwargs):
            self.assertEqual(name, tag)
            if command == "view":
                return SimpleNamespace(returncode=1)
            self.assertEqual(command, "create")
            self.assertEqual(args[1:3], ("--target", sha))
            with ZipFile(args[0]) as archive:
                self.assertEqual(set(archive.namelist()) - {p for p in archive.namelist() if p.endswith("/")},
                                 {"plugin.json", "skills/review/SKILL.md"})
                self.assertEqual(archive.read("skills/review/SKILL.md"), b"Review")

        gh.side_effect = fake
        release(self.base, self.base)
        gh.assert_not_called()
        release(self.base, sha)
        self.assertEqual(gh.call_count, 2)
        gh.side_effect = None
        for draft, commands in [(False, ["view"]), (True, ["view", "upload", "edit"])]:
            gh.reset_mock()
            gh.return_value = SimpleNamespace(returncode=0, stdout=json.dumps({
                "targetCommitish": sha, "isDraft": draft}))
            release(self.base, sha)
            self.assertEqual([c.args[0] for c in gh.call_args_list], commands)
