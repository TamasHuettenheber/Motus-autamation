#!/usr/bin/env python3
"""E071: five new backgrounds, layered actors and speech-driven mouth movement."""
import array, json, math, re, subprocess, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

BASE=Path('kids/jori-flimm/relaunch-v2')
WORK=Path('work/episode_071')
e=json.loads((BASE/'episode_071_story_draft.json').read_text())
assert e['episode_number']==71 and e['episode_type']=='holiday_special_new_years_eve'
assert e['riddle'] is None and e['pause_seconds']==0 and e['cliffhanger'] is None
voice=WORK/'narration_source.wav'
timeline=json.loads((WORK/'voice-timeline.json').read_text())
items=timeline['items']
assert [i['kind'] for i in items]==['speech']*5
with wave.open(str(voice),'rb') as w:
    assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(24000,1,2)
    raw=array.array('h',w.readframes(w.getnframes()))
speech_dur=len(raw)/24000
duration=speech_dur+.45
assert 25<=duration<=40,duration
bgs=[ImageOps.fit(Image.open(p).convert('RGB'),(720,1280),Image.Resampling.LANCZOS).convert('RGBA') for p in e['visual_plan']['backgrounds']]
assert len(bgs)==5
art=Path(e['visual_plan']['character_layer_source'])
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def sprite(name, height=None, width=None):
    im=Image.open(art/(name+'.png')).convert('RGBA')
    assert im.getchannel('A').getextrema()[0]==0
    im=im.crop(im.getbbox())
    k=height/im.height if height else width/im.width
    return im.resize((round(im.width*k),round(im.height*k)),Image.Resampling.LANCZOS)

# Morph the actual mouth pixels inside an ellipse. The rest of the face stays intact.
def mouths(img,xy):
    x,y=(round(a*b) for a,b in zip(xy,img.size)); rx,ry=19,14
    box=x-rx,y-ry,x+rx,y+ry
    source=img.crop(box)
    mask=Image.new('L',source.size);ImageDraw.Draw(mask).ellipse((2,2,2*rx-3,2*ry-3),fill=235)
    mask=mask.filter(ImageFilter.GaussianBlur(2.2))
    seq=[]
    for stretch in (.71,.94,1.15,1.37,1.60):
        h=round(source.height*stretch)
        patch=source.resize((source.width,h),Image.Resampling.BICUBIC)
        canvas=source.copy()
        canvas.paste(patch,(0,(source.height-h)//2))
        out=img.copy();out.paste(canvas,box[:2],mask);seq.append(out)
    assert len({im.tobytes() for im in seq})==5
    return seq

poses=[('jori-speaking',(.503,.238)),('jori-heart',(.510,.253)),('jori-singing',(.427,.221))]
jori=[mouths(sprite(p,height=490),xy) for p,xy in poses]
flimm=[sprite(p,width=166) for p in ('flimm-crouch','flimm-hop','flimm-speaking')]
bird=sprite('starbird',width=112)
fps=24
frames=math.ceil(duration*fps)
switch=[item['start'] for item in items[1:]]
def time_at(t):
    return min(4,sum(t>=s for s in switch))
def place(im,actor,x,y,angle):
    actor=actor.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True)
    im.alpha_composite(actor,(round(x-actor.width/2),round(y-actor.height)))
def frame(t):
    idx=time_at(t)
    bg=bgs[idx]
    if idx and t-switch[idx-1]<.35:
        bg=Image.blend(bgs[idx-1],bg,max(0,(t-switch[idx-1])/.35))
    im=bg.copy()
    # Mouth follows the amplitude of the actual Sulafat waveform.
    ix=int(t*24000); samples=raw[max(0,ix-480):min(len(raw),ix+480)]
    rms=math.sqrt(sum(v*v for v in samples)/max(1,len(samples)))
    mouth=0 if rms<160 else min(4,1+int(rms/930))
    pose=(0,1,2,1,2)[idx]
    place(im,jori[pose][mouth],271+8*math.sin(1.48*t),1115+5*math.sin(2.0*t),1.9*math.sin(1.3*t))
    phase=(t+0.38)%3.2
    hop=math.sin(math.pi*phase/.84)*82 if phase<.84 else 0
    fp=1 if phase<.84 else 0 if phase>2.91 else 2
    place(im,flimm[fp],441+16*math.sin(1.08*t),1100-hop,5*math.sin(3*t) if hop else 1.0*math.sin(t))
    x=294+119*math.sin(t*0.93);y=410+62*math.sin(t*1.35+.3)
    wing=bird.resize((bird.width,round(bird.height*(.91+.14*math.sin(t*21)))),Image.Resampling.BICUBIC)
    if math.cos(t*.93)<0:wing=ImageOps.mirror(wing)
    place(im,wing,x,y,10*math.sin(t*2.7))
    d=ImageDraw.Draw(im,'RGBA')
    for j in range(12):
        z=j*.09;xx=294+119*math.sin((t-z)*.93);yy=377+62*math.sin((t-z)*1.35+.3)
        r=2+(j%3);d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(255,226,137,max(30,207-j*14)))
    if t<3.3:
        d.rounded_rectangle((76,171,524,252),radius=18,fill=(19,24,55,225),outline=(251,220,147,255),width=3)
        d.text((300,211),'JORI & FLIMM · SILVESTER',font=font(23),anchor='mm',fill='#fff5cd')
    if t>items[4]['start']+.45:
        d.text((300,234),'GUTEN RUTSCH!',font=font(40),anchor='mm',fill='#fff3c1',stroke_width=3,stroke_fill='#30245c')
    return im.convert('RGB')

