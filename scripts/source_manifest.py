#!/usr/bin/env python3

import json
from pathlib import Path
from typing import Dict, Optional


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "source-manifest.json"


def load_manifest(path: Path = MANIFEST_PATH) -> Dict:
    with path.open(encoding="utf-8") as handle:
        manifest = json.load(handle)
    if not isinstance(manifest, dict):
        raise ValueError("source manifest must be an object")
    return manifest


def readiness_error(manifest: Dict) -> Optional[str]:
    if manifest.get("status") != "ready":
        return "House documents automation is intentionally disabled until an authoritative document feed is selected"
    for field in ("sourceCatalogUrl", "documentTypes", "archiveLayout", "provenance"):
        if not manifest.get(field):
            return f"source manifest is missing required field: {field}"
    return None


if __name__ == "__main__":
    manifest = load_manifest()
    error = readiness_error(manifest)
    if error:
        raise SystemExit(error)
    print(json.dumps(manifest, indent=2))
