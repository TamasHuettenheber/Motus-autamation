#!/usr/bin/env python3
"""Create or reuse Sulafat narration for animated Christmas episode 064."""
import hashlib,json,re,shutil,subprocess,sys,wave
from pathlib import Path
root=Path.cwd();base=root/"kids/jori-flimm/relaunch-v2"
e=json.loads((base/"episode_064_story_draft.json").read_text(encoding="utf-8"))
assert e["episode_number"]==64 and e["episode_type"]=="holiday_special_christmas"
assert e["voice"]=={"provider":"Gemini TTS 3.8","model":"gemini-3.8-flash-lite-tts","speaker_id":"Sulafat"}
assert e["riddle"] is None and e["pause_seconds"]==0 and e["solution"] is None and e["cliffhanger"] is None
assert [x["type"] for x in e["voice_segments"]]==["speech","speech","song","speech"]
tokens=lambda s:re.findall(r"\w+",s.lower())
assert tokens(e["narration_tts"])==tokens(" ".join(x["text"] for x in e["voice_segments"]))
work=root/"work";out=work/"episode_064";out.mkdir(parents=True,exist_ok=True)
cache=base/"audio-cache/episode-064";cache_audio=cache/"narration_source.wav";cache_timeline=cache/"voice-timeline.json";manifest=cache/"voice-cache-manifest.json"
approved={"segments_sha256":hashlib.sha256(json.dumps(e["voice_segments"],ensure_ascii=False,sort_keys=True).encode()).hexdigest(),"voice":e["voice"]}
audio=out/"narration_source.wav";timeline=out/"voice-timeline.json"
if cache_audio.exists()!=cache_timeline.exists():raise RuntimeError("Incomplete cached Sulafat holiday audio pair")
if cache_audio.exists():
    if not manifest.is_file() or json.loads(manifest.read_text())!=approved:raise RuntimeError("Cached holiday narration does not match approved text/voice")
    shutil.copy2(cache_audio,audio);shutil.copy2(cache_timeline,timeline);print("JORI_E064_SULAFAT_CACHE_REUSED; no TTS request")
else:
    work.mkdir(exist_ok=True);(work/"payload.json").write_text(json.dumps({"voice_segments":e["voice_segments"],"voice":e["voice"],"riddle":None,"pause_seconds":0},ensure_ascii=False))
    subprocess.run([sys.executable,"kids/jori-flimm/relaunch-v2/scripts/generate_voice_gemini_e064.py"],check=True,timeout=1000)
    shutil.copy2(work/"narration_source.wav",audio);shutil.copy2(work/"voice-timeline.json",timeline);cache.mkdir(parents=True,exist_ok=True);shutil.copy2(audio,cache_audio);shutil.copy2(timeline,cache_timeline);manifest.write_text(json.dumps(approved,ensure_ascii=False,indent=2)+"\n")
    print("JORI_E064_SULAFAT_CACHE_CREATED")
t=json.loads(timeline.read_text());assert [x["kind"] for x in t["items"]]==["speech","speech","song","speech"]
assert 35.0<=t["duration"]<=44.5
with wave.open(str(audio),"rb") as w:assert (w.getframerate(),w.getsampwidth(),w.getnchannels())==(24000,2,1) and w.getnframes()>0
print("JORI_E064_SULAFAT_HOLIDAY_VOICE_READY",t["duration"])
