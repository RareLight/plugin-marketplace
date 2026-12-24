# RareLight Plugins

This [catalog](.agents/plugins/marketplace.json) points to independently maintained, skills-only plugins. Each entry follows the plugin repository’s `main` branch.

| Plugin | Installable directory | Skills |
| --- | --- | --- |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop/tree/main/dist/prompt-workshop) | `dist/prompt-workshop/` | Build and review prompts |
| [Project Realignment](https://github.com/RareLight/project-realignment/tree/main/plugin) | `plugin/` | Coordinate project, architecture, code and scope reviews |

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
codex plugin marketplace list
```

## Maintenance

Publish complete plugin packages in their own repositories. For a new plugin, add a `git-subdir` entry with its manifest name, GitHub URL, directory, branch, policy and category. Verify that the target contains the manifest, skills and all referenced files before merging. Review sync results after each release.
