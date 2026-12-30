"""Validate discovery metadata without downloading or executing add-ons."""
import json
from pathlib import Path
import re
import sys
import unicodedata
from jsonschema import Draft202012Validator

ROOT = Path(__file__).parent


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate key")
    return result


def read(path):
    data = path.read_bytes()
    if len(data) > 256 * 1024:
        raise ValueError("oversized index")
    return json.loads(data.decode("utf8"), object_pairs_hook=unique)


SCHEMA = read(ROOT / "schema.json")
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA)


def version(value):
    return tuple(map(int, value.split(".")))


def validate(index, example=False):
    VALIDATOR.validate(index)
    result = {}
    for entry in index["Entries"]:
        key = entry["ID"]
        if key in result:
            raise ValueError("duplicate ID")
        result[key] = entry
        for field in ("API", "LightStack"):
            first, end = entry[field][2:].split(" <")
            if version(first) >= version(end):
                raise ValueError("empty compatibility range")
        for field, rule in SCHEMA["properties"]["Entries"]["items"]["properties"].items():
            if rule.get("type") == "string":
                text = entry[field]
                if not text.strip() or len(text.encode()) > rule["maxLength"] or any(
                    unicodedata.category(c) in {"Cf", "Cc"} for c in text
                ):
                    raise ValueError("invalid " + field)
        for field in ("Package", "Preview", "Icon"):
            asset = entry[field]
            if re.search(r"\s", asset["URL"]) or ".." in asset["URL"].split("/"):
                raise ValueError("invalid artifact path")
            if not example and (len(set(asset["SHA256"])) == 1 or not asset["URL"].startswith("https://")):
                raise ValueError("published entries require pinned URLs and real digests")
    return result


def changes(old, new):
    for key in old.keys() & new.keys():
        a, b = old[key], new[key]
        if (a["Type"], a["Repository"]) != (b["Type"], b["Repository"]):
            raise ValueError("identity change")
        if a != b and version(b["Version"]) <= version(a["Version"]):
            raise ValueError("expected a newer version")


if __name__ == "__main__":
    entries = validate(read(ROOT / "index.json"))
    validate(read(ROOT / "examples/index.json"), example=True)
    if len(sys.argv) > 1:
        changes(validate(read(Path(sys.argv[1]))), entries)
    print("Validated catalog and examples")
