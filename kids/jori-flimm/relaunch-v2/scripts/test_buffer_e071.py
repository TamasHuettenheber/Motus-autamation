import unittest
from github_followup_buffer_e071 import CHANNEL,DUE,FLAGS,REPO,SOURCE,VIDEO,check_queue,check_record

class SilvesterGate(unittest.TestCase):
    def setUp(self):
        self.r=dict.fromkeys(FLAGS,True)
        self.r.update(episode_number=71,episode_type='holiday_special_new_years_eve',title='Ein Stern für das neue Jahr',status='READY_FOR_BUFFER',target_due_at='2026-12-31T14:00:00+01:00',target_channel='@jori.flimm',holiday_exception_source_commit=SOURCE,duration_seconds=33,safe_x=[60,540],preview_run_id=1,final_qc_run_id=1,queue_check_run_id=2,video_path=VIDEO,render_commit='a'*40,video_url=f'https://raw.githubusercontent.com/{REPO}/{"a"*40}/{VIDEO}',video_sha256='b'*64)
    def test_only_approved_episode_and_verified_mp4(self):
        self.assertEqual(check_record(self.r),self.r['video_url'])
        for k,v in [('episode_number',72),('duration_seconds',41),('jori_body_gesture_mouth_motion',False),('target_due_at','2027-01-01T14:00:00+01:00'),('target_channel','@motus'),('video_url','https://example.com/v.mp4')]:
            with self.subTest(k=k),self.assertRaises(ValueError):check_record(dict(self.r,**{k:v}))
    def test_exact_once_queue(self):
        n={'id':'one','text':'Jori & Flimm | Folge 071: Silvester','dueAt':DUE,'channelId':CHANNEL}
        q=lambda nodes,more=False:dict(edges=[{'node':x} for x in nodes],pageInfo={'hasNextPage':more})
        self.assertIsNone(check_queue(q([])))
        self.assertEqual(check_queue(q([n])),'one')
        for q0 in [q([],True),q([n,n]),q([dict(n,text='Other episode')]),q([dict(n,dueAt='2026-12-30T13:00:00Z')]),q([dict(n,channelId='other')])]:
            with self.assertRaises(ValueError):check_queue(q0)
