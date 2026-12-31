# RareLight Plugins

**[Prompt Workshop](https://github.com/RareLight/prompt-workshop#readme)** helps you write or revise a prompt, compare drafts and figure out why you’re getting unexpected results.

**[Project Realignment](https://github.com/RareLight/project-realignment#readme)** reviews a software project with you. It helps you decide what still belongs, what needs fixing and how to tell whether a change helped.

## Which plugin should I use?

Suppose your export is missing a record, but the total is right.

- **Prompt Workshop** — “Here’s the prompt and a sample reply. Could the model leave out a record and still meet all the instructions? Review only.”
- **Project Realignment** — “Follow the records from import to export. Would our tests catch a missing ID if another one appeared twice?”

Prompt Workshop suggests tests you can run. Project Realignment can run checks with your project tools and leaves files alone unless you ask for edits. You can use either or both in ChatGPT and Codex.

| Package | Version and source | More information |
| --- | --- | --- |
| [Prompt Workshop](plugins/prompt-workshop/) | [1.0.3](https://github.com/RareLight/prompt-workshop/tree/25270bcc77c10b8ed539bc693c96d88c779520b3/plugin) | [Build and Review](https://github.com/RareLight/prompt-workshop#try-it) · [Privacy](https://github.com/RareLight/prompt-workshop/blob/main/PRIVACY.md) |
| [Project Realignment](plugins/project-realignment/) | [1.2.0](https://github.com/RareLight/project-realignment/tree/61bf7e83dc76ddefc8eb6906babea16ce1e47453/plugin) | [Choose a review](https://github.com/RareLight/project-realignment#choose-a-review) · [Privacy](https://github.com/RareLight/project-realignment/blob/main/PRIVACY.md) |

[Download ZIPs](https://github.com/RareLight/plugin-marketplace/releases) · [Marketplace catalog](.agents/plugins/marketplace.json)

## ChatGPT desktop

When adding a marketplace by Git URL, use `https://github.com/RareLight/plugin-marketplace`. If you’ve already added it, refresh it. Look for **RareLight** as the publisher and install the plugin you want.

## ChatGPT workspace

In [Admin](https://admin.openai.com/), choose **Plugins → Add → Import marketplace**. The administrator’s GitHub account needs read access.

| Field | Value |
| --- | --- |
| Source | `https://github.com/RareLight/plugin-marketplace` |
| Path | Leave blank |
| Branch | `main` |

Authorize GitHub, check both import results and verify **Available** and **On install** where applicable. For an immediate update, use **Plugins → Marketplaces → Sync now**. See [OpenAI’s import guide](https://learn.chatgpt.com/docs/enterprise/plugin-management).

On web, desktop or iOS, select the same workspace and install the plugin from **Plugins**. Start a new chat, type `@` and select it by name.

## Local Codex

Add the marketplace once and check what’s available.

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin list --marketplace rarelight --available --json
```

Run the line for each plugin you want.

```sh
codex plugin add prompt-workshop@rarelight
codex plugin add project-realignment@rarelight
```

Check versions with `codex plugin list --marketplace rarelight --json` and open a new chat. To update, run `codex plugin marketplace upgrade rarelight` and repeat the relevant install command.

Moving from Project Realignment 0.x? [Remove the old ID first](https://github.com/RareLight/project-realignment#moving-from-0x). For development, register the source checkout for [Prompt Workshop](https://github.com/RareLight/prompt-workshop#local-development) or [Project Realignment](https://github.com/RareLight/project-realignment#local-development).

## Maintenance

Make changes in the plugin’s source repository. Update `plugin/plugin.json`, the README and the changelog together. A higher version pushed to `main` triggers validation. The [publisher](.github/scripts/publish.py) copies the exact plugin tree and updates its version link here. The [release workflow](.github/workflows/release.yml) publishes the ZIP.

- **Catalog didn’t update?** Fix the failure and rerun the source package workflow on `main`. Only a newer version publishes.
- **Catalog updated but the ZIP is missing?** Rerun the failed marketplace workflow for that push. It can resume a matching draft. A manual marketplace run only tests the scripts.

Each source repository has a separate `MARKETPLACE_DEPLOY_KEY` with write access to this whole marketplace. Restrict workflow changes, rotate keys separately and revoke a retired publisher’s key.

Run `python3 -B -m unittest discover -s .github/scripts -v` for offline publication tests.

## Integration checks

See [how to test both plugins together](evaluations/README.md). You only need [Regression Lab](https://github.com/RareLight/regression-lab#readme) for development.

## License

Both plugins use the [GNU AGPL v3 only](LICENSE).
