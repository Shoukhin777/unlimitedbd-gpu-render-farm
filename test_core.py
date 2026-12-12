# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_assignment(self):
        self.assertEqual(run(E)["assignments"],[dict(job="job-a",worker="worker-a"),dict(job="job-b",worker="worker-b")])
    def test_complete(self):
        self.assertEqual(run(E)["jobs"][0]["state"],"complete")
    def test_capacity(self):
        d=copy.deepcopy(E);d["workers"][0]["available"]=False;d["operations"]=d["operations"][:-1];self.assertEqual(run(d)["jobs"][0]["state"],"pending")
    def test_wrong_worker(self):
        d=copy.deepcopy(E);d["operations"][-1]["worker"]="worker-b";self.assertRaises(ValueError,run,d)
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,operations=E["operations"][:1]*2))
    def test_persist(self):
        with tempfile.TemporaryDirectory() as td:
            db=str(Path(td)/"q.sqlite");run(dict(E,operations=E["operations"][:2]),db);self.assertEqual(len(run(dict(E,operations=[dict(action="dispatch")]),db)["assignments"]),2)
