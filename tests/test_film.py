import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from film import export, validate

ROOT=Path(__file__).resolve().parents[1]

class FilmTests(unittest.TestCase):
    def setUp(self):
        box=tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.out=Path(box.name)/"pack"
        self.data=json.loads((ROOT/"examples/film.json").read_text(encoding="utf-8"))
        self.scenes=self.data["scenes"]

    def test_single(self):
        self.data["format"]="single"
        with self.assertRaises(ValueError):
            validate(self.data)
        del self.scenes[1:]
        self.assertEqual(export(self.data,self.out),12)

    def test_full(self):
        self.assertEqual(export(self.data,self.out,"full"),30)
        with zipfile.ZipFile(self.out/"production.zip") as z:
            self.assertEqual(len([f for f in z.namelist() if f.endswith("prompt.txt")]),3)
            self.assertIsNone(z.testzip())

    def test_feature(self):
        self.data["format"]="movie"
        self.data["scenes"]=[dict(self.scenes[0],id=f"E01S{i:03}") for i in range(1,226)]
        self.assertEqual(export(self.data,self.out,"full"),2700)
        self.assertEqual(len(list(self.out.glob("*/prompt.txt"))),225)

    def test_hybrid(self):
        self.scenes[0].update(status="approved",actual="Lamp now on floor.")
        export(self.data,self.out)
        self.assertIn("Open: Lamp now on floor.",(self.out/"E01S02/prompt.txt").read_text())
        self.assertFalse((self.out/"E01S03").exists())

    def test_episode_cut(self):
        self.data["format"]="series"
        self.scenes[0].update(status="approved",actual="Lamp now on floor.")
        self.scenes[1].update(id="E02S01",transition="cut",start="Dawn.")
        self.scenes[2].update(id="E02S02")
        export(self.data,self.out)
        self.assertIn("Open: Dawn.",(self.out/"E02S01/prompt.txt").read_text())

    def test_repair_step(self):
        self.scenes[0].update(status="repair",problem="Keep the lantern still.")
        export(self.data,self.out,"step")
        self.assertIn("Fix only: Keep the lantern still.",(self.out/"E01S01/prompt.txt").read_text())
        self.assertNotIn("E01S02",(self.out/"book.md").read_text())

    def test_bad_manifest(self):
        self.scenes[1]["id"]=self.scenes[0]["id"]
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_adapters(self):
        p=ROOT/"adapters"
        with zipfile.ZipFile(p/"video-generate-pro.zip") as z:
            self.assertEqual(z.read("video-generate-pro/SKILL.md").decode(),(p/"video-generate-pro/SKILL.md").read_text(encoding="utf-8"))
        for file in ["gemini.txt","chatgpt.txt","video-generate-pro/SKILL.md"]:
            self.assertIn((p/"universal.md").read_text(encoding="utf-8"),(p/file).read_text(encoding="utf-8"))

    def test_batch_media(self):
        from media import batch
        import shutil
        root=self.out.parent
        export(self.data,self.out,"full")
        shutil.copytree(ROOT/"demo",root/"assets/E01S01")
        report=batch(self.out,root/"assets",root/"media")
        self.assertEqual(sum("ready" in s for s in report),1)
        self.assertEqual(sum("waiting" in s for s in report),2)
        with zipfile.ZipFile(root/"media/E01S01/scene.zip") as z:
            prompt=z.read("prompt.txt").decode()
            self.assertIn("@Video 1",prompt)
            self.assertIn("@Image 1",prompt)
