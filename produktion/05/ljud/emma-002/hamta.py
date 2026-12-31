import os, urllib.request as u, json,datetime,pathlib
def get(path):
 return u.urlopen(u.Request("https://api.elevenlabs.io/v1/history"+path, headers={'xi-api-key':os.environ['ELEVENLABS_API_KEY']})).read()
for a in json.loads(get('?page_size=30'))['history']:
 t=datetime.datetime.fromtimestamp(a['date_unix'])
 if a['voice_name']=='Emma 1' and t.date()==datetime.date(2026,12,30) and t.hour>=19 and a['source']=='STS':
  target=pathlib.Path('Emma-1-'+t.strftime('%H%M%S')+'.mp3')
  print(target,a['state'],a['text'] if not target.exists() else '')
  if target.exists() or a['state']!='created':continue
  target.write_bytes(get('/'+a['history_item_id']+'/audio'))
  target.with_suffix('.json').write_text(json.dumps({k:a[k] for k in ['history_item_id','source','date_unix','voice_name','text']},ensure_ascii=False))
