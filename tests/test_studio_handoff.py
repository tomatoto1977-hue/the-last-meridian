import hashlib,json,tempfile,unittest,wave,zipfile,io
from pathlib import Path
from src.studio_handoff import HandoffError,validate_package,ingest,SOURCE_CUE_SHEET_BLOB,MODEL_REV,VOICE_CATALOG_REV,RUNTIME,VOICE_ID

def wav_bytes():
 b=io.BytesIO()
 with wave.open(b,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(b'\\x00\\x00'*24000)
 return b.getvalue()
def make_zip(path,mutate=None):
 raw=wav_bytes(); files={'CREDIT.txt':b'Phonon 31M / Bryony; preserve Apache-2.0 and MIT/Apache notices.\\n'}; cues=[]
 for i in range(1,31):
  cid=f'NAR-{i:03d}'; name=f'audio/{cid}_Bryony_take01.wav';files[name]=raw;cues.append({'cue_id':cid,'audio_path':name,'audio_sha256':hashlib.sha256(raw).hexdigest(),'source_text_sha256':hashlib.sha256(cid.encode()).hexdigest(),'duration_ms':1000})
 m={'schema':'tlm.studio-handoff.v1','project_id':'THE_LAST_MERIDIAN','episode_id':'EP01','batch_id':'ep01-bryony-20270102-r01','source_cue_sheet_blob_sha':SOURCE_CUE_SHEET_BLOB,'engine':'phonon','model_id':'gradium/phonon-31m-en','model_revision':MODEL_REV,'runtime':RUNTIME,'voice_catalog':'gradium/phonon-voices','voice_catalog_revision':VOICE_CATALOG_REV,'voice_name':'Bryony','voice_id':VOICE_ID,'rights_status':'COMMERCIAL_USE_CLEARED','fallback_used':False,'cues':cues}
 if mutate: mutate(m,files)
 files['manifest.json']=json.dumps(m).encode()
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for n,v in files.items():z.writestr(n,v)
class Tests(unittest.TestCase):
 def test_valid_30_cue_package(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';make_zip(p);m,f=validate_package(p);self.assertEqual(len(m['cues']),30);self.assertEqual(len(f),32)
 def test_wrong_voice(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';make_zip(p,lambda m,f:m.update(voice_id='bad'))
   with self.assertRaises(HandoffError):validate_package(p)
 def test_fallback_forbidden(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';make_zip(p,lambda m,f:m.update(fallback_used=True))
   with self.assertRaises(HandoffError):validate_package(p)
 def test_source_mismatch(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';make_zip(p,lambda m,f:m.update(source_cue_sheet_blob_sha='0'*40))
   with self.assertRaises(HandoffError):validate_package(p)
 def test_audio_hash_mismatch(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';make_zip(p,lambda m,f:f.update({'audio/NAR-001_Bryony_take01.wav':b'bad'}))
   with self.assertRaises(HandoffError):validate_package(p)
 def test_path_traversal(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';make_zip(p)
   with zipfile.ZipFile(p,'a') as z:z.writestr('../escape.txt',b'no')
   with self.assertRaises(HandoffError):validate_package(p)
 def test_no_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.zip';dest=Path(d)/'out';make_zip(p);ingest(p,dest)
   with self.assertRaises(HandoffError):ingest(p,dest)
if __name__=='__main__':unittest.main()
