#!/usr/bin/env python3
"""Render Jori & Flimm episode 078 with a TikTok-safe button experiment puzzle."""
import argparse,json,math,re,subprocess,os,wave
from datetime import date,timedelta
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path.cwd();BASE=ROOT/'kids/jori-flimm/relaunch-v2'
p=argparse.ArgumentParser();p.add_argument('--episode',type=int,required=True,choices=[78]);a=p.parse_args();n=a.episode
ART=BASE/'assets/episode-078-v1';W=ROOT/'work/episode_078';W.mkdir(parents=True,exist_ok=True)
SCENES={'hook':1,'story':2,'puzzle':3,'answer':4,'bridge':5,'chamber':6,'cliff':7}
paths=[ART/f'scene-{i:02d}.jpg' for i in range(1,8)]
assert all(x.is_file() for x in paths);assert len({x.read_bytes() for x in paths})==7
print('JORI_SCENE_ART_READY episode=78 unique_scenes=7')
episode=json.loads((BASE/'episode_078_story_draft.json').read_text(encoding='utf-8'))
audio=W/'narration_source.wav';timeline=W/'voice-timeline.json'
assert audio.is_file() and timeline.is_file(),'No validated Sulafat narration'
t=json.loads(timeline.read_text());items=t['items'];expected=['speech']*3+['pause']+['speech']*4
assert [x['kind'] for x in items]==expected,items
pause_index=3;pause=items[pause_index];assert abs(pause['duration']-7)<0.001
D=t['duration'];assert 70<D<180
# Remove only an accidental TTS tail immediately before the explicit seven-second source silence.
previous=items[pause_index-1]
probe=subprocess.run(['ffmpeg','-hide_banner','-i',str(audio),'-af','silencedetect=noise=-60dB:d=6.5','-f','null','-'],capture_output=True,text=True)
starts=[float(x) for x in re.findall(r'silence_start:\s*([0-9.]+)',probe.stderr)]
durations=[float(x) for x in re.findall(r'silence_duration:\s*([0-9.]+)',probe.stderr)]
trim=0.0
for start,duration in zip(starts,durations):
 if previous['start']<=start<pause['start'] and duration>=7.05:trim=pause['start']-start;break
if trim>0.04:
 assert trim<0.78,trim
 with wave.open(str(audio),'rb') as src:params=src.getparams();frames=src.readframes(src.getnframes())
 assert (params.framerate,params.sampwidth,params.nchannels)==(24000,2,1)
 cut=round((pause['start']-trim)*24000);ps=round(pause['start']*24000);pf=7*24000;fb=2
 rebuilt=frames[:cut*fb]+frames[ps*fb:(ps+pf)*fb]+frames[(ps+pf)*fb:]
 tmp=str(audio)+'.tmp'
 with wave.open(tmp,'wb') as dst:dst.setparams(params);dst.writeframes(rebuilt)
 os.replace(tmp,audio);previous['duration']=round(previous['duration']-trim,6);previous['end']=round(previous['end']-trim,6)
 for item in items[pause_index:]:item['start']=round(item['start']-trim,6);item['end']=round(item['end']-trim,6)
 t['duration']=round(t['duration']-trim,6);timeline.write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n')
 print(f'JORI_E078_REMOVED_TTS_PAUSE_TAIL seconds={trim:.3f}')
D=t['duration'];pause=items[pause_index]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';F2='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
font=lambda size,bold=True:ImageFont.truetype(F if bold else F2,size)
def cmd(*xs):subprocess.run(list(map(str,xs)),check=True,timeout=600)
def fit_wrapped_title(text,max_width=400,max_lines=2):
 # Long titles must stay fully inside the left safe area.
 for size in range(28,17,-1):
  f=font(size);lines=[];line=''
  for word in text.split():
   trial=(line+' '+word).strip()
   if line and f.getlength(trial)>max_width:lines.append(line);line=word
   else:line=trial
  if line:lines.append(line)
  if len(lines)<=max_lines and all(f.getlength(x)<=max_width for x in lines):
   return '\n'.join(lines),f
 raise ValueError('Episode title does not fit the two-line TikTok-safe title box')
