#!/usr/bin/env python3
"""Verify the encoded holiday MP4 and emit actual visual motion evidence."""
import io,json,re,subprocess
from pathlib import Path
from PIL import Image,ImageChops,ImageStat,ImageDraw
P=Path('published/jori-flimm-2026-12-31-e071-v1.mp4')
W=Path('work/episode_071')
def run(*a):return subprocess.check_output(a)
probe=json.loads(run('ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,duration','-of','json',str(P)))
v,a=probe['streams'];duration=float(probe['format']['duration'])
assert (v['codec_name'],v['width'],v['height'],a['codec_name'])==('h264',720,1280,'aac')
assert 25<=duration<=40 and min(float(v['duration']),float(a['duration']))>=duration-.12
voice=json.loads((W/'voice-timeline.json').read_text())
ev=json.loads((W/'motion-evidence.json').read_text())
assert voice['speaker_id']=='Sulafat' and voice['provider']=='Gemini TTS 3.8'
assert [x['kind'] for x in voice['items']]==['speech']*5
assert ev['new_backgrounds']==5 and ev['jori_gesture_poses']==3 and ev['jori_voice_driven_mouth_shapes']==5 and ev['flimm_hop_height_px']>=60 and ev['flimm_pose_layers']==3 and ev['starbird_flight'] and ev['music'] is False
ass=[l.split(',',9) for l in (W/'captions.ass').read_text().splitlines() if l.startswith('Dialogue:')]
def sec(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def words(s):return re.findall(r'\w+',s.replace('\\N',' ').casefold().replace('zweitausendsiebenundzwanzig','2027'))
assert words(' '.join(x[9] for x in ass))==words(' '.join(x['text'] for x in voice['items']))
cap_starts=[sec(x[1]) for x in ass]
assert all(any(abs(item['start']-t)<=.011 for t in cap_starts) for item in voice['items'])
assert all(0<=sec(x[1])<sec(x[2])<=duration for x in ass)
def grab(t):
    return Image.open(io.BytesIO(run('ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',str(P),'-frames:v','1','-c:v','png','-f','image2pipe','-'))).convert('RGB')
starts=[x['start'] for x in voice['items']]
times=[1.0,1.36,*(s+1.3 for s in starts[1:]),*(s+1.7 for s in starts[1:]),duration-1.08,duration-.24]
frames=[grab(t) for t in times];assert all(im.size==(720,1280) for im in frames)
assert min(sum(ImageStat.Stat(im.crop((650,0,720,1280))).stddev)/3 for im in frames)>6
def diff(a,b,box):return round(sum(ImageStat.Stat(ImageChops.difference(a.crop(box),b.crop(box))).mean)/3,3)
pairs=[(0,1),*zip(range(2,6),range(6,10))]
regions={'jori':(80,605,401,1115),'jori_face':(217,670,310,758),'flimm':(363,832,540,1115),'starbird':(117,235,490,463)}
motion={k:max(diff(frames[i],frames[j],box) for i,j in pairs) for k,box in regions.items()}
assert all(v>1.5 for v in motion.values()),motion
sheet=Image.new('RGB',(960,450*3))
for i,(t,im) in enumerate(zip(times,frames)):
    d=ImageDraw.Draw(im)
    for x in (60,540,560):d.line((x,160,x,1050),fill='#58ffe9',width=2)
    im.thumbnail((240,427));x=(i%4)*240;y=(i//4)*450
    sheet.paste(im,(x,y+20));ImageDraw.Draw(sheet).text((x+4,y+4),str(round(t,2)),fill='white')
sheet.save(W/'actual-mp4-safe-zone.jpg',quality=92)
report={'duration':duration,'motion_diff':motion,'caption_count':len(ass),'format':'720x1280 H.264/AAC','right_edge_full':True,'safe_x':[60,540]}
(W/'mp4-qc.json').write_text(json.dumps(report,indent=2)+'\n')
print('JORI_E071_ACTUAL_ANIMATION_QC_OK',json.dumps(report))
