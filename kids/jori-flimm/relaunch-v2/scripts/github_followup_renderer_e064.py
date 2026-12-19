#!/usr/bin/env python3
"""Render episode 064 as real layered Christmas animation with original audio."""
import argparse,array,json,math,random,re,subprocess,wave
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps

ROOT=Path.cwd();BASE=ROOT/'kids/jori-flimm/relaunch-v2'
p=argparse.ArgumentParser();p.add_argument('--episode',type=int,required=True,choices=[64]);a=p.parse_args()
ART=BASE/'assets/episode-064-v1';W=ROOT/'work/episode_064';W.mkdir(parents=True,exist_ok=True)
episode=json.loads((BASE/'episode_064_story_draft.json').read_text(encoding='utf-8'))
timeline=json.loads((W/'voice-timeline.json').read_text());items=timeline['items'];voice_duration=float(timeline['duration']);duration=voice_duration+0.45
assert episode['episode_number']==64 and episode['episode_type']=='holiday_special_christmas'
assert episode['riddle'] is None and episode['pause_seconds']==0 and episode['cliffhanger'] is None
assert [x['kind'] for x in items]==['speech','speech','song','speech'] and 35<=voice_duration<=44.5 and 35.4<=duration<=45
backgrounds=[Image.open(ART/f'background-{i:02d}.png').convert('RGB').resize((720,1280),Image.Resampling.LANCZOS) for i in range(1,4)]
names=['jori-speaking.png','jori-heart.png','jori-singing.png','flimm-speaking.png','flimm-crouch.png','flimm-hop.png','starbird.png']
assert all((ART/x).is_file() for x in names)
sprites={x:Image.open(ART/x).convert('RGBA') for x in names}
assert all(im.getchannel('A').getextrema()[0]==0 and im.getchannel('A').getextrema()[1]>240 for im in sprites.values())
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';F2='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
font=lambda n,b=True:ImageFont.truetype(F if b else F2,n)
def scaled(im,*,height=None,width=None):
    s=(height/im.height) if height else (width/im.width);return im.resize((round(im.width*s),round(im.height*s)),Image.Resampling.LANCZOS)
jori={k:scaled(sprites[k],height=680) for k in ('jori-speaking.png','jori-heart.png','jori-singing.png')}
flimm={k:scaled(sprites[k],width=190) for k in ('flimm-speaking.png','flimm-crouch.png','flimm-hop.png')}
bird=scaled(sprites['starbird.png'],width=140)

def active_item(t):
    return next((x for x in items if x['start']<=t<x['end']),None)
def blend_background(t):
    cuts=[duration*.34,duration*.67]
    if t<cuts[0]-.45:return backgrounds[0].copy()
    if t<cuts[0]+.45:return Image.blend(backgrounds[0],backgrounds[1],(t-(cuts[0]-.45))/.9)
    if t<cuts[1]-.45:return backgrounds[1].copy()
    if t<cuts[1]+.45:return Image.blend(backgrounds[1],backgrounds[2],(t-(cuts[1]-.45))/.9)
    return backgrounds[2].copy()
