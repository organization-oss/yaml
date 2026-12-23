# yaml

YAML workflow definitions for `organization-oss`. See [the repository map](docs/rename-map.md).

## Contents

| Path | Purpose |
| --- | --- |
| `.github/workflows/event-*.yml` | reusable event workflows pinned by consumers |
| `.github/workflows/event-agent.yml` | comment-driven agent workflow |
| `templates/event/` | caller templates copied into each repository |
| `docs/rulesets/` | ruleset templates |
| `scripts/` | tokenless sync and audit tools |

## Callers

Every consumer carries three flat callers:

```text
.github/workflows/event-pull-request.yml
.github/workflows/event-release.yml
.github/workflows/agent.yml
```

Pin the reusable workflows to `release/v1`:

```yaml
uses: organization-oss/yaml/.github/workflows/event-pull-request.yml@release/v1
```

## Governance

Governance manifests live in
[`json/governance/`](https://github.com/organization-oss/json/tree/main/governance).
Executable governance checks live in `shell/infra/scripts/governance/`.

## Profile

The organization profile is
[`organization-oss/.github`](https://github.com/organization-oss/.github).
