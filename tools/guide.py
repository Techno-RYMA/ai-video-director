"""Render a silent shot map; all shot durations are OUTPUT seconds."""
import sys,json,subprocess as sp,math
from pathlib import Path
from PIL import Image,ImageOps
def check(ok,msg):
    if not ok: raise ValueError(msg)
def render(path):
    cfg=json.loads(path.read_text(encoding="utf-8")); root=path.resolve().parent
    w,h=cfg.get("size",[1280,720]); fps=int(cfg.get("fps",24))
    G=float(cfg["guide"]); D=float(cfg["target"]); shots=cfg["shots"]
    check(G>0 and D>0 and fps>0 and w%2==h%2==0 and w*h>=409600,"duration/fps/size")
    check(abs(sum(float(s["duration"]) for s in shots)-D)<.0001,"shot sum != target")
    out=root/cfg["output"]
    check(out.suffix==".mp4" and not out.exists(),"use a fresh .mp4 name")
    tmp=out.with_suffix(".partial.mp4")
    dims=f"{w}x{h}"
    proc=sp.Popen(["ffmpeg","-v","error","-n","-f","rawvideo","-pixel_format","rgb24","-video_size",dims,"-framerate",str(fps),"-i","-","-an","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-movflags","+faststart",str(tmp)],stdin=sp.PIPE)
    sheet=Image.new("RGB",(720,round(240*h/w)*len(shots)))
    time=0; prev=0; log=[]
    try:
        for j,s in enumerate(shots):
            t=time; time+=float(s["duration"]); stop=round(time*G*fps/D); n=stop-prev
            check(n>=1,"shot too short")
            file=root/s["file"]; check(file.is_file(),str(file))
            log.append(dict(shot=j+1,output=[t,time],guide_frames_exclusive_end=[prev,stop],source=file.name))
            movie="source_duration" in s
            if movie:
                span=float(s["source_duration"]); check(span>0,"source duration")
                dec=sp.Popen(["ffmpeg","-v","error","-ss",str(s.get("in",0)),"-i",str(file),"-t",str(span),"-an","-vf",f"fps={n/span:.10f},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}","-frames:v",str(n),"-pix_fmt","rgb24","-f","rawvideo","-"],stdout=sp.PIPE)
            else:
                im=ImageOps.exif_transpose(Image.open(file)).convert("RGB")
                W,H=im.size; base=min(W,H*w/h)
                a=s.get("from",[.5,.5,1]); b=s.get("to",a)
            try:
                for i in range(n):
                    if movie:
                        raw=dec.stdout.read(3*w*h); check(len(raw)==3*w*h,"source video too short")
                        frame=Image.frombytes("RGB",(w,h),raw)
                    else:
                        k=i/max(1,n-1); k=k*k*(3-2*k)
                        x,y,z=[p+(q-p)*k for p,q in zip(a,b)]
                        check(0<=x<=1 and 0<=y<=1 and z>=1,"normalized focal point or zoom invalid")
                        bw=base/z; bh=min(H,bw*h/w)
                        l=min(max(0,x*W-bw/2),W-bw); u=min(max(0,y*H-bh/2),H-bh)
                        frame=im.resize((w,h),Image.Resampling.BICUBIC,box=(l,u,min(W,l+bw),min(H,u+bh)))
                    proc.stdin.write(frame.tobytes())
                    for col,q in enumerate([0,n//2,n-1]):
                        if i==q:
                            ht=round(240*h/w);sheet.paste(frame.resize((240,ht)),(240*col,ht*j))
            finally:
                if movie: dec.stdout.close();code=dec.wait()
            if movie:check(code==0,"decoder failed")
            prev=stop
    finally:
        proc.stdin.close(); status=proc.wait()
    check(status==0,"encoding failed")
    info=json.loads(sp.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(tmp)]))["streams"]
    check(len(info)==1 and int(info[0]["nb_frames"])==prev and abs(float(info[0]["duration"])-G)<=.51/fps,"duration/frame error")
    tmp.rename(out);sheet.save(out.with_suffix(".qc.jpg"),quality=92)
    out.with_suffix(".cuts.json").write_text(json.dumps(log,indent=2))
    print(out,prev,"frames; output boundaries:",[round(r["output"][1],4) for r in log])
if __name__=="__main__":render(Path(sys.argv[1]))
