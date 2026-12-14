"""Video Generate Pro 1.2 | Turn a director's scene manifest into a production book."""
import argparse
import csv
import json
import re
import zipfile
from pathlib import Path

FORMATS = {"single", "short", "movie", "series"}
MODES = {"full", "step", "hybrid"}
STATES = {"draft", "approved", "repair"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate(doc):
    def fields(obj, names):
        for key in names.split():
            require(isinstance(obj.get(key), str) and obj[key].strip(), f"Missing {key}")

    fields(doc, "title format workflow model style continuity")
    require(doc["format"] in FORMATS and doc["workflow"] in MODES, "Unknown format or workflow")
    scenes = doc["scenes"]
    require(isinstance(scenes, list) and scenes, "Empty scene list")
    require(doc["format"] != "single" or len(scenes) == 1, "Single requires one scene")
    ids = set()
    for s in scenes:
        fields(s, "id start action sound end status")
        key = s["id"]
        require(re.fullmatch(r"E[0-9]{2,4}S[0-9]{2,5}", key) and key not in ids, "Invalid or duplicate scene ID")
        ids.add(key)
        require(type(s["seconds"]) is int and s["seconds"] > 0, "Use positive whole seconds")
        require(isinstance(s["refs"], list) and all(isinstance(v, str) and v.strip() for v in s["refs"]), "Bad references")
        require(s["status"] in STATES, "Unknown status")
        require(s.get("transition","continuous") in {"continuous","cut"}, "Invalid transition")
        for field in ("state_in","state_out","actual_state"):
            state=s.get(field,{})
            require(isinstance(state,dict) and all(
                isinstance(k,str) and k.strip() and isinstance(v,str) and v.strip()
                for k,v in state.items()),f"{key}: invalid {field}")
        if s["status"] == "approved":
            fields(s, "actual")
        if s["status"] == "repair":
            fields(s, "problem")


def continuity_report(scenes):
    """Compare explicit facts, not guesses about prose or pixels."""
    notes=[]
    for prev,scene in zip(scenes,scenes[1:]):
        if scene.get("transition")=="cut":
            continue
        approved=prev["status"]=="approved"
        source="actual_state" if approved else "state_out"
        before=prev.get(source,{})
        after=scene.get("state_in",{})
        pair=prev["id"]+" → "+scene["id"]
        if approved and prev["actual"].strip()!=scene["start"].strip():
            notes.append(f"{pair}: opening differs from approved exit; review before rendering.")
        for k in sorted(before.keys() & after.keys()):
            if before[k].strip()!=after[k].strip():
                notes.append(f"{pair}: {k} ({source}): {before[k]} → {after[k]}")
        for k in sorted(after.keys()-before.keys()):
            notes.append(f"{pair}: unverified {k}; no {source} value.")
    return notes


def export(doc, out, workflow=None, *, repair_id=None):
    validate(doc)
    scenes = doc["scenes"]
    mode = workflow or doc["workflow"]
    require(mode in MODES, "Unknown workflow")
    pending = [i for i,s in enumerate(scenes) if s["status"] != "approved"]
    current = pending[0] if pending else None
    if repair_id is not None:
        current = next((i for i in pending if scenes[i]["id"] == repair_id and scenes[i]["status"]=="repair"), None)
        require(current is not None, "Unknown repair scene")
    out.mkdir(parents=True, exist_ok=False)
    doc = dict(doc, workflow=mode)
    (out/"project.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")
    book = [f'# {doc["title"]}', f'{doc["format"]} · {mode} · {doc["model"]}',
            doc["style"], doc["continuity"], "Next: " + (scenes[current]["id"] if pending else "Review final edit")]
    notes=continuity_report(scenes)
    (out/"continuity.md").write_text("# Continuity review · metadata only\n\n"+
        ("\n".join("- "+n for n in notes) if notes else "No explicit conflicts reported. Check footage manually.")+"\n",encoding="utf-8")
    book.append(f"Continuity: {len(notes)} review item(s). See continuity.md.")
    refs = {}
    clock = 0
    with (out/"timeline.csv").open("x", encoding="utf-8", newline="") as f:
        table = csv.writer(f)
        table.writerow(["scene","start_sec","end_sec","status","prompt"])
        for i,s in enumerate(scenes):
            key = s["id"]
            start = clock
            clock += s["seconds"]
            prev = scenes[i-1] if i else None
            opening = s["start"]
            if prev:
                if prev["status"] == "approved":
                    handoff = "Verified previous exit: " + prev["actual"]
                    if prev["actual"] != opening and s.get("transition","continuous")=="continuous":
                        opening = prev["actual"]
                        book.append(f"Review transition into {key} against actual exit before generating.")
                else:
                    handoff = "Planned previous exit (unverified): " + prev["end"]
            else:
                handoff = "Opening scene."
            if prev and s.get("transition") == "cut":
                handoff += " Intentional cut to a new setup."
            for ref in s["refs"]:
                refs.setdefault(ref, []).append(key)
            selected = i in pending and (mode == "full" or i == current)
            table.writerow([key,start,clock,s["status"],"yes" if selected else "no"])
            if mode != "step" or i == current or s["status"] == "approved":
                book.append(f'## {key} · {start}–{clock}s · {s["status"]}\n{handoff}\n\n{opening} → {s["action"]} → {s.get("actual",s["end"]) if s["status"]=="approved" else s["end"]}')
            if not selected:
                continue
            folder = out/key
            folder.mkdir()
            binding = [f"@Image {j} = {ref}" for j,ref in enumerate(s["refs"],1)]
            lines = [f'{doc["title"]} | {key} | {s["seconds"]}s | {doc["model"]}',
                     doc["style"], doc["continuity"], *binding, handoff,
                     "Open: "+opening, s["action"], "Sound: "+s["sound"], "Exit: "+s["end"]]
            if s["status"] == "repair":
                lines.append("Keep all accepted beats. Fix only: "+s["problem"])
            (folder/"prompt.txt").write_text("\n".join(lines)+"\n",encoding="utf-8")
            (folder/"handoff.md").write_text(f'# {key} · planned\n\n{handoff}\n\nTarget exit: {s["end"]}\n\nRecord the actual frame, prop, gaze, sound and timecode in project.json before approval.\n',encoding="utf-8")
    book.append(f"Total: {clock}s · {len(scenes)} scenes")
    (out/"book.md").write_text("\n\n".join(book)+"\n",encoding="utf-8")
    (out/"references.md").write_text("# Reference requests\n\n"+"\n".join(f"- {r} — {', '.join(ids)}" for r,ids in refs.items()),encoding="utf-8")
    with zipfile.ZipFile(out/"production.zip","x",zipfile.ZIP_DEFLATED) as z:
        for path in sorted(out.rglob("*")):
            if path.is_file() and path.suffix in {".txt",".md",".csv",".json"}:
                z.write(path,path.relative_to(out))
    return clock


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project", type=Path)
    cli.add_argument("--mode", choices=sorted(MODES))
    cli.add_argument("--out",type=Path,required=True)
    cli.add_argument("--review", nargs=3,metavar=("ID","STATE","NOTE"))
    args=cli.parse_args()
    try:
        data=json.loads(args.project.read_text(encoding="utf-8-sig"))
        validate(data)
        if args.review:
            key,state,note=args.review
            scene=next((s for s in data["scenes"] if s["id"]==key),None)
            require(scene is not None and state in {"repair","approved"} and note.strip(),"Use an existing ID, approved or repair, and a note")
            scene.pop("actual_state",None)
            scene.pop("actual",None)
            scene.pop("problem",None)
            scene["status"]=state
            scene["actual" if state=="approved" else "problem"]=note
        print(export(data,args.out,args.mode,repair_id=key if args.review and state=="repair" else None),"seconds planned in",args.out)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        cli.error(str(exc))
