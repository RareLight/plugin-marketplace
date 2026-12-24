# RareLight Plugins

This [catalog](.agents/plugins/marketplace.json) bundles both plugins so the plugin manager can load their descriptions, publisher details and icons before installation. Each version links to the source commit used for that package.

| Plugin | Version | Installable package | Skills | Validation |
| --- | --- | --- | --- | --- |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop#readme) | [0.9.2](https://github.com/RareLight/prompt-workshop/tree/17161b3c1f56cfe968ed82279d67342abb41956c/plugin) | [`prompt-workshop`](plugins/prompt-workshop/) | Build and review prompts | [Guide](https://github.com/RareLight/prompt-workshop/blob/main/evaluations/README.md) |
| [Project Realignment](https://github.com/RareLight/project-realignment#readme) | [0.9.2](https://github.com/RareLight/project-realignment/tree/1e8f241754b2c3ba4d48a64ea37cf654a3b7f25e/plugin) | [`rl-project-realignment`](plugins/rl-project-realignment/) | Coordinate project, architecture, code and scope reviews | [Guide](https://github.com/RareLight/project-realignment/blob/main/evaluations/README.md) |

## ChatGPT desktop

When adding a marketplace by Git URL, use `https://github.com/RareLight/plugin-marketplace`. The marketplace contains both packages. Refresh an existing marketplace after a release. Before installation, check for the teal terminal and bulb on Prompt Workshop and the purple compass on Project Realignment. Both listings should identify RareLight and link to the project and privacy notice.

## ChatGPT workspace

The importing administrator’s GitHub account needs read access to this repository. In [Admin](https://admin.openai.com/), choose **Plugins → Add → Import marketplace**.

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

To refresh an existing catalog, run `codex plugin marketplace upgrade rarelight`. Repeat the install command to update a local copy.

## Maintenance

Edit and test each plugin in its own source repository. This marketplace contains release copies. Publishing a new source commit alone leaves the catalog unchanged.

After pushing the release, use a clean source checkout at the published commit. From the marketplace root, export only its tracked `plugin/` files. For example, adjust the path below for your Prompt Workshop checkout.

```sh
repo="../Plugins/Prompt Workshop"
name="prompt-workshop"
git -C "$repo" rev-parse HEAD
git -C "$repo" archive HEAD:plugin | tar -xf - -C "plugins/$name"
git add -- "plugins/$name"
git -C "$repo" rev-parse HEAD:plugin
git rev-parse "$(git write-tree):plugins/$name"
```

The last two commands must print the same Git tree ID. If files were removed upstream, inspect the differences and remove only the obsolete copies before staging again. Update the version and commit link above. Keep catalog paths local to this repository so previews can read the package assets.

Verify both listings before installation, then install and check the versions and skills. Commit the verified packages and documentation together. Review workspace sync results after publishing.

## License

Both packages are distributed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