def draw_scene(section):
 im=Image.open(ART/f'scene-{SCENES[section]:02d}.jpg').convert('RGB').resize((720,1280),Image.Resampling.LANCZOS)
 ov=Image.new('RGBA',(720,1280),(0,0,0,0));d=ImageDraw.Draw(ov)
 # TikTok navigation occupies the upper edge. Branding begins below it.
 if section!='puzzle':
  d.rounded_rectangle((80,180,520,244),radius=17,fill=(15,37,67,210))
  d.text((96,199),f'JORI & FLIMM   ·   FOLGE {n:03d}',font=font(20),fill='#fff2cf')
 if section=='hook':
  title_text,title_font=fit_wrapped_title(episode['title'])
  lines=title_text.count('\\n')+1;box_bottom=348 if lines==1 else 382
  d.rounded_rectangle((80,270,520,box_bottom),radius=20,fill=(16,37,62,226))
  d.multiline_text((300,(270+box_bottom)/2),title_text,font=title_font,anchor='mm',align='center',spacing=5,fill='white')
 if section=='puzzle':
  d.rounded_rectangle((76,295,520,696),radius=22,fill=(13,32,56,248),outline=(246,211,127,255),width=4)
  d.multiline_text((298,339),'WAS HÄLT DER\nLICHTSCHLEIER FEST?',font=font(23),anchor='mm',align='center',spacing=3,fill='#fff2c9')
  clues=[('Blaue Feder','kommt durch','#80d8ff','feather'),('Blauer Knopf','kommt durch','#80d8ff','button'),('Goldener Knopf','hängt fest','#ffdb78','button'),('Goldener Vogel','hängt fest','#ffdb78','bird')]
  for i,(name,status,col,shape) in enumerate(clues):
   y=400+i*47
   d.rounded_rectangle((91,y-17,505,y+25),radius=8,fill='#24415b')
   if shape=='button':
    d.ellipse((111,y-7,133,y+15),fill=col,outline='white',width=2)
    for dx in (118,125): d.ellipse((dx,y+2,dx+3,y+5),fill='#24415b')
   elif shape=='feather':
    d.ellipse((113,y-10,131,y+15),fill=col)
    d.line((113,y+19,128,y-6),fill='white',width=2)
   else:
    d.polygon([(108,y-3),(122,y+5),(136,y-3),(129,y+14),(115,y+14)],fill=col)
   d.text((144,y+4),name,font=font(18),anchor='lm',fill='white')
   d.text((491,y+4),status,font=font(17),anchor='rm',fill=col)
  for i,(label,words) in enumerate((('A','Nur Federn'),('B','Goldglanz'),('C','Nur Großes'))):
   x=94+i*137
   d.rounded_rectangle((x,603,x+124,675),radius=12,fill='#294664',outline='#a5cade',width=2)
   d.text((x+62,624),label,font=font(20),anchor='mm',fill='white')
   d.text((x+62,652),words,font=font(15),anchor='mm',fill='white')
 if section=='answer':
  d.rounded_rectangle((80,270,520,350),radius=20,fill=(16,37,62,224),outline=(246,211,127,255),width=3)
  d.text((300,310),'RICHTIG: B · GOLDGLANZ',font=font(18),anchor='mm',fill='white')
 return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
