import unittest
from github_followup_buffer_e074 import CHANNEL,DUE,FLAGS,REPO,VIDEO,check_queue,check_record

class StandardEpisodeGate(unittest.TestCase):
    def setUp(self):
        self.r=dict.fromkeys(FLAGS,True)
        self.r.update(episode_number=74,episode_type='standard',title='Der Tropfen, der sich teilte',status='READY_FOR_BUFFER',target_due_at='2027-01-03T14:00:00+01:00',target_channel='@jori.flimm',duration_seconds=108,measured_mp4_silence_seconds=7.0,safe_x=[60,540],preview_run_id=1,final_qc_run_id=1,queue_check_run_id=2,video_path=VIDEO,render_commit='a'*40,video_url=f'https://raw.githubusercontent.com/{REPO}/{"a"*40}/{VIDEO}',video_sha256='b'*64)
    def test_only_approved_episode_and_verified_mp4(self):
        self.assertEqual(check_record(self.r),self.r['video_url'])
        for k,v in [('episode_number',73),('duration_seconds',41),('measured_mp4_silence_seconds',6),('riddle_question_and_clues_visible',False),('target_due_at','2027-01-04T14:00:00+01:00'),('target_channel','@motus'),('video_url','https://example.com/v.mp4'),('video_sha256','bad')]:
            with self.subTest(k=k),self.assertRaises(ValueError):check_record(dict(self.r,**{k:v}))
    def test_exact_once_queue(self):
        n={'id':'one','text':'Jori & Flimm | Folge 074: Tropfen','dueAt':DUE,'channelId':CHANNEL}
        q=lambda nodes,more=False:dict(edges=[{'node':x} for x in nodes],pageInfo={'hasNextPage':more})
        self.assertIsNone(check_queue(q([])))
        self.assertEqual(check_queue(q([n])),'one')
        for q0 in [q([],True),q([n,n]),q([dict(n,text='Other episode')]),q([dict(n,dueAt='2026-12-30T13:00:00Z')]),q([dict(n,channelId='other')])]:
            with self.assertRaises(ValueError):check_queue(q0)
