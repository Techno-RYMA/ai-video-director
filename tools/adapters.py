"""Build portable instruction distributions without external services."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

def build_adapters(root):
    folder = root / "adapters"
    body = (folder/"universal.md").read_text(encoding="utf-8")
    skill = """---
name: video-generate-pro
description: Plan single scenes, short films, movies and series, prepare timed video prompts, continue approved takes and repair continuity. Use for story-to-video planning, Seedance direction and film project handoffs.
---

""" + body
    (folder/"video-generate-pro").mkdir(exist_ok=True)
    (folder/"video-generate-pro/SKILL.md").write_text(skill,encoding="utf-8")
    (folder/"gemini.txt").write_text("Act as my film director. Use my attached project as production context.\n"+body,encoding="utf-8")
    (folder/"chatgpt.txt").write_text("Use this as the directing brief for this project.\n"+body,encoding="utf-8")
    with ZipFile(folder/"video-generate-pro.zip","w") as z:
        z.writestr(ZipInfo("video-generate-pro/SKILL.md"),skill.encode(),compress_type=ZIP_DEFLATED)

if __name__ == "__main__":
    build_adapters(Path(__file__).resolve().parents[1])