# Keep captions inside the safe area and tied to the measured start/end of each recorded phrase.
def tt(t):
    n=round(t*100);return f'{n//360000}:{(n//6000)%60:02}:{(n//100)%60:02}.{n%100:02}'
def words(s):return re.findall(r'\w+',s.replace('\\N',' ').casefold().replace('zweitausendsiebenundzwanzig','2027'))
sil=subprocess.run(['ffmpeg','-hide_banner','-i',str(voice),'-af','silencedetect=n=-40dB:d=0.16','-f','null','-'],capture_output=True,check=True,text=True).stderr
gaps=[(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)',sil,re.S)]
caps=[]
for item in items:
    lines=[];line=''
    for word in item['text'].replace('zweitausendsiebenundzwanzig','2027').split():
        trial=(line+' '+word).strip()
        if line and font(31).getlength(trial)>440:lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    groups=[lines[i:i+2] for i in range(0,len(lines),2)]
    ws=[sum(len(x) for x in z) for z in groups]
    start,end=item['start'],min(item['end'],speech_dur);cur=start
    for i,group in enumerate(groups):
        estimate=start+(end-start)*sum(ws[:i+1])/sum(ws)
        choices=[(abs(b-estimate),b) for a,b in gaps if abs(b-estimate)<.75 and cur+.45<b<end-.45]
        until=end if i==len(groups)-1 else min(choices)[1] if choices else max(cur+.3,estimate)
        assert until>cur and all(font(31).getlength(s)<=440 for s in group)
        caps.append((cur,until,'\\N'.join(group)));cur=until
assert words(' '.join(t for _,_,t in caps))==words(e['narration_tts'])
sub=WORK/'captions.ass'
sub.write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
ScaledBorderAndShadow: yes
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Safe,DejaVu Sans,31,&H00FFFFFF,&H00FFFFFF,&H000F132B,&H4D151B40,1,0,0,0,100,100,0,0,1,3.8,0.6,2,60,180,704,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+''.join(f'Dialogue: 0,{tt(a)},{tt(b)},Safe,,0,0,0,,{t}\n' for a,b,t in caps))

out=Path('published/jori-flimm-2026-12-31-e071-v1.mp4')
out.parent.mkdir(exist_ok=True)
cmd=['ffmpeg','-nostdin','-y','-loglevel','error','-thread_queue_size','12','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(fps),'-i','-','-i',str(voice),'-vf',f'ass={sub}','-af','apad=pad_dur=0.45','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',str(out)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for i in range(frames):proc.stdin.write(frame(i/fps).tobytes())
    proc.stdin.close()
    assert proc.wait()==0
evidence={'frames':frames,'fps':fps,'new_backgrounds':len(bgs),'jori_gesture_poses':len(jori),'jori_voice_driven_mouth_shapes':5,'flimm_pose_layers':len(flimm),'flimm_hop_height_px':82,'starbird_flight':True,'music':False,'safe_x':'60..540','speech_duration':speech_dur}
(WORK/'motion-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
print('JORI_E071_ANIMATED_RENDER_OK',json.dumps(evidence))
