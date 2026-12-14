"""Smoke-test the published assistant ZIP away from the source tree."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class PortableSkill(unittest.TestCase):
    def test_isolated_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            with zipfile.ZipFile(ROOT / "adapters/video-generate-pro.zip") as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertTrue(name.startswith("video-generate-pro/"))
                    self.assertNotIn("..", Path(name).parts)
                archive.extractall(work)
            runtime = work / "video-generate-pro/scripts"
            for path in runtime.rglob("*"):
                if path.is_file():
                    source = ROOT / path.relative_to(runtime)
                    if path.suffix == ".jpg":
                        self.assertEqual(path.read_bytes(), source.read_bytes())
                    else:
                        self.assertEqual(path.read_text(encoding="utf-8"), source.read_text(encoding="utf-8"))
            self.assertTrue((runtime / "tools/platform_3d.py").is_file())
            dest = work / "new project"
            dest.mkdir()
            env = dict(os.environ, PYTHONPATH="", PYTHONDONTWRITEBYTECODE="1")

            def run(tool, *args):
                subprocess.run([sys.executable, runtime / tool, *args], cwd=dest,
                               env=env, check=True, timeout=120)

            run("doctor.py")
            run("film.py", runtime / "examples/film.json", "--mode", "full", "--out", "book")
            self.assertTrue((dest / "book/production.zip").is_file())
            shutil.copytree(runtime / "demo", dest / "assets/E01S01")
            run("media.py", "book", "assets", "packs")
            out = dest / "packs/E01S01"
            cuts = json.loads((out / "guide.cuts.json").read_text(encoding="utf-8"))
            self.assertEqual([x["guide_frames_exclusive_end"][1] for x in cuts], [96, 168, 288])
            with zipfile.ZipFile(out / "scene.zip") as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(set(z.namelist()), {"prompt.txt","handoff.md","guide.mp4","platform.jpg"})