snow=[(random.Random(i*97).randrange(0,720),random.Random(i*193).randrange(0,1280),random.Random(i*389).choice((2,2,3,4)),random.Random(i*587).random()*45) for i in range(90)]
def frame_at(t):
    im=blend_background(t).convert('RGBA');d=ImageDraw.Draw(im,'RGBA')
    pulse=int(22+12*(.5+.5*math.sin(t*2.1)));d.ellipse((300-pulse,820-pulse,520+pulse,1040+pulse),outline=(255,215,95,55),width=4)
    item=active_item(t);mouth=(int(t*4.4)%2==0)
    if item and item['kind']=='song':jp='jori-singing.png' if mouth else 'jori-heart.png'
    elif item:jp='jori-speaking.png' if mouth else 'jori-heart.png'
    else:jp='jori-heart.png'
    ji=jori[jp];jx=78+round(3*math.sin(t*1.7));jy=505+round(5*math.sin(t*2.0));im.alpha_composite(ji,(jx,jy))
    phase=t%3.1
    if phase<.72:fp='flimm-hop.png';hop=math.sin(math.pi*phase/.72)*78
    elif phase<1.0:fp='flimm-crouch.png';hop=0
    else:fp='flimm-speaking.png';hop=4*math.sin(t*2.4)
    fi=flimm[fp];fx=330+round(7*math.sin(t*1.3));fy=870-round(hop);im.alpha_composite(fi,(fx,fy))
    bx=95+round(285*(.5+.5*math.sin(2*math.pi*t/8.2)));by=285+round(78*math.sin(2*math.pi*t/5.4+.8));bi=bird if math.cos(2*math.pi*t/8.2)>=0 else ImageOps.mirror(bird);im.alpha_composite(bi,(bx,by))
    for k in range(10):
        ang=t*2.5+k*.63;r=22+(k%4)*8;d.ellipse((bx+70+math.cos(ang)*r-2,by+55+math.sin(ang)*r-2,bx+70+math.cos(ang)*r+2,by+55+math.sin(ang)*r+2),fill=(255,232,125,190))
    for x0,y0,r,spd in snow:
        y=(y0+t*spd)%1320-20;x=x0+18*math.sin(t*.7+y0);d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,175))
    if t<4.2:
        d.rounded_rectangle((80,170,520,250),radius=18,fill=(13,32,56,220),outline=(246,211,127,245),width=3)
        d.text((300,210),'JORI & FLIMM · WEIHNACHTEN',font=font(19),anchor='mm',fill='#fff2c9')
    return im.convert('RGB')

fps=24;frames=math.ceil(duration*fps);raw_video=W/'animation-clean.mp4'
proc=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(raw_video)],stdin=subprocess.PIPE)
for i in range(frames):proc.stdin.write(frame_at(i/fps).tobytes())
proc.stdin.close();code=proc.wait();assert code==0 and raw_video.stat().st_size>1_000_000

# Original sound design: generated magical chirps and a newly composed bell motif.
rate=24000;n=round(duration*rate);mix=[0.0]*n
def tone(start,seconds,freq,amp=.16,kind='sine'):
    a=max(0,round(start*rate));b=min(n,a+round(seconds*rate))
    for i in range(a,b):
        u=(i-a)/rate;env=max(0.0,1-u/seconds)**2
        val=math.sin(2*math.pi*freq*u)+(0.35*math.sin(2*math.pi*freq*2.01*u) if kind=='bell' else 0)
        mix[i]+=amp*env*val
for start in (8.2,17.1,25.4):
    for j,f in enumerate((620,880,1240)):tone(start+j*.11,.55,f,.08,'bell')
for start in (5.8,20.8,31.0):
    for j,f in enumerate((1046.5,1318.5,1568.0)):tone(start+j*.16,.7,f,.055,'bell')
song=next(x for x in items if x['kind']=='song');notes=episode['original_music']['notes_hz'];step=max(.35,(song['end']-song['start'])/len(notes))
for j,f in enumerate(notes):tone(song['start']+j*step,min(.95,step*.9),float(f),.075,'bell')
sfx=W/'original-holiday-sfx.wav'
with wave.open(str(sfx),'wb') as w:w.setparams((1,2,rate,n,'NONE','not compressed'));w.writeframes(array.array('h',(max(-32767,min(32767,round(x*32767))) for x in mix)).tobytes())
voice=W/'narration_source.wav';combined=W/'holiday-mix.wav'
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',str(voice),'-i',str(sfx),'-filter_complex',f'[0:a]apad=pad_dur=0.45[v];[v][1:a]amix=inputs=2:duration=longest:dropout_transition=0,alimiter=limit=0.95[a]','-map','[a]','-t',f'{duration:.3f}','-ar','24000','-ac','1','-c:a','pcm_s16le',str(combined)],check=True,timeout=60)

