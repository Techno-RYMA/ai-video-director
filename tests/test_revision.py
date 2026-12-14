import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from film import continuity_report, export
from vgp import ROOT, build


class RevisionTests(unittest.TestCase):
    def setUp(self):
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.out = Path(box.name) / "book"
        self.doc = json.loads((ROOT / "examples/film.json").read_text(encoding="utf-8"))

    def test_conflict_reaches_book_and_zip(self):
        one, two, _ = self.doc["scenes"]
        one["state_out"] = {"hand": "right"}
        two["state_in"] = {"hand": "left"}
        export(self.doc, self.out)
        with zipfile.ZipFile(self.out / "production.zip") as z:
            self.assertIn("hand (state_out): right → left", z.read("continuity.md").decode())

    def test_actual_and_cut(self):
        one, two = pair = self.doc["scenes"][:2]
        one.update(status="approved", actual=two["start"], state_out={"hand":"right"})
        two["state_in"] = {"hand":"left"}
        self.assertIn("unverified hand", continuity_report(pair)[0])
        one["actual_state"] = {"hand":"left"}
        self.assertFalse(continuity_report(pair))
        one["actual_state"] = {"hand":"right"}
        self.assertIn("actual_state", continuity_report(pair)[0])
        two["transition"] = "cut"
        self.assertFalse(continuity_report(pair))

    def test_targeted_repair(self):
        self.doc["scenes"][1].update(status="repair",problem="Wrong color")
        export(self.doc,self.out,"hybrid",repair_id="E01S02")
        self.assertTrue((self.out/"E01S02/prompt.txt").exists())
        self.assertFalse((self.out/"E01S01").exists())

    def test_bad_state(self):
        self.doc["scenes"][0]["state_out"] = {"hand": None}
        with self.assertRaisesRegex(ValueError, "state_out"):
            export(self.doc, self.out)

    def test_exact_tags(self):
        build(ROOT / "demo/plan.json", self.out)
        (self.out / "scene.zip").unlink()
        config = self.out / "plan.json"
        plan = json.loads(config.read_text())
        for tags, text in [
            (["@Video 1","@Image 1"], "@Video 1 @Image 10"),
            (["@Video 1","@Image 1"], "@Video 1 @Image 1 @Image 2"),
            (["@Video 1","@Image 1"], "@Video 1 @Image 1x"),
            (["@Image 1","@Video 1"], "@Video 1 @Image 1"),
            (["@guide","@lamp"], "@guide @lamps"),
        ]:
            with self.subTest(tags=tags,text=text):
                config.write_text(json.dumps(dict(plan,tags=tags)))
                (self.out / "prompt.txt").write_text(text)
                result = subprocess.run([sys.executable, ROOT/"tools/package.py",config],
                                        capture_output=True,text=True)
                self.assertNotEqual(result.returncode,0)
                self.assertIn("ValueError",result.stderr)
                self.assertFalse((self.out/"scene.zip").exists())

        config.write_text(json.dumps(dict(plan,tags=["@Video 1","@lamp"])))
        (self.out/"prompt.txt").write_text("@Video 1 + @lamp.")
        subprocess.run([sys.executable,ROOT/"tools/package.py",config],check=True)
        self.assertTrue((self.out/"scene.zip").exists())

    def test_adapter_matches_browser(self):
        page=(ROOT/"index.html").read_text(encoding="utf-8")
        embedded,_=json.JSONDecoder().raw_decode(page.split("const director = ",1)[1])
        self.assertEqual(embedded,(ROOT/"adapters/universal.md").read_text(encoding="utf-8"))
