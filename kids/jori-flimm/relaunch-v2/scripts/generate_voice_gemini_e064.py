#!/usr/bin/env python3
"""Generate Sulafat narration and an original sung stanza for holiday episode 064."""
import base64,hashlib,json,os,re,subprocess,sys,time,urllib.error,urllib.request,wave
from pathlib import Path

WORK=Path("work")
ALLOW={"Gacrux","Vindemiatrix","Sulafat"}
MODEL=os.environ.get("JORI_TTS_MODEL","gemini-3.8-flash-lite-tts")
NARRATION_STYLE=(
    "Deutsch (Deutschland); warme natürliche weibliche Erzählerstimme, direkte herzliche "
    "Weihnachtsansprache an Kinder, deutlich, lebendig, nicht lehrerhaft, nicht blechern, "
    "nicht mechanisch, nicht österreichisch, gut hörbar und nicht flüstern."
)
SONG_STYLE=(
    "Deutsch (Deutschland); singe diese vier kurzen Zeilen sanft und kindgerecht als vollständig "
    "neues kleines Weihnachtsständchen mit eigener einfacher Melodie. Keine bekannte Melodie "
    "imitieren. Warme weibliche Stimme, klar verständliche Wörter, ruhig und freundlich."
)

def tts_segment(text,voice,secret,style):
    payload={
        "model":MODEL,
        "input":[{"type":"user_input","content":[{"type":"text","text":text,
            "annotations":[{"type":"speech_metadata","style":style}]}]}],
        "response_format":{"type":"audio"},
        "generation_config":{"speech_config":[{"voice":voice}]}
    }
    req=urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",method="POST",
        data=json.dumps(payload,ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type":"application/json","x-goog-api-key":secret,
                 "User-Agent":"Jori-Flimm-HolidayNarrator/1.0"})
    try:
        with urllib.request.urlopen(req,timeout=130) as response:result=json.load(response)
    except urllib.error.HTTPError as e:
        try:
            response=json.loads(e.read().decode("utf-8",errors="replace"));api_error=response.get("error",{})
            detail=json.dumps({k:v for k,v in {"status":api_error.get("status"),"message":api_error.get("message"),"details":api_error.get("details")}.items() if v is not None},ensure_ascii=False)[:1800]
        except Exception:detail=""
        raise RuntimeError(f"Gemini TTS failed HTTP {e.code}"+(f": {detail}" if detail else "")) from e
    audio=[part["data"] for step in result.get("steps",[]) for part in step.get("content",[])
           if part.get("type")=="audio" and part.get("data")]
    if not audio:raise RuntimeError("Gemini TTS returned no audio; cannot render")
    raw=base64.b64decode(audio[-1],validate=True)
    if len(raw)<5000 or len(raw)>30_000_000 or raw[:4]!=b"RIFF":raise RuntimeError("Gemini TTS did not return a valid WAV")
    return raw

def wav_duration(path):
    with wave.open(str(path),"rb") as w:return w.getnframes()/w.getframerate()

