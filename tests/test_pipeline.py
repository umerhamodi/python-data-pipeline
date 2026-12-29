import unittest,tempfile,os,sys;sys.path.insert(0,".");from src.pipeline import run
class T(unittest.TestCase):
 def test_report(self):
  with tempfile.TemporaryDirectory() as d:
   r=run("data/sample.csv",os.path.join(d,"r.json"));self.assertEqual(r["valid"],3);self.assertEqual(r["total_revenue"],400.5);self.assertEqual(len(r["quarantined"]),2)
