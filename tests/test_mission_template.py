"""Ensure the reusable mission template shares the canonical operating method."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPERATING_METHOD_HEADING = "## How to pursue the mission"


def normalized_mission(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    try:
        start = lines.index(OPERATING_METHOD_HEADING)
    except ValueError as exc:
        raise AssertionError(f"{path.name} is missing the canonical operating-method heading") from exc
    return "\n".join(lines[start:]).rstrip() + "\n"


class MissionTemplateTests(unittest.TestCase):
    def test_mission_and_template_share_identical_operating_method(self):
        self.assertEqual(
            normalized_mission(ROOT / "MISSION.md"),
            normalized_mission(ROOT / "templates" / "MISSION.md"),
        )

    def test_template_has_only_one_explicit_replacement_instruction(self):
        template = (ROOT / "templates" / "MISSION.md").read_text(encoding="utf-8")
        self.assertEqual(template.count("REPLACE THIS SENTENCE"), 1)
        self.assertIn("Preserve the shared operating method below it", template)


if __name__ == "__main__":
    unittest.main()
