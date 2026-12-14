import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import doctor
from vgp import ROOT, build


class Preflight(unittest.TestCase):
    def test_no_tools_no_partial_output(self):
        with tempfile.TemporaryDirectory() as tmp, patch("doctor.shutil.which", return_value=None), patch("doctor.pillow_ok", return_value=False):
            output = Path(tmp) / "pack"
            with self.assertRaisesRegex(RuntimeError, "Pillow.*FFmpeg.*ffprobe"):
                build(ROOT / "demo/plan.json", output)
            self.assertFalse(output.exists())

    def test_blender_not_required(self):
        with patch("doctor.shutil.which", return_value=None), patch("doctor.runs", return_value=True):
            doctor.require_media()

    def test_encoder_failure(self):
        with patch("doctor.runs", side_effect=[False, True]):
            with self.assertRaisesRegex(RuntimeError, "libx264"):
                doctor.require_media()
