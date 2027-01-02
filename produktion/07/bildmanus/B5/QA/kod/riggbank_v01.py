"""Föredra de omålande, verifierade komprimerade lagren på den här datorn.
Med tom buffert används basfilen precis som i v00.
"""
from pathlib import Path
import json,inspect,hashlib
def register(sp4,qa):
 d=qa/'kontroll'
 index=d/'riggbank-v01.json';path=d/'riggbank-v01.bin'
 if not index.is_file() or not path.is_file():return
 status=json.loads(index.read_text())
 assert status['offset']==path.stat().st_size
 sums={s[66:]:s[:64] for s in (d/'b5-v00.sha256').read_text().splitlines()}
 buf=path.open('rb')
 table=status['table']
 def pull(key):
  name=str(key)
  if name not in table:return (sp4.tmp/f'ansikten/{key}.bin').read_bytes()
  offset,size=table[name]
  buf.seek(offset)
  raw=buf.read(size)
  assert hashlib.sha256(raw).hexdigest()==sums['../../kod/prov/ansikten/'+name+'.bin']
  return raw
 if hasattr(sp4,'cached_sprite'):return
 body=inspect.getsource(sp4.sprite)
 key="(tmp/f'ansikten/{key}.bin').read_bytes()"
 assert body.count(key)==1
 sp4.pull=pull;sp4.cached_sprite=True
 exec(body.replace(key,'pull(key)'),sp4.__dict__)

