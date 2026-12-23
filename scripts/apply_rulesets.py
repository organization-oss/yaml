#!/usr/bin/env python3
"""Audit or apply the standard main-protection ruleset for organization-oss.

Uses the active `gh auth login` session. The credential needs administration
access to the target repositories (the current account is an org admin).

Usage:

    python3 scripts/apply_rulesets.py --check
    python3 scripts/apply_rulesets.py --apply --yes
    python3 scripts/apply_rulesets.py --check --repo routine
    python3 scripts/apply_rulesets.py --apply --yes --repo routine
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
ORG = "organization-oss"
RULE = ROOT / "docs" / "rulesets" / "main.json"
NAME = "main-protection"


def gh(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], text=True, capture_output=True, timeout=120)


def repos(only: list[str]) -> list[str]:
    if only:
        return sorted(r if "/" in r else f"{ORG}/{r}" for r in only)
    result = gh(["repo", "list", ORG, "--limit", "200", "--json", "name", "--jq", ".[].name"])
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())
    return sorted(f"{ORG}/{name}" for name in result.stdout.split())


def normalize_ruleset(data: dict) -> dict:
    rules = []
    for rule in data.get("rules", []):
        item = {"type": rule.get("type")}
        if "parameters" in rule:
            params = rule["parameters"] or {}
            item["parameters"] = params
        rules.append(item)
    rules.sort(key=lambda r: r["type"])
    return {
        "name": data.get("name"),
        "target": data.get("target"),
        "enforcement": data.get("enforcement"),
        "conditions": data.get("conditions"),
        "bypass_actors": data.get("bypass_actors", []),
        "rules": rules,
    }


def existing_id(slug: str) -> int | None:
    result = gh([
        "api", f"repos/{slug}/rulesets",
        "--jq", f'.[] | select(.name=="{NAME}") | .id',
    ])
    if result.returncode != 0 or not result.stdout.strip():
        return None
    return int(result.stdout.strip().splitlines()[0])


def fetch(slug: str, rule_id: int) -> dict | None:
    result = gh(["api", f"repos/{slug}/rulesets/{rule_id}"])
    if result.returncode != 0:
        return None
    return json.loads(result.stdout)


def audit_one(slug: str, expected: dict) -> str:
    rule_id = existing_id(slug)
    if rule_id is None:
        return "missing"
    actual = fetch(slug, rule_id)
    if actual is None:
        return "unreadable"
    if normalize_ruleset(actual) == normalize_ruleset(expected):
        return "ok"
    return "drift"


def apply_one(slug: str, expected: dict) -> str:
    rule_id = existing_id(slug)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        handle.write(json.dumps(expected, indent=2) + "\n")
        filename = handle.name
    try:
        method = "PUT" if rule_id else "POST"
        path = f"repos/{slug}/rulesets/{rule_id}" if rule_id else f"repos/{slug}/rulesets"
        result = gh(["api", "-X", method, path, "--input", filename])
    finally:
        pathlib.Path(filename).unlink(missing_ok=True)
    if result.returncode != 0:
        return f"failed: {result.stderr.strip()[:160]}"
    return "updated" if rule_id else "created"


def main() -> int:
    parser = argparse.ArgumentParser(prog="apply_rulesets.py", description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--apply", action="store_true")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--repo", action="append", default=[])
    args = parser.parse_args()

    if args.apply and not args.yes:
        parser.error("--apply requires --yes")

    expected = json.loads(RULE.read_text(encoding="utf-8"))
    failures = 0
    for slug in repos(args.repo):
        try:
            if args.apply:
                status = apply_one(slug, expected)
                print(f"{slug:40} {status}")
                if status.startswith("failed"):
                    failures += 1
            else:
                status = audit_one(slug, expected)
                print(f"{slug:40} {status}")
                if status != "ok":
                    failures += 1
        except Exception as exc:  # noqa: BLE001
            print(f"{slug:40} error: {exc}")
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
