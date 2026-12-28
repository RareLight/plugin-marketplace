# RareLight Plugins

This [catalog](.agents/plugins/marketplace.json) bundles both plugins so the plugin manager can load their descriptions, publisher details and icons before installation. Each version links to the source commit used for that package.

| Plugin | Version | Installable package | Best for | Validation |
| --- | --- | --- | --- | --- |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop#readme) | [1.0.1](https://github.com/RareLight/prompt-workshop/tree/c0d6148d469be670ce29716532960b2bf677c798/plugin) | [`prompt-workshop`](plugins/prompt-workshop/) | Building prompts from examples, refining drafts and diagnosing failed outputs | [Guide](https://github.com/RareLight/prompt-workshop/blob/main/evaluations/README.md) |
| [Project Realignment](https://github.com/RareLight/project-realignment#readme) | [1.1.1](https://github.com/RareLight/project-realignment/tree/0ae08e0c603d7473975f6e8bc64e0ca96fbd1f27/plugin) | [`project-realignment`](plugins/project-realignment/) | Reviewing scope, architecture and code, then testing whether changes help | [Guide](https://github.com/RareLight/project-realignment/blob/main/evaluations/README.md) |

## Which plugin should I use?

| Your goal | Choose | What to expect |
| --- | --- | --- |
| Turn examples into a reusable prompt or shorten a draft without losing exceptions | Prompt Workshop · Build | A copyable prompt that preserves the requested rules |
| Find out why a prompt failed before editing it | Prompt Workshop · Review | Findings and suggested checks. The original draft stays intact. |
| Decide what a project must support or review a design or patch | Project Realignment · Scope, Architecture or Code Review | A focused assessment of requirements, tradeoffs or regressions |
| Determine whether several changes together fixed a problem | Project Realignment · Coordinator | A focused check for routine work or an [adversarial comparison](https://github.com/RareLight/project-realignment#when-to-compare-alternatives) when a decision warrants it |

Prompt Workshop proposes tests for the resulting prompt. Project Realignment can run permitted project checks with the host's tools. A review leaves your files unchanged unless you authorize edits.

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

- **Prompt Workshop** — “The model returned the code 009 but the imported record shows 9. Diagnose only.” Expect a check of the import step before any prompt rewrite.
- **Project Realignment** — “Our export test compares row counts. Would it catch a missing record replaced by a duplicate? Review only.” Expect a counterexample and a check of IDs and occurrence counts.

## Local Codex

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin list --marketplace rarelight --available --json
```

Install either plugin by its catalog ID.

```sh
codex plugin add prompt-workshop@rarelight
codex plugin add project-realignment@rarelight
```

Check the installed versions with `codex plugin list --marketplace rarelight --json`, then open a fresh chat. To update, run `codex plugin marketplace upgrade rarelight` and repeat the install command for the plugin you want.

For local development, register the individual source checkout instead. See [Prompt Workshop](https://github.com/RareLight/prompt-workshop#local-development) or [Project Realignment](https://github.com/RareLight/project-realignment#local-development).

**Upgrading Project Realignment from 0.x?** Version 1.0.0 changes the package and skill IDs. Remove the old plugin before refreshing, then install `project-realignment@rarelight` and update saved prompts. See the [migration steps and selectors](https://github.com/RareLight/project-realignment#moving-from-0x).

## Maintenance

Edit each plugin in its own repository. To publish, increase the stable `MAJOR.MINOR.PATCH` version in `plugin/plugin.json`, update the README and changelog, and push to `main`. A push with multiple commits publishes the version at the tip. Each plugin has its own version sequence.

1. The source workflow validates the package and runs its tests. Pull requests, other branches and unchanged versions skip publishing.
2. A separate job uses the plugin’s marketplace deploy key to run [the publisher](.github/scripts/publish.py). It checks the source commit against the source repository’s `main` history, copies the exact `plugin/` Git tree and updates the version link above. A concurrent update triggers a retry against the new marketplace tip. An equal or older version leaves the catalog intact.
3. The [marketplace workflow](.github/workflows/release.yml) tests the release scripts and publishes a [GitHub Release](https://github.com/RareLight/plugin-marketplace/releases) with an installable ZIP. The tag and filename include the plugin ID and version, for example [`project-realignment-v1.1.0.zip`](https://github.com/RareLight/plugin-marketplace/releases/download/project-realignment-v1.1.0/project-realignment-v1.1.0.zip). The ZIP opens directly to `plugin.json`, `assets/` and `skills/`.

If the source checks or publication fail, fix the problem and run the source package workflow manually on `main`. It revalidates the current commit and publishes only if its version exceeds the marketplace copy. If the catalog updated but the ZIP failed, rerun the failed marketplace push run. Existing published releases are skipped and a matching draft can resume. Refresh the marketplace and check the installed version after publication.

Each source repository stores a different SSH private key in its `MARKETPLACE_DEPLOY_KEY` Actions secret. Each corresponding public key has write access to this entire marketplace repository. Keep access to both repositories’ workflow files restricted. Rotate each key separately and revoke its marketplace deploy key when retiring a publisher.

Run `python3 -B -m unittest discover -s .github/scripts -v` for offline publication tests. The manual marketplace workflow runs those tests without releasing anything.

## License

Both packages are distributed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).

## Integration checks

See the [offline catalog checks and opt-in cross-plugin comparisons](evaluations/README.md). The framework is a development dependency. Published plugin archives contain only their own package files.
