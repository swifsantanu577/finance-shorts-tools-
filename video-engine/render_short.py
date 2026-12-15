#!/usr/bin/env python3
"""Render a narrated, animated 9:16 finance Short with local open-source tools."""
import argparse, json, math, os, re, subprocess, textwrap, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W,H,FPS = 720,1280,24
OUT=Path("output"); FRAMES=OUT/"frames"

def run(cmd):
    subprocess.run(cmd, check=True)

def font(size, hindi=False, bold=False):
    candidates = (["/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf",
                   "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"] if hindi else [])
    candidates += (["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if bold else
                   ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"])
    for p in candidates:
        if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def wrap(draw, text, fnt, max_width):
    words=text.split(); lines=[]; line=""
    for word in words:
        trial=(line+" "+word).strip()
        if draw.textbbox((0,0),trial,font=fnt)[2] <= max_width: line=trial
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    return lines

def fit_lines(draw, text, size, max_width, hindi=False, bold=True):
    f=font(size,hindi,bold)
    lines=wrap(draw,text,f,max_width)
    while len(lines)>3 and size>30:
        size-=3; f=font(size,hindi,bold); lines=wrap(draw,text,f,max_width)
    return f,lines

def sentence_chunks(text):
    sentences=[x.strip() for x in re.split(r'(?<=[.!?।])\s+', text.strip()) if x.strip()]
    chunks=[]
    for sentence in sentences:
        words=sentence.split()
        chunks.extend(" ".join(words[i:i+7]) for i in range(0,len(words),7))
    return chunks

def make_voice(text, lang, out):
    model=os.environ.get("PIPER_MODEL","").strip()
    if model and Path(model).exists():
        try:
            from piper import PiperVoice
            voice=PiperVoice.load(model)
            with wave.open(str(out),"wb") as wav_file:
                voice.synthesize_wav(text,wav_file)
            return "Piper neural TTS (offline)"
        except Exception as exc:
            print(f"Piper voice unavailable; falling back to eSpeak NG: {exc}")
    voice = "hi" if lang.lower().startswith("hi") else "en-in"
    cmd=["espeak-ng","-v",voice,"-s","158","-a","175","-w",str(out),text]
    try: run(cmd)
    except subprocess.CalledProcessError:
        run(["espeak-ng","-v","en","-s","158","-a","175","-w",str(out),text])
    return "eSpeak NG (offline fallback)"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--script"); ap.add_argument("--script-file"); ap.add_argument("--headline",required=True)
    ap.add_argument("--language",default="en-IN"); ap.add_argument("--description",default="Finance education for India. For educational purposes only; not personalised investment advice."); ap.add_argument("--sources",default=""); ap.add_argument("--sheet-row",default=""); ap.add_argument("--output",default="output/finance-short.mp4")
    args=ap.parse_args()
    OUT.mkdir(exist_ok=True); FRAMES.mkdir(parents=True,exist_ok=True)
    if args.script_file:
        text=Path(args.script_file).read_text(encoding="utf-8").strip()
    elif args.script:
        text=args.script.strip()
    else:
        raise SystemExit("Provide --script or --script-file.")
    if len(text)<30: raise SystemExit("Script is too short; provide a complete narration.")
    if len(text)>5000: raise SystemExit("Script exceeds 5,000 characters.")
    audio=OUT/"voice.wav"; voice_engine=make_voice(text,args.language,audio)
    probe=subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1",str(audio)],text=True)
    duration=float(probe.strip()); total=math.ceil(duration*FPS)
    chunks=sentence_chunks(text)
    weights=[max(1,len(x.split())) for x in chunks]; total_words=sum(weights)
    boundaries=[]; cursor=0
    for c,w in zip(chunks,weights):
        start=cursor; cursor += duration*w/total_words; boundaries.append((start,cursor,c))
    hindi=args.language.lower().startswith("hi")
    background=Image.new("RGB",(W,H)); bgd=ImageDraw.Draw(background)
    for y in range(H):
        q=y/H
        bgd.line((0,y,W,y),fill=(int(12+20*q),int(27-8*q),int(48+25*q)))
    for i in range(total):
        t=i/FPS; scene_idx=next((j for j,(a,b,_) in enumerate(boundaries) if a<=t<b),len(boundaries)-1)
        caption=boundaries[scene_idx][2]
        im=background.copy()
        d=ImageDraw.Draw(im,"RGBA")
        # Decorative moving rings and a floating coin.
        cx=int(600+18*math.sin(t*1.5)); cy=int(565+16*math.cos(t*1.2))
        d.ellipse((cx-92,cy-92,cx+92,cy+92),fill=(104,213,181,20),outline=(104,213,181,90),width=4)
        d.ellipse((cx-58,cy-58,cx+58,cy+58),fill=(104,213,181,35),outline=(143,240,209,180),width=5)
        coin=font(62,False,True); d.text((cx-24,cy-44),"₹",font=coin,fill=(143,240,209,255))
        # Brand label and headline.
        d.rounded_rectangle((42,52,390,104),radius=22,fill=(104,213,181,32),outline=(104,213,181,120),width=2)
        d.text((62,63),"MONEY MINUTE  /  INDIA",font=font(23,False,True),fill=(143,240,209,255))
        hf,hl=fit_lines(d,args.headline,54,620,hindi,True)
        yy=170
        for line in hl:
            d.text((48,yy),line,font=hf,fill=(255,255,255,255),stroke_width=1,stroke_fill=(0,0,0,90)); yy+=68
        # Animated chart bars.
        base=770
        for j,val in enumerate([.35,.52,.43,.68,.82]):
            height=int((130+170*val)*(0.65+0.35*min(1,max(0,(t%3)/3))))
            x=85+j*112
            d.rounded_rectangle((x,base-height,x+58,base),radius=15,fill=(104,213,181,170 if j==scene_idx%5 else 95))
        # Caption panel.
        d.rounded_rectangle((38,850,682,1110),radius=30,fill=(5,12,25,220),outline=(104,213,181,170),width=3)
        cf,cl=fit_lines(d,caption,39,570,hindi,True)
        cy2=900
        for line in cl:
            box=d.textbbox((0,0),line,font=cf); tw=box[2]-box[0]
            d.text(((W-tw)//2,cy2),line,font=cf,fill=(255,255,255,255)); cy2+=58
        # Progress rail.
        d.rounded_rectangle((42,1170,678,1182),radius=6,fill=(255,255,255,45))
        d.rounded_rectangle((42,1170,42+int(636*t/duration),1182),radius=6,fill=(104,213,181,255))
        d.text((48,1210),"SAVE  •  SHARE  •  LEARN",font=font(21,False,True),fill=(220,230,242,220))
        im.save(FRAMES/f"{i:06d}.png",compress_level=1)
    output=Path(args.output); output.parent.mkdir(parents=True,exist_ok=True)
    run(["ffmpeg","-y","-framerate",str(FPS),"-i",str(FRAMES/"%06d.png"),"-i",str(audio),
         "-vf","scale=1080:1920:flags=lanczos,format=yuv420p","-c:v","libx264","-preset","ultrafast",
         "-crf","22","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",str(output)])
    meta={"file":str(output),"headline":args.headline,"description":args.description,"sources":args.sources,"sheet_row":args.sheet_row,"duration_seconds":round(duration,2),"resolution":"1080x1920",
          "fps":FPS,"voice_engine":voice_engine,"language":args.language,
          "caption_segments":len(chunks)}
    (OUT/"render-report.json").write_text(json.dumps(meta,indent=2))
    print(json.dumps(meta,indent=2))

if __name__=="__main__": main()
