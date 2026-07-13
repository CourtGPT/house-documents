import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from source_manifest import load_manifest, readiness_error  # noqa: E402


class ManifestTest(unittest.TestCase):
    def test_current_manifest_is_explicitly_not_ready(self):
        manifest = load_manifest()
        self.assertEqual(manifest["status"], "planned")
        self.assertTrue(readiness_error(manifest))

    def test_ready_manifest_requires_source_contract(self):
        path = Path(self.id().replace(".", "-") + ".json")
        try:
            path.write_text(json.dumps({"status": "ready"}), encoding="utf-8")
            self.assertIn("sourceCatalogUrl", readiness_error(load_manifest(path)))
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
