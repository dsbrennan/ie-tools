import json
import unittest
from pathlib import Path

from bson import BSON, Int64


class BlankStructureTest(unittest.TestCase):
    def test_empty_model(self):
        root = Path(__file__).resolve().parent
        template = root / "pbshm/ietools/files/blank-structure.json"
        document = json.loads(template.read_text(encoding="utf-8"))

        self.assertEqual(document["version"], "1.3.0")
        # A small JSON integer would be stored as a BSON int, not a long.
        stored = BSON.encode(document).decode()
        self.assertIsInstance(stored["timestamp"], Int64)
        model = stored["models"]["irreducibleElement"]
        self.assertEqual(model["type"], "free")
        self.assertEqual(model["elements"], [])
        self.assertEqual(model["relationships"], [])
