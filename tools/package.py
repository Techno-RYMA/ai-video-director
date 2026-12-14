"""Whitelist scene files, check numeric bindings and verify the final archive."""
from pathlib import Path
import sys,json,re,zipfile,subprocess
p=Path(sys.argv[1]).resolve()
c=json.loads(p.read_text(encoding="utf-8"));root=p.parent;out=root/c["archive"]
def require(ok,msg):
    if not ok: raise ValueError(msg)
require(not out.exists() and out.suffix==".zip","use new ZIP")
paths=[c["output"],*c["images"],c["prompt"],c["handoff"],*c.get("extra",[])]
require(len(set(paths))==len(paths),"duplicate media")
for f in paths:
    item=(root/f).resolve()
    require(root in item.parents and item.is_file() and item.stat().st_size and not Path(f).is_absolute() and ".." not in Path(f).parts,f)
prompt=(root/c["prompt"]).read_text(encoding="utf-8")
expected=c.get("tags",["@Video 1"]+["@Image "+str(i+1) for i in range(len(c["images"]))])
require(isinstance(expected,list) and len(expected)==1+len(c["images"])
        and all(isinstance(t,str) and t and t.strip()==t for t in expected)
        and len(set(expected))==len(expected),"tag mapping")
# Exact tokens, not substrings: @Image 10 cannot satisfy @Image 1.
for tag in expected:
    require(re.search(r"(?<![\w@])"+re.escape(tag)+r"(?!\w)",prompt),"missing "+tag)
numeric=r"@(?:Image|Video|Resim) [0-9]+"
used=set(re.findall(r"(?<![\w@])"+numeric+r"(?!\w)",prompt))
require(used=={t for t in expected if re.fullmatch(numeric,t)},"numeric tag mismatch")
for i,tag in enumerate(expected):
    if re.fullmatch(numeric,tag):
        allowed=("@Video 1",) if i==0 else (f"@Image {i}",f"@Resim {i}")
        require(tag in allowed,"use video first, then numbered images in order")
meta=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(root/c["output"])]))["streams"]
require(len(meta)==1 and meta[0]["codec_name"]=="h264" and abs(float(meta[0]["duration"])-c["guide"])<.05,"guide check")
if c.get("dialogue",False):
    require(any(f.lower().endswith(".srt") for f in c.get("extra",[])),"add translation or mark dialogue false for intentional omission")
with zipfile.ZipFile(out,"x",zipfile.ZIP_DEFLATED) as z:
    for f in paths:z.write(root/f,f)
with zipfile.ZipFile(out) as z:require(z.testzip() is None,"CRC failed")
print(out, list(zip(expected,paths)), "verified")
