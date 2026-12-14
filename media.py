"""Batch VGP media packs from exported prompts and user-approved framing plans."""
import argparse
import json
from pathlib import Path
import re
import shutil
from vgp import build
from doctor import require_media


def batch(book, assets, out):
    project = json.loads((book/"project.json").read_text(encoding="utf-8"))
    from film import validate
    validate(project)
    require_media()
    out.mkdir(parents=True,exist_ok=False)
    report=[]
    for scene in project["scenes"]:
        key=scene["id"]
        folder=book/key
        if not (folder/"prompt.txt").is_file():
            continue
        source=assets/key
        plan=source/"plan.json"
        if not plan.is_file():
            report.append(f"{key} | waiting for plan.json")
            continue
        cfg=json.loads(plan.read_text(encoding="utf-8"))
        if cfg["target"] != scene["seconds"]:
            raise ValueError(f"{key} duration differs from the film")
        images=[x.split("|",1)[0].strip() for x in scene["refs"]]
        if cfg["images"] != images:
            raise ValueError(f"{key} reference names or order differ")
        cfg.update(prompt="prompt.txt",handoff="handoff.md",output="guide.mp4",archive="scene.zip",
                   tags=["@Video 1"]+[f"@Image {i+1}" for i in range(len(images))])
        stage=out/"inputs"/key
        stage.mkdir(parents=True)
        files=set(images+cfg.get("extra",[])+[shot["file"] for shot in cfg["shots"]])
        if any(not re.fullmatch(r"[\w -][\w .-]*",name) or name.casefold() in
               {"plan.json","prompt.txt","handoff.md"} for name in files):
            raise ValueError(f"{key} use plain asset names")
        missing=[n for n in sorted(files) if not (source/n).is_file() or (source/n).is_symlink()]
        if missing:
            report.append(f"{key} | waiting for "+", ".join(missing))
            continue
        for name in files:
            shutil.copyfile(source/name,stage/name)
        prompt=(folder/"prompt.txt").read_text(encoding="utf-8")
        guide=f'@Video 1 = framing guide. Map its {cfg["guide"]}s once to {cfg["target"]}s of screen time.\n'
        (stage/"prompt.txt").write_text(guide+prompt,encoding="utf-8")
        shutil.copyfile(folder/"handoff.md",stage/"handoff.md")
        (stage/"plan.json").write_text(json.dumps(cfg),encoding="utf-8")
        build(stage/"plan.json",out/key)
        report.append(f"{key} | ready for visual review")
    (out/"report.txt").write_text("\n".join(report)+"\n",encoding="utf-8")
    return report


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ("book","assets","out"):
        cli.add_argument(name,type=Path)
    args=cli.parse_args()
    try:
        print(*batch(args.book,args.assets,args.out),sep="\n")
    except RuntimeError as exc:
        cli.error(str(exc))
