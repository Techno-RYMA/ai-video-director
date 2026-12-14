import unittest, json, tempfile, zipfile
from pathlib import Path
from vgp import ROOT, build

class SceneTest(unittest.TestCase):
    def setUp(self):
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.dest = Path(box.name)/"take"
        self.plan = ROOT/"demo/plan.json"

    def test_demo(self):
        build(self.plan,self.dest)
        with zipfile.ZipFile(self.dest/"scene.zip") as z:
            self.assertEqual(set(z.namelist()),{"guide.mp4","platform.jpg","prompt.txt","handoff.md"})
            self.assertIsNone(z.testzip())
        cuts = json.loads((self.dest/"guide.cuts.json").read_text())
        self.assertEqual([x["guide_frames_exclusive_end"][1] for x in cuts],[96,168,288])

    def test_no_overwrite(self):
        self.dest.mkdir()
        with self.assertRaises(FileExistsError):
            build(self.plan,self.dest)

    def test_no_parent_paths(self):
        cfg=json.loads(self.plan.read_text())
        cfg["archive"]="../scene.zip"
        plan=self.dest.parent/"bad.json"
        plan.write_text(json.dumps(cfg))
        with self.assertRaisesRegex(ValueError,"plain filenames"):
            build(plan,self.dest)