for section in SCENES:draw_scene(section).save(W/f'{section}.png')
# Find sentence breaks in the actual cached voice. Each image starts with its own audio segment.
sp=subprocess.run(['ffmpeg','-hide_banner','-i',str(audio),'-af','silencedetect=noise=-39dB:d=0.16','-f','null','-'],capture_output=True,text=True,check=True)
gaps=[(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)',sp.stderr,re.S)]
def sentence_intervals(item):
 pieces=[x for x in re.split(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ„])',item['text'].strip()) if x.strip()]
 a,b=item['start'],item['end']
 weights=[max(2,len(x)) for x in pieces]
 cur=a; out=[]
 for index,txt in enumerate(pieces):
  if index==len(pieces)-1:
   out.append((cur,b,txt));break
  estimate=a+(b-a)*sum(weights[:index+1])/sum(weights)
  nearest=[(abs(end-estimate)-min(end-start,0.8)*0.45,end) for start,end in gaps if cur+.55<end<b-.55 and abs(end-estimate)<1.55]
  end=min(nearest)[1] if nearest else max(cur+.3,estimate)
  out.append((cur,end,txt));cur=end
 return out
pre=items[:pause_index];post=items[pause_index+1:]
segments=[('hook',pre[0]['start'],pre[0]['end']),('story',pre[1]['start'],pre[1]['end']),('puzzle',pre[2]['start'],pause['end'])]
segments += [(name,part['start'],part['end']) for name,part in zip(('answer','bridge','chamber','cliff'),post,strict=True)]
scene_timing=[{'scene':n,'start':a,'end':b,'duration':round(b-a,3)} for n,a,b in segments]
(W/'scene-timing.json').write_text(json.dumps(scene_timing,ensure_ascii=False,indent=2)+'\n')
assert abs(scene_timing[2]['end']-pause['end'])<0.01 and scene_timing[3]['start']>=pause['end']-0.01
# Quantize cumulative boundaries, so no frame drift builds up across cuts.
# Round up the puzzle end so the answer can never appear before the pause ends.
boundaries=[0]+[math.ceil(end*24-1e-8) for _,_,end in segments]
segments=[(n,(y-x)/24) for (n,_,_),x,y in zip(segments,boundaries,boundaries[1:])]
clips=[]
for i,(name,dur) in enumerate(segments):
 clip=W/f'seg_{i}.mp4';cmd('ffmpeg','-nostdin','-y','-loglevel','error','-loop','1','-framerate','24','-i',W/f'{name}.png','-t',f'{dur:.3f}','-vf',"zoompan=z='min(zoom+0.00020,1.045)':d=1:fps=24:s=720x1280,format=yuv420p",'-c:v','libx264','-preset','ultrafast','-crf','23','-r','24',clip);clips.append(clip)
concat=W/'concat.txt';concat.write_text(''.join("file '"+str(x.resolve())+"'\n" for x in clips))
video=W/'video.mp4';cmd('ffmpeg','-nostdin','-y','-loglevel','error','-f','concat','-safe','0','-i',concat,'-c','copy',video)
def ts(x):return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
header='''[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nScaledBorderAndShadow: yes\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Child,DejaVu Sans,34,&H00FFFFFF,&H00FFFFFF,&HDD04503C,&H00000000,1,0,0,0,100,100,0,0,1,3.8,0.6,2,60,180,277,1\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'''
cues=[]
def emit(a,b,txt):
 words=txt.replace('\n',' ').strip().split();lines=[];line=''
 for word in words:
  trial=(line+' '+word).strip()
  if line and font(34).getlength(trial)>450:lines.append(line);line=word
  else:line=trial
 if line:lines.append(line)
 groups=[lines[i:i+2] for i in range(0,len(lines),2)];weights=[max(1,len(' '.join(g))) for g in groups];start=a
 for i,(group,w) in enumerate(zip(groups,weights)):
  end=b if i==len(groups)-1 else start+(b-start)*w/sum(weights[i:]);cues.append((start,end,'\\N'.join(group)));start=end
for item in (x for x in items if x['kind']=='speech'):
 for a,b,piece in sentence_intervals(item):emit(a,b,piece)
cues.sort();expected_words=re.findall(r'\w+',' '.join(x['text'] for x in items if x['kind']=='speech').lower());visible=[]
for i,(a,b,rendered) in enumerate(cues):
 if a<pause['start']:b=min(b,pause['start'])
 if i+1<len(cues):b=min(b,cues[i+1][0])
 if b-a>.08:header+=f'Dialogue: 0,{ts(a)},{ts(b)},Child,,0,0,0,,{rendered}\n';visible.extend(re.findall(r'\w+',rendered.replace('\\N',' ').lower()))
assert visible==expected_words,(len(visible),len(expected_words))
sub=W/'captions.ass';sub.write_text(header)
output=ROOT/'published/jori-flimm-2027-01-07-e078-v1.mp4';output.parent.mkdir(exist_ok=True)
cmd('ffmpeg','-nostdin','-y','-loglevel','error','-i',video,'-i',audio,'-filter_complex',f'[0:v]ass={sub},tpad=stop_mode=clone:stop_duration=0.48[v];[1:a]apad=pad_dur=0.4[a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','24','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',output)
rendered=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(output)],text=True).strip())
assert output.stat().st_size>1_000_000 and abs(rendered-(D+0.4))<.13
print(f'JORI_EPISODE_RENDER_OK episode=78 duration={rendered} bytes={output.stat().st_size} tiktok_safe_right=540')













