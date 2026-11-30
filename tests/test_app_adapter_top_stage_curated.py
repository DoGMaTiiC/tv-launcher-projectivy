"""Top-stage curated Projectivy tiles only use real installed apps; no synthetic demos."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ADAPTER = ROOT / "launcher" / "app" / "src" / "main" / "java" / "com" / "gathin" / "tvhome" / "AppAdapter.java"


class TopStageCuratedTest(unittest.TestCase):
    def setUp(self):
        self.source = ADAPTER.read_text()

    def test_no_synthetic_showcase_tiles(self):
        self.assertNotIn("ShowcaseActivity", self.source)

    def test_smarttube_recognizes_stable_and_legacy_not_youtube(self):
        spec = self.source.split("private static final String[] SPEC_PKGS", 1)[1].split(";", 1)[0]
        self.assertIn("org.smarttube.stable", spec)
        self.assertIn("com.teamsmart.videomanager.tv", spec)
        self.assertNotIn("com.google.android.youtube.tv", spec)

    def test_curated_slots_skip_absent_apps(self):
        self.assertIn("if (real == null) continue;", self.source)

    def test_remaining_real_packages_appended_without_duplicate(self):
        self.assertIn("if (!used.contains(entry)) curated.add(entry);", self.source)


if __name__ == "__main__":
    unittest.main()
