#!/usr/bin/env python3
"""Only the approved standard episode 077 on @jori.flimm."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, os, re, urllib.request

REPO='TamasHuettenheber/Motus-autamation'
CHANNEL='6ad948ea778b240e2f839607'
DUE='2027-01-06T13:00:00.000Z'
VIDEO='published/jori-flimm-2027-01-06-e077-v1.mp4'
BASE=Path('kids/jori-flimm/relaunch-v2')
FLAGS=('approved_for_buffer','render_qc_passed','actual_mp4_visual_spotcheck','tiktok_safezone_checked','full_bleed_right_edge_checked','five_or_more_new_scenes','story_continuity_checked','flimm_consistency_checked','jori_pronouns_checked','sulafat_free_tier_verified','subtitle_text_and_sync_checked','riddle_question_and_clues_visible','solution_follows_pause','cliffhanger_checked','python_syntax_checked')

def require(ok,msg):
    if not ok: raise ValueError(msg)

def check_record(r):
    require(r['episode_number']==77 and r['episode_type']=='standard' and r['title']=='Der Atem unter den Steinen' and r['status']=='READY_FOR_BUFFER','Wrong episode or final approval missing')
    require(r['target_due_at']=='2027-01-06T14:00:00+01:00' and r['target_channel']=='@jori.flimm','Wrong calendar or channel')
    require(all(r.get(k) is True for k in FLAGS),'Incomplete standard QC')
    require(70<r['duration_seconds']<180 and abs(r['measured_mp4_silence_seconds']-7)<=.2 and r['safe_x']==[60,540],'Duration or safe area gate')
    require(all(type(r.get(k)) is int and r[k]>0 for k in ('preview_run_id','final_qc_run_id','queue_check_run_id')),'Missing QC or queue receipts')
    require(r['video_path']==VIDEO and bool(re.fullmatch(r'[0-9a-f]{40}',r['render_commit'])),'Unpinned media')
    require(r['video_url']==f"https://raw.githubusercontent.com/{REPO}/{r['render_commit']}/{VIDEO}",'Unexpected media URL')
    require(bool(re.fullmatch(r'[0-9a-f]{64}',r['video_sha256'])),'Missing MP4 checksum')
    return r['video_url']

def due(x):return datetime.fromisoformat(x.replace('Z','+00:00')).astimezone(timezone.utc)

def check_queue(posts):
    require(posts.get('pageInfo',{}).get('hasNextPage') is False,'Queue is incomplete')
    nodes=[x['node'] for x in posts['edges']]
    require(all(x['channelId']==CHANNEL for x in nodes),'Queue contains a different channel')
    existing=[x for x in nodes if re.search(r'\bFolge\s+0?77\b',x.get('text') or '',re.I)]
    occupied=[x for x in nodes if due(x['dueAt'])==due(DUE)]
    if not existing and not occupied:return None
    require(len(existing)==1 and len(occupied)==1 and existing[0]['id']==occupied[0]['id'],'Episode or date already occupied; no mutation')
    return existing[0]['id']

def main():
    require(os.environ.get('GITHUB_REPOSITORY')==REPO,'Wrong repo')
    r=json.loads((BASE/'episode_077_release_record.json').read_text())
    media=check_record(r)
    require(datetime.now(timezone.utc)<due(DUE),'Slot is in the past')
    local=Path(VIDEO).read_bytes()
    require(hashlib.sha256(local).hexdigest()==r['video_sha256'],'Checkout MP4 differs from QC')
    with urllib.request.urlopen(media,timeout=35) as res:
        require(res.status==200 and res.read(len(local)+1)==local,'GitHub raw MP4 differs from QC')
    key=os.environ.get('BUFFER_API_KEY','').strip()
    require(bool(key),'Buffer connection unavailable')
    def gql(query,variables=None):
        data=json.dumps({'query':query,'variables':variables or {}}).encode()
        req=urllib.request.Request('https://api.buffer.com',method='POST',data=data,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=45) as res:result=json.load(res)
        require(not result.get('errors'),str(result.get('errors')))
        return result['data']
    orgs=gql("query{account{organizations{id name}}}")['account']['organizations']
    matches=[]
    for org in orgs:
        cn=gql('query($id:OrganizationId!){channels(input:{organizationId:$id}){id name displayName service}}',{'id':org['id']})['channels']
        for c in cn:
            if c['service'].lower()=='tiktok' and 'jori.flimm' in {str(c.get(k,'')).lower().lstrip('@') for k in ('name','displayName')}:
                matches.append((org['id'],c['id']))
    require(len(matches)==1 and matches[0][1]==CHANNEL,'Jori TikTok not unambiguously verified')
    oid,ch=matches[0]
    query='query{posts(input:{organizationId:'+json.dumps(oid)+',filter:{status:[scheduled],channelIds:['+json.dumps(ch)+']}}){edges{node{id text dueAt channelId}}pageInfo{hasNextPage}}}'
    existing=check_queue(gql(query)['posts'])
    if existing:
        print('JORI_E077_ALREADY_SCHEDULED',existing);return
    mutation='mutation($input:CreatePostInput!){createPost(input:$input){__typename ... on PostActionSuccess{post{id status dueAt channelId assets{mimeType source}}} ... on MutationError{message}}}'
    payload={'text':'Jori & Flimm | Folge 077: Der Atem unter den Steinen. Welcher Stein ist leichter als zwei Kiesel? Rätsle mit! #JoriUndFlimm #Kindergeschichte #Raetsel','channelId':ch,'schedulingType':'automatic','mode':'customScheduled','dueAt':DUE,'aiAssisted':True,'metadata':{'tiktok':{'isAiGenerated':True}},'assets':[{'video':{'url':media,'metadata':{'thumbnailOffset':1000}}}]}
    result=gql(mutation,{'input':payload})['createPost']
    require(result.get('__typename')=='PostActionSuccess',str(result))
    post=result['post']
    require(bool(re.fullmatch(r'[0-9a-f]{24}',post['id'])) and post['status']=='scheduled' and post['channelId']==CHANNEL and due(post['dueAt'])==due(DUE) and any(x['source']==media for x in post['assets']),'Buffer response did not confirm exact target')
    print('JORI_BUFFER_SCHEDULED_CONFIRMED 77',json.dumps(post,ensure_ascii=False))

if __name__=='__main__':main()
