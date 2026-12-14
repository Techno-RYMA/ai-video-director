"""Build a local, reviewable video reference pack. No network or model calls."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def build(plan, destination):
    plan = plan.resolve()
    data = json.loads(plan.read_text(encoding="utf-8"))
    inputs = {data["prompt"], data["handoff"], *data["images"], *data.get("extra", [])}
    inputs.update(s["file"] for s in data["shots"])
    outputs = [data["archive"], data["output"], "plan.json",
               str(Path(data["output"]).with_suffix(".qc.jpg")),
               str(Path(data["output"]).with_suffix(".cuts.json")),
               str(Path(data["output"]).with_suffix(".partial.mp4"))]
    names = [*inputs, *outputs]
    if len({n.casefold() for n in names}) != len(names):
        raise ValueError("Duplicate input/output path")
    for name in names:
        if Path(name).name != name or name in ("", ".", "..") or any(c in name for c in ":/\\"):
            raise ValueError("Use plain filenames beside plan.json")
    for name in inputs:
        src = plan.parent / name
        if not src.is_file() or src.is_symlink():
            raise ValueError(f"Missing file or link: {name}")
    if not all(shutil.which(cmd) for cmd in ("ffmpeg", "ffprobe")):
        raise RuntimeError("Install FFmpeg with ffprobe and libx264 first")
    destination.mkdir(parents=True, exist_ok=False)
    for name in inputs:
        shutil.copyfile(plan.parent / name, destination / name)
    config = destination / "plan.json"
    shutil.copyfile(plan, config)
    for step in ("guide", "package"):
        subprocess.run([sys.executable, str(ROOT / "tools" / (step + ".py")), str(config)], check=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", nargs="?", type=Path, default=ROOT / "demo/plan.json")
    parser.add_argument("--out", type=Path, default=Path("build/take-01"))
    args = parser.parse_args()
    try:
        build(args.plan, args.out)
    except FileExistsError:
        parser.error("Output already exists. Choose another --out folder.")
