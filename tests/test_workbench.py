import copy
import contextlib
import io
import json
import unittest
from unittest.mock import patch
import workbench as w

class WorkbenchTests(unittest.TestCase):
    def setUp(self):self.data=w.load()
    def test_count(self):self.assertEqual(len(self.data["items"]),4)
    def test_roles(self):self.assertEqual({x["role"] for x in self.data["items"]},w.ROLES)
    def corrupt(self,k,val,i=0):
        d=copy.deepcopy(self.data);d["items"][i][k]=val
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_duplicate(self):self.corrupt("id",self.data["items"][1]["id"])
    def test_invalid_sha(self):self.corrupt("commit","main")
    def test_url(self):self.corrupt("url","https://outside.invalid")
    def test_path(self):self.corrupt("readme","../secret")
    def test_license_path(self):self.corrupt("license_path","/etc/passwd")
    def test_scope(self):self.corrupt("verification","runtime-tested")
    def test_archived(self):self.corrupt("archived","false")
    def test_bad_release(self):
        d=copy.deepcopy(self.data);d["items"][3]["latest_stable_release"]["commit"]="main"
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_apisr_license(self):self.corrupt("license","MIT",3)
    def test_apisr_claim(self):self.corrupt("commercial_status","approved",3)
    def test_liveportrait_qualification(self):self.corrupt("license_review_en","MIT",1)
    def test_offline_plans(self):
        for profile in w.PROFILES:
            p=w.plan(self.data,profile)
            self.assertEqual(p["mode"],"review-only-no-execution")
            self.assertTrue(all(c["runtime"]=="not-tested" for c in p["components"]))
    def test_commercial_apisr(self):
        p=w.plan(self.data,"anime-video","commercial",["apisr"])
        self.assertEqual(p["components"][-1]["state"],"link-reference-only")
    def test_research_apisr(self):
        p=w.plan(self.data,"research-restoration","research")
        self.assertEqual(p["components"][0]["state"],"academic-research-reference-only")
        self.assertTrue(any("no permission" in n for n in p["notes"]))
    def test_commercial_liveportrait(self):
        p=w.plan(self.data,"portrait-motion","commercial")
        self.assertEqual(p["components"][1]["state"],"blocked-pending-licensed-detector-replacement")
    def test_story_video_limit(self):
        p=w.plan(self.data,"storyboard")
        self.assertTrue(any("TODO" in n for n in p["notes"]))
    def test_unknown(self):
        with self.assertRaises(w.InvalidCatalog):w.plan(self.data,"storyboard",additions=["unreviewed"])
    def test_dedup(self):
        self.assertEqual(len(w.plan(self.data,"storyboard",additions=["storydiffusion"])["components"]),1)
    def test_no_execution(self):
        with patch("socket.socket",side_effect=AssertionError("network")),patch("subprocess.Popen",side_effect=AssertionError("process")),contextlib.redirect_stdout(io.StringIO()) as b:
            self.assertEqual(w.main(["plan","--profile","storyboard"]),0)
        self.assertEqual(json.loads(b.getvalue())["mode"],"review-only-no-execution")
