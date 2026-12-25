#!/usr/bin/env python3
"""Schedule validated Jori episodes 002–070; never touch MOTUS."""
import argparse,json,os,time,urllib.request,urllib.error
from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
p=argparse.ArgumentParser();p.add_argument("--episode",type=int,required=True,choices=[2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70]);p.add_argument("--replace-existing",action="store_true");a=p.parse_args()
n=a.episode
key=os.environ.get("BUFFER_API_KEY","").strip()
assert key,"BUFFER_API_KEY_MISSING"
due=datetime(2026,10,22,14,0,tzinfo=ZoneInfo("Europe/Berlin"))+timedelta(days=n-1)
assert datetime.now(ZoneInfo("Europe/Berlin"))<due,"Requested publishing time passed"
expected_due_utc=due.astimezone(timezone.utc)
if n in (6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70):
    release_path=f"kids/jori-flimm/relaunch-v2/episode_{n:03d}_release_record.json"
    release=json.loads(open(release_path,encoding="utf-8").read())
    assert release.get("user_approved_for_publication") is True,f"Episode {n:03d} has no explicit user release approval"
    assert datetime.fromisoformat(release.get("target_due_at","")).astimezone(timezone.utc)==expected_due_utc,f"Episode {n:03d} release target differs from the fixed 14:00 slot"
    if n==6:
        assert release.get("speech_caption_offset_accepted") is True,"Episode 006's accepted ending offset is not recorded"
    if n==7:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-10-28-e007-v1.mp4","Episode 007 has no passing render QC record"
    if n==8:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-10-29-e008-v2.mp4","Episode 008 has no passing render QC record"
    if n==9:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-10-30-e009-v2.mp4","Episode 009 has no passing render QC record"
    if n==10:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-10-31-e010-v2.mp4","Episode 010 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 010 is missing final QC or live queue verification"
    if n==11:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-01-e011-v1.mp4","Episode 011 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 011 is missing final QC or live queue verification"
    if n==12:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-02-e012-v1.mp4","Episode 012 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 012 is missing final QC or live queue verification"
    if n==13:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-03-e013-v1.mp4","Episode 013 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 013 is missing final QC or live queue verification"
    if n==14:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-04-e014-v1.mp4","Episode 014 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 014 is missing final QC or live queue verification"
    if n==15:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-05-e015-v1.mp4","Episode 015 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 015 is missing final QC or live queue verification"
    if n==16:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-06-e016-v1.mp4","Episode 016 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 016 is missing final QC or live queue verification"
    if n==17:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-07-e017-v1.mp4","Episode 017 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 017 is missing final QC or live queue verification"
    if n==18:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-08-e018-v1.mp4","Episode 018 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 018 is missing final QC or live queue verification"
    if n==19:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-09-e019-v1.mp4","Episode 019 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 019 is missing final QC or live queue verification"
    if n==20:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-10-e020-v1.mp4","Episode 020 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 020 is missing final QC or live queue verification"
    if n==21:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-11-e021-v1.mp4","Episode 021 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 021 is missing final QC or live queue verification"
    if n==22:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-12-e022-v1.mp4","Episode 022 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 022 is missing final QC or live queue verification"
    if n==23:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-13-e023-v1.mp4","Episode 023 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 023 is missing final QC or live queue verification"
    if n==24:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-14-e024-v1.mp4","Episode 024 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 024 is missing final QC or live queue verification"
    if n==25:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-15-e025-v1.mp4","Episode 025 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 025 is missing final QC or live queue verification"
    if n==26:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-16-e026-v1.mp4","Episode 026 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 026 is missing final QC or live queue verification"
    if n==27:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-17-e027-v1.mp4","Episode 027 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 027 is missing final QC or live queue verification"
    if n==28:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-18-e028-v1.mp4","Episode 028 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 028 is missing final QC or live queue verification"
    if n==29:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-19-e029-v1.mp4","Episode 029 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 029 is missing final QC or live queue verification"
    if n==30:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-20-e030-v1.mp4","Episode 030 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 030 is missing final QC or live queue verification"
    if n==31:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-21-e031-v1.mp4","Episode 031 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 031 is missing final QC or live queue verification"
    if n==32:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-22-e032-v1.mp4","Episode 032 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 032 is missing final QC or live queue verification"
    if n==33:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-23-e033-v1.mp4","Episode 033 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 033 is missing final QC or live queue verification"
    if n==34:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-24-e034-v1.mp4","Episode 034 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 034 is missing final QC or live queue verification"
    if n==35:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-25-e035-v1.mp4","Episode 035 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 035 is missing final QC or live queue verification"
    if n==36:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-26-e036-v1.mp4","Episode 036 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 036 is missing final QC or live queue verification"
    if n==37:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-27-e037-v1.mp4","Episode 037 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 037 is missing final QC or live queue verification"
    if n==38:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-28-e038-v1.mp4","Episode 038 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 038 is missing final QC or live queue verification"
    if n==39:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-29-e039-v1.mp4","Episode 039 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 039 is missing final QC or live queue verification"
    if n==40:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-11-30-e040-v1.mp4","Episode 040 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 040 is missing final QC or live queue verification"
    if n==41:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-01-e041-v1.mp4","Episode 041 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 041 is missing final QC or live queue verification"
    if n==42:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-02-e042-v1.mp4","Episode 042 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 042 is missing final QC or live queue verification"
    if n==43:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-03-e043-v1.mp4","Episode 043 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 043 is missing final QC or live queue verification"
    if n==44:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-04-e044-v1.mp4","Episode 044 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 044 is missing final QC or live queue verification"
    if n==45:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-05-e045-v1.mp4","Episode 045 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 045 is missing final QC or live queue verification"
    if n==46:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-06-e046-v1.mp4","Episode 046 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 046 is missing final QC or live queue verification"
    if n==47:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-07-e047-v1.mp4","Episode 047 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 047 is missing final QC or live queue verification"
    if n==48:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-08-e048-v1.mp4","Episode 048 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 048 is missing final QC or live queue verification"
    if n==49:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-09-e049-v1.mp4","Episode 049 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 049 is missing final QC or live queue verification"
    if n==50:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-10-e050-v1.mp4","Episode 050 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 050 is missing final QC or live queue verification"
    if n==51:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-11-e051-v1.mp4","Episode 051 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 051 is missing final QC or live queue verification"
    if n==52:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-12-e052-v1.mp4","Episode 052 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 052 is missing final QC or live queue verification"
    if n==53:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-13-e053-v1.mp4","Episode 053 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 053 is missing final QC or live queue verification"
    if n==54:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-14-e054-v1.mp4","Episode 054 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 054 is missing final QC or live queue verification"
    if n==55:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-15-e055-v1.mp4","Episode 055 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 055 is missing final QC or live queue verification"
    if n==56:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-16-e056-v1.mp4","Episode 056 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 056 is missing final QC or live queue verification"
    if n==57:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-17-e057-v1.mp4","Episode 057 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 057 is missing final QC or live queue verification"
    if n==58:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-18-e058-v1.mp4","Episode 058 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 058 is missing final QC or live queue verification"
    if n==59:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-19-e059-v1.mp4","Episode 059 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 059 is missing final QC or live queue verification"
    if n==60:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-20-e060-v1.mp4","Episode 060 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 060 is missing final QC or live queue verification"
    if n==61:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-21-e061-v1.mp4","Episode 061 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 061 is missing final QC or live queue verification"
    if n==62:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-22-e062-v1.mp4","Episode 062 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 062 is missing final QC or live queue verification"
    if n==63:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-23-e063-v1.mp4","Episode 063 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 063 is missing final QC or live queue verification"
    if n==64:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-24-e064-v1.mp4","Episode 064 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 064 is missing final QC or live queue verification"
    if n==65:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-25-e065-v1.mp4","Episode 065 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 065 is missing final QC or live queue verification"
    if n==66:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-26-e066-v1.mp4","Episode 066 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 066 is missing final QC or live queue verification"
    if n==67:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-27-e067-v1.mp4","Episode 067 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 067 is missing final QC or live queue verification"
    if n==68:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-28-e068-v1.mp4","Episode 068 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 068 is missing final QC or live queue verification"
    if n==69:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-29-e069-v1.mp4","Episode 069 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 069 is missing final QC or live queue verification"
    if n==70:
        assert release.get("render_qc_passed") is True and release.get("video_path")=="published/jori-flimm-2026-12-30-e070-v1.mp4","Episode 070 has no passing render QC record"
        assert release.get("final_qc_run_id") and release.get("queue_check_run_id"),"Episode 070 is missing final QC or live queue verification"
