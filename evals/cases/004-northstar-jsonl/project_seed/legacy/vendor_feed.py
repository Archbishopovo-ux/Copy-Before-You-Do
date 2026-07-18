import json


def load_feed(path):
    # Legacy pre-v0.3 parser. Kept for old support bundles.
    with open(path, "r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]
