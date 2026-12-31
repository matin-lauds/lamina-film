"""Offline checks with isolated, non-musical test impulses. No downloaded inputs."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]/"skills"/"lamina-film"/"scripts"
sys.path.insert(0, str(SCRIPTS))
import analyze_beats
import film
import score


def pulses():
    sr = analyze_beats.SR
    times = np.r_[.675+np.arange(16)*.5, 8.675+np.arange(22)*.375]
    y = np.zeros(sr*17,dtype=np.float32)
    r = np.random.default_rng(27)
    for t in times:
        start = round(sr*t)
        y[start:start+400] = .31*r.uniform(-1,1,400)*np.exp(-np.arange(400)/90)
    return times,y


class ClockTest(unittest.TestCase):
    def test_observed_pulse(self):
        times, x = pulses()
        cue = analyze_beats.analyze(x)
        self.assertGreater(cue["confidence"],.45)
        np.testing.assert_allclose(cue["beats"],times,atol=.015)
        self.assertTrue(any(abs(t-8.675) < .02 for t in cue["sections"]))
        self.assertEqual(analyze_beats.analyze(x*0)["beats"],[])

    def test_manual_join(self):
        p=film.prepare(score.compose({"duration":6},25,scenes=["lamina","vernier","reaction"],
                                    cuts=[2,3,4],titles=["Fold|of Light"]))
        self.assertEqual([s["start"] for s in p["shots"]],[0,50,75,100])
        self.assertEqual(p["frames"],150)
        for shot in p["shots"]:
            t = film.poses(shot)
            self.assertAlmostEqual(t[shot["hit"]-shot["start"]],shot["phase"][1])
        p["effects"]=[15,63]
        self.assertEqual([f for f,_ in film.events_for(p)],[15,63])

    def test_round_once(self):
        beats = np.arange(.31,30,60/118.75).tolist()
        p=score.compose({"duration":30,"beats":beats},30)
        self.assertEqual(p["beats"],[int(t*30+.5) for t in beats if int(t*30+.5)<900])
        self.assertTrue(set(p["beats"]) & {s["start"] for s in p["shots"]})
        for invalid in ([1.,1.001], [-.2], [2.,1.], [4.]):
            with self.assertRaises(ValueError):
                score.compose({"duration":4},cuts=invalid)
        with self.assertRaises(ValueError):
            score.compose({"duration":2},scenes=["apex","bloom"],cuts=[1,1.6])

    def test_mechanism(self):
        p=film.prepare(score.compose({"duration":1,"accents":[.2,.48,.8]},25,scenes=["strobe"]))
        self.assertEqual([f for f,_ in film.events_for(p)],[5,12,20])
        self.assertIn(p["shots"][0]["hit"],[5,12,20])
        self.assertNotIn("strobe",[s["scene"] for s in score.compose({"duration":20})["shots"]])

    def test_continuous_finish(self):
        p=film.prepare(score.compose({"duration":10},scenes=["apex","current"],
                                    titles=["Inward","Outward"]))
        a,_,b,c=p["shots"]
        self.assertEqual(c["phase"][-1],a["phase"][0])
        self.assertEqual(b["phase"][-1],c["phase"][0])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg tools unavailable")
class ExportTest(unittest.TestCase):
    def test_portable_export(self):
        with tempfile.TemporaryDirectory() as d:
            def run(tool,*args,ok=True):
                r=subprocess.run([sys.executable,str(SCRIPTS/tool),*args],cwd=d,
                                 stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
                self.assertEqual(ok, r.returncode==0, r.stdout)
                return r.stdout
            with wave.open(str(Path(d)/"timing.wav"),"wb") as f:
                f.setparams((1,2,analyze_beats.SR,0,"NONE","uncompressed"))
                f.writeframes((pulses()[1]*32767).astype("<i2").tobytes())
            run("film.py","--height","288","--engine","cpu","--audio","timing.wav","--start",".2",
                "--duration","2","--scenes","current,lamina","--effects-at","6,30","-o","test.mp4")
            plan=json.loads((Path(d)/"test.json").read_text())
            self.assertEqual(plan["frames"],50)
            self.assertEqual(plan["audio_start"],.2)
            self.assertEqual(plan["effects"],[6,30])
            msg=run("review.py","test.mp4","--plan","test.json","-o","frames.jpg")
            self.assertIn("fast start yes",msg)
            self.assertIn("bt709 / bt709 / bt709 / tv",msg)
            self.assertIn("Audio aac",msg)
            self.assertGreater((Path(d)/"frames.jpg").stat().st_size,1000)
            run("film.py","-o","test.mp4",ok=False)


if __name__=="__main__":
    unittest.main()