repo=os.environ["GITHUB_REPOSITORY"]
version_suffix={6:"-v2",7:"-v1",8:"-v2",9:"-v2",10:"-v2",11:"-v1",12:"-v1",13:"-v1",14:"-v1",15:"-v1",16:"-v1",17:"-v1",18:"-v1",19:"-v1",20:"-v1",21:"-v1",22:"-v1",23:"-v1",24:"-v1",25:"-v1",26:"-v1",27:"-v1",28:"-v1",29:"-v1",30:"-v1",31:"-v1",32:"-v1",33:"-v1",34:"-v1",35:"-v1",36:"-v1",37:"-v1",38:"-v1",39:"-v1",40:"-v1",41:"-v1",42:"-v1",43:"-v1",44:"-v1",45:"-v1",46:"-v1",47:"-v1",48:"-v1",49:"-v1",50:"-v1",51:"-v1",52:"-v1",53:"-v1",54:"-v1",55:"-v1",56:"-v1",57:"-v1",58:"-v1",59:"-v1",60:"-v1",61:"-v1",62:"-v1",63:"-v1",64:"-v1",65:"-v1",66:"-v1",67:"-v1",68:"-v1",69:"-v1",70:"-v1"}.get(n,"")
media=f"https://raw.githubusercontent.com/{repo}/feature/jori-flimm-neustart-folge001/published/jori-flimm-{due.date().isoformat()}-e{n:03d}{version_suffix}.mp4"
if n==70:
 commit=release["render_commit"]
 assert len(commit)==40 and all(x in "0123456789abcdef" for x in commit),"Invalid render commit"
 pinned=f"https://raw.githubusercontent.com/{repo}/{commit}/{release['video_path']}"
 assert release.get("video_url")==pinned,"Episode 070 requires the exact reviewed MP4 URL"
 media=pinned

