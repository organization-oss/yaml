# Architecture

The target shape is 37 public repositories: applications, games, one repository
per language or format, and the profile.

## Repositories

| Domain | Repos | Role |
| --- | ---: | --- |
| applications | 5 | `devops`, `lottery`, `news`, `stocks`, `wiki`; each owns `data/` and `schemas/` |
| games | 3 | `crosswords`, `logic-grid`, `sudoku` |
| contracts | 5 | `graphql`, `json`, `protobuf`, `sql`, `wit` |
| packages | 24 | one reference per language or format, including `html`, `css`, `kotlin`, `yaml` |
| meta | 1 | `gardusi-gustavo` |
| private | 1 | operator-only, no automation |

Total: 38 public repositories plus `private`. The `database-*`, `dashboard-*`,
`contract-*`, `package-*`, and `workflow-*` prefixes are retired. See
[the rename map](rename-map.md).

## Three event classes

| Class | Trigger | Lives in |
| --- | --- | --- |
| Pull request | `pull_request` | each repo, pointer to `yaml@release/v1` |
| Release | `release` | each repo, pointer to `yaml@release/v1` |
| Agent | `issue_comment` with `/agent` | each repo, pointer to `yaml@release/v1` |

No scheduled workflow is enabled. The templates exist; the schedules do not.

## Credentials

- **SSH** for the operator: clone, push, tags, workflow files.
- **`GITHUB_TOKEN`** for every workflow, scoped to the repository that runs it.
- **No PAT, no GitHub App, no cross-repo token.**

Consequences:

- a bot-created PR does not trigger `pull_request` CI;
- cross-repo work is a human action, coordinated by an issue;
- template updates are **pull-based**: each repo checks `yaml` and opens a PR in
  itself.

## Update flow (designed, not enabled)

```text
yaml/release/v1
        │  raw fetch, public, no auth
        ▼
repo experimental update (workflow_dispatch, not enabled)
        │  compare pr/release callers, branch, commit, push
        ▼
pull request in the same repo (GITHUB_TOKEN)
        ▼
caller PR in the same repo (human merges)
```

The caller is `templates/experimental/update.yml`. It has **no `schedule:`** and is
not distributed; it only runs when a human dispatches it.

## Central repositories

| Repo | Responsibility |
| --- | --- |
| `yaml` | reusable workflows, caller templates, sync and scaffold tools |
| `markdown` | documentation templates, community health files |
| `json` | governance inventory, policy, workspace manifest, OpenAPI |
| `shell` | shell tooling and agent guardrail blocks |

## Known gaps

- `cpp` has three failing algorithm tests.
- `package-ui` is the only repository still waiting for deletion.
- The prefix removal is complete. Six scaffolded language repositories still need to be created in the GitHub UI.
- Ruleset application requires the UI; SSH cannot change repository settings.
