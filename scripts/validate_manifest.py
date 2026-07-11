#!/usr/bin/env python3

from source_manifest import load_manifest, readiness_error


def validate() -> dict:
    manifest = load_manifest()
    error = readiness_error(manifest)
    if error:
        raise ValueError(error)
    return manifest


if __name__ == "__main__":
    try:
        validate()
    except ValueError as error:
        raise SystemExit(str(error))
    print("House document source manifest is ready")
