# RareLight Plugins

This [catalog](.agents/plugins/marketplace.json) installs the `plugin/` directory from each repository’s `main` branch. Follow a plugin name for usage instructions or open the package to inspect its manifest, artwork and skills.

| Plugin | Package | Skills | Validation |
| --- | --- | --- | --- |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop#readme) | [`plugin/`](https://github.com/RareLight/prompt-workshop/tree/main/plugin) | Build and review prompts | [Guide](https://github.com/RareLight/prompt-workshop/blob/main/evaluations/README.md) |
| [Project Realignment](https://github.com/RareLight/project-realignment#readme) | [`plugin/`](https://github.com/RareLight/project-realignment/tree/main/plugin) | Coordinate project, architecture, code and scope reviews | [Guide](https://github.com/RareLight/project-realignment/blob/main/evaluations/README.md) |

## ChatGPT workspace

The importing administrator’s GitHub account needs read access to this repository and both plugin repositories, including any private sources. In [Admin](https://admin.openai.com/), choose **Plugins → Add → Import marketplace**.

| Field | Value |
| --- | --- |
| Source | `https://github.com/RareLight/plugin-marketplace` |
| Path | Leave empty |
| Branch | `main` |

Authorize GitHub access and check both import results. In the workspace, verify **Available** and **On install** where applicable. ChatGPT manages these settings separately from the catalog. Updates sync daily. For an immediate refresh, select the marketplace under **Plugins → Marketplaces** and choose **Sync now**. See [OpenAI’s import guide](https://learn.chatgpt.com/docs/enterprise/plugin-management).

On web, desktop and iOS, select the same workspace and install each plugin from Plugins. In separate new chats, type `@` and select the workspace plugin by display name. Check these examples on each client.

- **Prompt Workshop** — “Build a prompt that summarizes field notes in three bullets and marks unknown dates.” Expect a reusable prompt.
- **Project Realignment** — “Review this Python diff for a regression. The minimum score is inclusive. The check changed from `score >= 80` to `score > 80`.” Expect the boundary case at 80 and a regression test.

## Local Codex

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin list --marketplace rarelight --available --json
```

Install either plugin by its catalog ID.

```sh
codex plugin add prompt-workshop@rarelight
codex plugin add rl-project-realignment@rarelight
```

## Maintenance

Publish each package in its own repository first. For a new plugin, add a `git-subdir` entry with its manifest name, GitHub URL, `./plugin` path, branch, policy and category. Verify that `plugin/plugin.json`, `plugin/skills/` and all referenced assets are present on GitHub. Keep evaluation tools outside the installable directory. Review sync results after each release.