def sec(x):return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
header='''[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nScaledBorderAndShadow: yes\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Child,DejaVu Sans,34,&H00FFFFFF,&H00FFFFFF,&HDD04503C,&H00000000,1,0,0,0,100,100,0,0,1,3.8,0.6,2,60,180,690,1\nStyle: Song,DejaVu Sans,33,&H008FEAFF,&H00FFFFFF,&HDD37235B,&H00000000,1,0,0,0,100,100,0,0,1,3.8,0.6,2,60,180,690,1\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'''
captions=[]
for item in items:
    sentences=[x.strip() for x in re.split(r'(?<=[.!?])\s+',item['text']) if x.strip()];weights=[max(1,len(x)) for x in sentences];cur=item['start']
    for i,(txt,wgt) in enumerate(zip(sentences,weights)):
        end=item['end'] if i==len(sentences)-1 else cur+(item['end']-cur)*wgt/sum(weights[i:]);words=txt.split();lines=[];line=''
        for word in words:
            trial=(line+' '+word).strip()
            if line and font(34).getlength(trial)>450:lines.append(line);line=word
            else:line=trial
        if line:lines.append(line)
        groups=[lines[j:j+2] for j in range(0,len(lines),2)];gw=[max(1,len(' '.join(g))) for g in groups];gc=cur
        for j,(g,ww) in enumerate(zip(groups,gw)):
            ge=end if j==len(groups)-1 else gc+(end-gc)*ww/sum(gw[j:]);captions.append((gc,ge,'Song' if item['kind']=='song' else 'Child','\\N'.join(g)));gc=ge
        cur=end
ass=header+''.join(f'Dialogue: 0,{sec(a)},{sec(b)},{style},,0,0,0,,{("♪ "+txt+" ♪") if style=="Song" else txt}\n' for a,b,style,txt in captions)
sub=W/'captions.ass';sub.write_text(ass,encoding='utf-8')
visible=re.findall(r'\w+',' '.join(x[3].replace('\\N',' ') for x in captions).lower());expected=re.findall(r'\w+',' '.join(x['text'] for x in items).lower());assert visible==expected
output=ROOT/'published/jori-flimm-2026-12-24-e064-v1.mp4';output.parent.mkdir(exist_ok=True)
subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',str(raw_video),'-i',str(combined),'-filter_complex',f'[0:v]ass={sub}[v]','-map','[v]','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r',str(fps),'-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',str(output)],check=True,timeout=900)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration,size','-show_entries','stream=codec_type,codec_name,width,height','-of','json',str(output)],text=True));rd=float(probe['format']['duration'])
v=next(x for x in probe['streams'] if x['codec_type']=='video');au=next(x for x in probe['streams'] if x['codec_type']=='audio')
assert 35<=rd<=45 and (v['codec_name'],v['width'],v['height'])==('h264',720,1280) and au['codec_name']=='aac' and int(probe['format']['size'])>1_000_000
evidence={'duration':rd,'fps':fps,'frames':frames,'jori_pose_layers':3,'flimm_pose_layers':3,'starbird_x_range':[95,380],'flimm_hop_height_px':78,'backgrounds':3,'snow_particles':len(snow),'original_song':True,'foreign_melody':False,'safe_x':'60..540','full_bleed_right_edge':True}
(W/'motion-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
(W/'scene-timing.json').write_text(json.dumps([{'scene':'courtyard','start':0,'end':round(duration*.34,3)},{'scene':'christmas-grove','start':round(duration*.34,3),'end':round(duration*.67,3)},{'scene':'star-terrace','start':round(duration*.67,3),'end':round(duration,3)}],indent=2)+'\n')
print('JORI_E064_ANIMATED_RENDER_OK',json.dumps(evidence,ensure_ascii=False))
