# Main protection rulesets

One standard ruleset for every active repository in `organization-oss`.

## Rules

| Rule | Value |
| --- | --- |
| Target | default branch (`~DEFAULT_BRANCH`) |
| Deletion | blocked |
| Non-fast-forward | blocked |
| Linear history | required |
| Pull request | required, **1 required approval**, dismiss stale |
| Merge method | squash only |
| Bypass actors | owner account (`gardusi-gustavo`), **pull requests only** |
| Bot approvals | never; the apps never approve, merge, or bypass |

CODEOWNERS is not required and is not inherited from `.github`. The main account
(`@gardusi-gustavo`) can bypass approval requirements only for pull requests and
merges PRs; the GitHub Apps are not bypass actors and never approve or merge.
Direct pushes, force pushes, and deletion remain blocked.

Organization-level rulesets require GitHub Team; on the current Free plan this
is applied per repository. `private` stays on `@gardusi-gustavo` and cannot use
rulesets on Free.

Files:

| File | Use |
| --- | --- |
| `main.json` | canonical ruleset for all organization-oss repositories |
| `main-no-checks.json` | identical fallback for repositories without CI |

## Apply

Rulesets are an **authenticated administration API**. Use the active `gh auth`
session with admin access to the organization; no PAT is required.

```bash
python3 scripts/apply_rulesets.py --check
python3 scripts/apply_rulesets.py --apply --yes
python3 scripts/apply_rulesets.py --check --repo routine
```

The script:

- lists every repository in `organization-oss` (or uses `--repo`);
- compares `main-protection` against `docs/rulesets/main.json`;
- exits non-zero in `--check` mode when a repo is missing the ruleset or drifts;
- creates or updates `main-protection` only with `--apply --yes`.

Run `--check` after creating a new repository and `--apply --yes --repo <name>`
when the ruleset is missing.

## Order

1. Merge pending branches first. A ruleset blocks direct pushes.
2. Apply rules everywhere.
3. From that point, every change goes through a pull request.

## Exceptions

- `private` is outside the organization and is not managed by this script.
