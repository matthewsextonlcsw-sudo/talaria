#!/usr/bin/env python3
"""Validate Talaria's distributable files without third-party dependencies."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    "SOUL.md",
    "config.yaml",
    "distribution.yaml",
    "skills/verified-action-loop/SKILL.md",
    "templates/OPERATOR.md",
)
REQUIRED_OWNED_PATHS = (
    "README.md",
    "SOUL.md",
    "distribution.yaml",
    "scripts/validate_distribution.py",
    "skills/verified-action-loop/",
    "templates/OPERATOR.md",
    "tests/test_distribution.py",
)


class ValidationError(AssertionError):
    """Raised when a distribution invariant is broken."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def read(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def manifest_scalar(manifest: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*[\"']?([^\n\"']+)", manifest)
    require(match is not None, f"distribution.yaml is missing {key!r}")
    return match.group(1).strip()


def check_required_files() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    require(not missing, f"missing required files: {', '.join(missing)}")


def check_manifest() -> None:
    manifest = read("distribution.yaml")
    require(manifest_scalar(manifest, "name") == "talaria", "manifest name must be talaria")
    version = manifest_scalar(manifest, "version")
    require(re.fullmatch(r"1\.1\.\d+", version) is not None, "version must be a 1.1.x release")
    require(
        manifest_scalar(manifest, "hermes_requires") == ">=0.12.0",
        "Hermes minimum version changed unexpectedly",
    )
    for path in REQUIRED_OWNED_PATHS:
        require(f"  - {path}" in manifest, f"distribution_owned is missing {path}")


def check_rule_identity() -> None:
    soul = read("SOUL.md")
    for number in range(1, 11):
        marker = f"**D{number} "
        require(soul.count(marker) == 1, f"expected exactly one D{number} rule definition")
    for number in range(1, 6):
        marker = f"**A{number} "
        require(soul.count(marker) == 1, f"expected exactly one A{number} law definition")
    require("verified-action-loop" in soul, "SOUL must route state-changing work to the action skill")


def check_action_skill() -> None:
    skill = read("skills/verified-action-loop/SKILL.md")
    require(skill.startswith("---\n"), "action skill must start with YAML frontmatter")
    require("name: verified-action-loop" in skill, "action skill name is wrong")
    for heading in (
        "## 1. Understand",
        "## 2. Plan",
        "## 3. Authorize",
        "## 4. Act",
        "## 5. Inspect and prove",
        "## 6. Report the receipt",
    ):
        require(skill.count(heading) == 1, f"action skill is missing {heading}")
    for field in ("STATUS:", "TARGET:", "CHANGED:", "PROOF:", "RECOVERY:", "ARTIFACTS:", "BLOCKER:"):
        require(field in skill, f"receipt is missing {field}")


def check_operator_template() -> None:
    template = read("templates/OPERATOR.md")
    for heading in (
        "## Start-of-session truth",
        "## Allowed without another approval",
        "## Approval required",
        "## Never do",
        "## Completion receipt",
    ):
        require(heading in template, f"operator template is missing {heading}")


def tracked_files() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [line for line in result.stdout.splitlines() if line]


def check_secret_boundaries() -> None:
    files = tracked_files()
    forbidden_names = {".env", "auth.json", "state.db", "state.db-shm", "state.db-wal"}
    bad_names = [path for path in files if Path(path).name in forbidden_names or path.startswith("local/")]
    require(not bad_names, f"forbidden private files are tracked: {', '.join(bad_names)}")

    token_patterns = {
        "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
        "assigned API key": re.compile(r"(?m)^[A-Z][A-Z0-9_]*(?:API_KEY|TOKEN|SECRET)=\S+"),
        "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    }
    for path in files:
        candidate = ROOT / path
        if not candidate.is_file():
            continue
        try:
            content = candidate.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in token_patterns.items():
            require(pattern.search(content) is None, f"possible {label} in {path}")


def check_readme_honesty() -> None:
    readme = read("README.md")
    require("Cannot guarantee" in readme, "README must state the probabilistic-model limit")
    require("action loop" in readme.lower(), "README must explain the action loop")
    require("python3 scripts/validate_distribution.py" in readme, "README must document validation")


CHECKS = (
    check_required_files,
    check_manifest,
    check_rule_identity,
    check_action_skill,
    check_operator_template,
    check_secret_boundaries,
    check_readme_honesty,
)


def validate() -> list[str]:
    passed: list[str] = []
    for check in CHECKS:
        check()
        passed.append(check.__name__)
    return passed


def main() -> int:
    try:
        passed = validate()
    except (OSError, subprocess.SubprocessError, ValidationError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"PASS: {len(passed)} checks")
    for name in passed:
        print(f"  - {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
