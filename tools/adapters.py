"""Build portable instruction distributions without external services."""
from pathlib import Path
import json
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

# Explicit allowlist: never include working files, private media, venv or credentials.
RUNTIME = (
    "doctor.py", "film.py", "media.py", "vgp.py", "requirements.txt",
    "tools/guide.py", "tools/package.py", "tools/platform_3d.py",
    "examples/film.json", "demo/plan.json", "demo/prompt.txt",
    "demo/handoff.md", "demo/platform.jpg",
)


def build_adapters(root):
    folder = root / "adapters"
    body = (folder/"universal.md").read_text(encoding="utf-8")
    page=root/"index.html"
    before,marker,rest=page.read_text(encoding="utf-8").partition("const director = ")
    if not marker or not rest.startswith('"'):
        raise ValueError("Missing embedded brief")
    _,end=json.JSONDecoder().raw_decode(rest)
    page.write_text(before+marker+json.dumps(body).replace("<",r"\u003c")+rest[end:], encoding="utf-8")
    skill = """---
name: video-generate-pro
description: Prepare Seedance 2.5 prompts and reference packages from a scene, film or series. Use for shot planning, continuity, rehearsal guides and repairing approved takes.
---

""" + body
    (folder/"video-generate-pro").mkdir(exist_ok=True)
    (folder/"video-generate-pro/SKILL.md").write_text(skill,encoding="utf-8")
    (folder/"gemini.txt").write_text("Act as my film director. Use my attached project as production context.\n"+body,encoding="utf-8")
    (folder/"chatgpt.txt").write_text("Use this as the directing brief for this project.\n"+body,encoding="utf-8")
    files = {"SKILL.md": skill.encode(), "LICENSE": (root / "LICENSE").read_bytes()}
    for name in RUNTIME:
        source = root / name
        if source.is_symlink() or root.resolve() not in source.resolve().parents:
            raise ValueError(f"Unexpected source: {name}")
        files["scripts/" + name] = source.read_bytes()
    archive = folder / "video-generate-pro.zip"
    with ZipFile(archive, "w") as z:
        for name, data in files.items():
            z.writestr(ZipInfo("video-generate-pro/" + name), data,
                       compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as z:
        if z.testzip() is not None:
            raise ValueError("Corrupt skill archive")


if __name__ == "__main__":
    build_adapters(Path(__file__).resolve().parents[1])