def gql(query,variables=None):
 req=urllib.request.Request("https://api.buffer.com",method="POST",data=json.dumps({"query":query,"variables":variables or {}}).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
 try:
  with urllib.request.urlopen(req,timeout=45) as resp:result=json.load(resp)
 except urllib.error.HTTPError as exc:raise RuntimeError(f"Buffer HTTP {exc.code}: {exc.read()[:400]!r}")
 if result.get("errors"):raise RuntimeError(str(result["errors"]))
 return result["data"]
for attempt in range(16):
 try:
  with urllib.request.urlopen(urllib.request.Request(media,method="HEAD"),timeout=20) as resp:
   if resp.status==200 and int(resp.headers.get("Content-Length","0"))>1000000:break
 except Exception:pass
 time.sleep(5)
else:raise RuntimeError("Public GitHub MP4 not reachable; refusing Buffer")
orgs=gql("query{account{organizations{id name}}}")["account"]["organizations"]
matches=[]
for org in orgs:
 channels=gql("query($id:OrganizationId!){channels(input:{organizationId:$id}){id name displayName service}}",{"id":org["id"]})["channels"]
 for c in channels:
  names={str(c.get(k,"")).strip().lower().lstrip("@") for k in ["name","displayName"]}
  if str(c.get("service","")).lower()=="tiktok" and "jori.flimm" in names:matches.append((org["id"],c["id"]))
assert len(matches)==1,"Jori channel not uniquely verified; MOTUS must not be used"
oid,channel=matches[0]
if n in (69,70):
 assert channel=='6ad948ea778b240e2f839607','Unexpected Jori channel ID'
 assert not a.replace_existing,'Replacement is disabled for these episodes'
query="query{posts(input:{organizationId:"+json.dumps(oid)+",filter:{status:[scheduled],channelIds:["+json.dumps(channel)+"]}}){edges{node{id text dueAt channelId}}pageInfo{hasNextPage}}}"
posts=gql(query)["posts"]
assert not posts["pageInfo"]["hasNextPage"],"Cannot check all scheduled posts"
scheduled_nodes=[edge["node"] for edge in posts["edges"]]
slot_conflicts=[x for x in scheduled_nodes
                if datetime.fromisoformat(x["dueAt"].replace("Z","+00:00")).astimezone(timezone.utc)==expected_due_utc
                and f"Jori & Flimm | Folge {n:03d}" not in (x.get("text") or "")]
assert not slot_conflicts,{"target_slot_already_occupied":slot_conflicts}
existing=[]
for edge in posts["edges"]:
 old=edge["node"]
 if f"Jori & Flimm | Folge {n:03d}" in (old.get("text") or ""):
  existing.append(old)
if a.replace_existing:
 assert len(existing)==1,"Scheduled episode post is not unique; refusing replacement"
 old=existing[0]
 mutation="""mutation($input:EditPostInput!){editPost(input:$input){__typename ... on PostActionSuccess{post{id status dueAt channelId assets{mimeType source}}} ... on MutationError{message}}}"""
 edited=gql(mutation,{"input":{"id":old["id"],"assets":[{"video":{"url":media,"metadata":{"thumbnailOffset":1000}}}]}})["editPost"]
 assert edited.get("__typename")=="PostActionSuccess",edited
 post=edited["post"]
 assert post.get("id")==old["id"] and post.get("status")=="scheduled" and post.get("channelId")==channel,post
 assert post.get("dueAt")==old.get("dueAt"),{"before":old.get("dueAt"),"after":post.get("dueAt")}
 assert any(x.get("source")==media for x in post.get("assets",[])),post
 print("JORI_BUFFER_POST_UPDATED_IN_PLACE",n,json.dumps(post,ensure_ascii=False))
 raise SystemExit(0)
if existing:
 assert len(existing)==1,"Duplicate scheduled episode posts detected"
 old=existing[0]
 assert datetime.fromisoformat(old["dueAt"].replace("Z","+00:00")).astimezone(timezone.utc)==expected_due_utc,{"actual_dueAt":old.get("dueAt"),"expected_dueAt":due.isoformat()}
 print("JORI_EPISODE_ALREADY_SCHEDULED",n,old["id"],old["dueAt"])
 raise SystemExit(0)
if n in (6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70):
 e=json.loads(open(f"kids/jori-flimm/relaunch-v2/episode_{n:03d}_story_draft.json",encoding="utf-8").read())
else:
 data=json.loads(open("kids/jori-flimm/relaunch-v2/staffel1_folgen_001_005.json",encoding="utf-8").read())
 e=next(x for x in data["episodes"] if x["episode_number"]==n)
if n==64:
 caption="Jori & Flimm | Folge 064: Ein Weihnachtslicht für euch. Jori, Flimm und der Sternenvogel wünschen euch frohe Weihnachten! #JoriUndFlimm #Weihnachten #Kindergeschichte #FroheWeihnachten"
else:
 caption=f"Jori & Flimm | Folge {n:03d}: {e['title']}. Die Geschichte geht weiter – mit einem neuen Rätsel! #JoriUndFlimm #Kindergeschichte #Rätsel #GeschichtenFürKinder"
mutation="""mutation($input:CreatePostInput!){createPost(input:$input){__typename ... on PostActionSuccess{post{id status dueAt channelId assets{mimeType source}}} ... on MutationError{message}}}"""
result=gql(mutation,{"input":{"text":caption,"channelId":channel,"schedulingType":"automatic","mode":"customScheduled","dueAt":due.isoformat(timespec="milliseconds"),"aiAssisted":True,"metadata":{"tiktok":{"isAiGenerated":True}},"assets":[{"video":{"url":media,"metadata":{"thumbnailOffset":1000}}}]}})["createPost"]
assert result.get("__typename")=="PostActionSuccess",result
post=result["post"]
assert post.get("status")=="scheduled" and post.get("channelId")==channel,post
assert datetime.fromisoformat(post["dueAt"].replace("Z","+00:00")).astimezone(timezone.utc)==expected_due_utc,{"actual_dueAt":post.get("dueAt"),"expected_dueAt":due.isoformat()}
print("JORI_BUFFER_SCHEDULED_CONFIRMED",n,json.dumps(post,ensure_ascii=False))













