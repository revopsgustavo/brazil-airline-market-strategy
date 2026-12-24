import fetch,os,json,hashlib,requests
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
good=b'abcde'
def record(b):return ['ops','teste','data',None,len(b),hashlib.sha256(b).hexdigest()]
class Response:
 url='teste'
 def __init__(self,b,length=500,fail=False):
  self.b,self.fail=b,fail
  self.headers={} if length is None else {'Content-Length':str(length)}
 def raise_for_status(self):pass
 def iter_content(self,n):
  yield self.b
  if self.fail:raise requests.ConnectionError('interrompido')
root=Path.cwd()
with TemporaryDirectory() as tmp,patch.dict(fetch.MANIFEST,ops=record(good)),patch('fetch.time.sleep'):
 os.chdir(tmp)
 Path('raw').mkdir()
 p=Path('raw/ops')
 meta=Path('raw/ops.meta')
 for bad in [Response(b'abc',fail=True),Response(b'abc'),Response(b'abc',None),Response(b'xxxxx',5),Response(good)]:
  with patch('fetch.requests.get',return_value=bad) as req:
   try:fetch.get('ops')
   except RuntimeError:pass
   else:raise AssertionError('parcial aceito')
   assert req.call_count==3 and not list(Path('raw').iterdir())
 p.write_bytes(b'abc')
 meta.write_text(json.dumps(record(b'abc')))
 with patch('fetch.requests.get',side_effect=[Response(b'abc'),Response(good,5)]) as req:
  fetch.get('ops')
  fetch.get('ops')
  assert req.call_count==2 and p.read_bytes()==good
  assert json.loads(meta.read_text())[4:]==record(good)[4:]
 meta.write_text('{')
 with patch('fetch.requests.get',return_value=Response(good,5)) as req:
  fetch.get('ops')
  assert req.call_count==1
 os.chdir(root)
print('OK interrupção, truncamento, tamanho, hash, limpeza, recuperação e reutilização')
