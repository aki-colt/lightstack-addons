import copy
import unittest
from jsonschema import ValidationError
from validate import ROOT, changes, read, validate


class Checks(unittest.TestCase):
    def test_examples(self):
        data = read(ROOT / "examples/index.json")
        self.assertEqual(len(validate(data, True)), 2)
        with self.assertRaises(ValueError):
            validate(data)

    def test_bad_metadata(self):
        for field, value in [
            ("ID", "../path"), ("Type", "shell"), ("Version", "v2"),
            ("Package", {"URL": "bad", "SHA256": "123"}),
            ("API", ">=2.0.0 <1.0.0"), ("Permissions", ["network.host-allowlist"]),
            ("Capabilities", ["source.search"]), ("Script", "exec"),
        ]:
            example = read(ROOT / "examples/index.json")
            example["Entries"][0][field] = value
            with self.assertRaises((ValueError, ValidationError), msg=field):
                validate(example, True)

    def test_immutable_version(self):
        data = read(ROOT / "examples/index.json")
        old = validate(data, True)
        new = copy.deepcopy(old)
        new[next(iter(new))]["Changes"] = "new package"
        with self.assertRaises(ValueError):
            changes(old, new)
        data["Entries"].append(data["Entries"][0])
        with self.assertRaises(ValueError):
            validate(data, True)