def main():
    secret=os.environ.get("JORI_GEMINI_API_KEY")
    if not secret:raise RuntimeError("No JORI_GEMINI_API_KEY, no paid fallback")
    payload=json.loads((WORK/"payload.json").read_text(encoding="utf-8"));cfg=payload.get("voice") or {}
    voice=cfg.get("speaker_id")
    if cfg.get("provider")!="Gemini TTS 3.8" or cfg.get("model")!=MODEL or voice not in ALLOW:
        raise ValueError("Voice provider/model/speaker_id not auditioned")
    segments=payload.get("voice_segments") or []
    if len(segments)!=4 or sum(x.get("type")=="song" for x in segments)!=1:raise ValueError("Holiday episode requires exactly four voice segments and one original song")
    if any(x.get("type") not in {"speech","song"} or not x.get("text","").strip() for x in segments):raise ValueError("Invalid holiday voice segment")
    if payload.get("riddle") is not None or payload.get("pause_seconds")!=0:raise ValueError("Holiday episode 064 must not contain a riddle pause")
    print(f"GEMINI_STANDARD_FREE_TIER_MODEL_LOCKED model={MODEL} max_requests=4 no_paid_fallback")
    chunks=WORK/"tts-chunks";chunks.mkdir(parents=True,exist_ok=True)
    cache=Path("kids/jori-flimm/relaunch-v2/audio-cache/episode-064/tts-chunks");cache.mkdir(parents=True,exist_ok=True)
    concat=chunks/"concat.txt";timeline=[];cumulative=0.0;new_calls=0;cached=0
    with concat.open("w",encoding="utf-8") as f:
        for i,seg in enumerate(segments,1):
            if i>1:
                gap=chunks/f"gap-{i:02d}.wav"
                subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","0.45","-c:a","pcm_s16le",str(gap)],check=True,timeout=35)
                f.write("file '"+str(gap.resolve()).replace("'","'\\''")+"'\n");cumulative+=wav_duration(gap)
            kind,text=seg["type"],seg["text"].strip();style=SONG_STYLE if kind=="song" else NARRATION_STYLE
            source=cache/f"{i:02d}-original.wav";marker=cache/f"{i:02d}-original.sha256";tmp=source.with_name(source.name+".tmp")
            digest=hashlib.sha256((kind+"\n"+style+"\n"+text).encode("utf-8")).hexdigest()
            if source.exists():
                if not marker.is_file() or marker.read_text().strip()!=digest:raise RuntimeError(f"Cached TTS chunk {i:02d} does not match approved holiday text")
                if wav_duration(source)<=0:raise RuntimeError(f"Cached TTS chunk {i:02d} is empty")
                cached+=1
            else:
                time.sleep(22);marker.write_text(digest+"\n")
                try:rendered=tts_segment(text,voice,secret,style)
                except RuntimeError as exc:
                    msg=str(exc);wait=re.search(r"retry in (?:(\d+)m)?(\d+)s",msg,re.I);free=("Free Tier" in msg and "10 requests per day" in msg);demand=("HTTP 503" in msg and "high demand" in msg.lower())
                    if wait and free:
                        seconds=int(wait.group(1) or 0)*60+int(wait.group(2))+5
                        if not 1<=seconds<=1800:raise
                    elif demand:seconds=120
                    else:raise
                    print(f"GEMINI_FREE_TIER_SAFE_RETRY seconds={seconds} no_paid_fallback");time.sleep(seconds);rendered=tts_segment(text,voice,secret,style)
                tmp.write_bytes(rendered);tmp.replace(source);new_calls+=1
            dest=chunks/f"{i:02d}.wav"
            subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-i",str(source),"-ar","24000","-ac","1","-c:a","pcm_s16le",str(dest)],check=True,timeout=50)
            start=cumulative;dur=wav_duration(dest);cumulative+=dur
            timeline.append({"kind":kind,"text":text,"start":round(start,3),"end":round(cumulative,3),"duration":round(dur,3)})
            f.write("file '"+str(dest.resolve()).replace("'","'\\''")+"'\n")
    raw=WORK/"narration_raw.wav"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(raw)],check=True,timeout=60)
    target=cumulative
    if not 35.5<=cumulative<=43.5:target=40.5
    tempo=cumulative/target
    if not 0.5<=tempo<=2.0:raise ValueError(f"Unsafe holiday tempo correction {tempo}")
    out=WORK/"narration_source.wav"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-i",str(raw),"-filter:a",f"atempo={tempo:.6f}","-ar","24000","-ac","1","-c:a","pcm_s16le",str(out)],check=True,timeout=60)
    scale=1/tempo
    for item in timeline:
        for k in ("start","end","duration"):item[k]=round(item[k]*scale,3)
    duration=wav_duration(out)
    if not 35.0<=duration<=44.5:raise ValueError(f"Holiday voice duration outside safe render window: {duration}")
    (WORK/"voice-timeline.json").write_text(json.dumps({"items":timeline,"duration":round(duration,3),"provider":"Gemini TTS 3.8","speaker_id":voice,"tempo":round(tempo,6)},ensure_ascii=False,indent=2)+"\n")
    print(f"JORI_E064_SULAFAT_HOLIDAY_VOICE_READY seconds={duration:.3f} new_requests={new_calls} cached_segments={cached} spacing_seconds=22 song_segments=1")

if __name__=="__main__":
    try:main()
    except Exception as exc:print(f"JORI_E064_TTS_FAILURE: {exc}",file=sys.stderr);sys.exit(1)
