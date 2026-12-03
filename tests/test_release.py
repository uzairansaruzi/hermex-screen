import json
import re
import unittest
from pathlib import Path

import hermex_screen

ROOT = Path(__file__).resolve().parent.parent


class ReleaseTests(unittest.TestCase):
    def test_every_version_file_agrees(self):
        manifest = json.loads((ROOT / "dashboard" / "manifest.json").read_text())
        plugin_yaml = re.search(r"^version:\s*(\S+)$", (ROOT / "plugin.yaml").read_text(), re.M).group(1)
        self.assertEqual({hermex_screen.VERSION, manifest["version"], plugin_yaml}, {hermex_screen.VERSION})

    def test_the_release_pointer_names_a_version_and_a_full_commit(self):
        release = json.loads((ROOT / "release.json").read_text())
        self.assertRegex(release["version"], r"^\d+\.\d+\.\d+$")
        self.assertRegex(release["commit"], r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
