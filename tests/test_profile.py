from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class TalariaProfileTests(unittest.TestCase):
    def test_required_distribution_files_exist(self):
        for relative_path in (
            "SOUL.md",
            "config.yaml",
            "distribution.yaml",
            "OPERATOR.example.md",
            "acceptance/SCENARIOS.md",
        ):
            self.assertTrue((ROOT / relative_path).is_file(), relative_path)

    def test_config_is_distribution_owned(self):
        manifest = (ROOT / "distribution.yaml").read_text()
        self.assertIn("version: 1.1.0", manifest)
        self.assertIn("  - SOUL.md\n", manifest)
        self.assertIn("  - config.yaml\n", manifest)
        self.assertIn("  - distribution.yaml\n", manifest)

    def test_openrouter_is_optional(self):
        manifest = (ROOT / "distribution.yaml").read_text()
        openrouter_block = manifest.split("- name: OPENROUTER_API_KEY", 1)[1]
        self.assertIn("required: false", openrouter_block)

    def test_tool_use_enforcement_covers_local_models(self):
        config = (ROOT / "config.yaml").read_text()
        self.assertIn("tool_use_enforcement: true", config)

    def test_capability_truth_and_operator_policy_are_present(self):
        soul = (ROOT / "SOUL.md").read_text()
        self.assertIn("## Capability truth", soul)
        self.assertIn("tools actually exposed", soul)
        self.assertIn("local/OPERATOR.md", soul)

    def test_absolute_refusal_language_was_removed(self):
        soul = (ROOT / "SOUL.md").read_text()
        readme = (ROOT / "README.md").read_text()
        manifest = (ROOT / "distribution.yaml").read_text()
        self.assertNotIn("You never publish, post,\n  send, or push directly.", soul)
        self.assertNotIn('or "which is better" calls', soul)
        self.assertNotIn("ten enforced rules", readme.lower())
        self.assertNotIn("ten enforced rules", manifest.lower())


if __name__ == "__main__":
    unittest.main()
