from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "scripts" / "validate_distribution.py"
SPEC = importlib.util.spec_from_file_location("talaria_validator", VALIDATOR_PATH)
assert SPEC is not None and SPEC.loader is not None
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class DistributionTests(unittest.TestCase):
    def test_all_distribution_checks_pass(self) -> None:
        self.assertEqual(len(validator.validate()), 7)

    def test_fable_rules_remain_exactly_ten(self) -> None:
        soul = validator.read("SOUL.md")
        definitions = [line for line in soul.splitlines() if line.startswith("- **D")]
        self.assertEqual([line.split()[1].removeprefix("**D") for line in definitions], [str(i) for i in range(1, 11)])

    def test_action_laws_are_separate_and_complete(self) -> None:
        soul = validator.read("SOUL.md")
        definitions = [line for line in soul.splitlines() if line.startswith("- **A")]
        self.assertEqual([line.split()[1].removeprefix("**A") for line in definitions], [str(i) for i in range(1, 6)])

    def test_action_receipt_has_one_status_line(self) -> None:
        skill = validator.read("skills/verified-action-loop/SKILL.md")
        self.assertEqual(skill.count("STATUS: VERIFIED | BLOCKED | PARTIAL"), 1)


if __name__ == "__main__":
    unittest.main()
