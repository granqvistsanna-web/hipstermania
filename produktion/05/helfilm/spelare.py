from pathlib import Path
import json
a=json.load(open('klipp.json'))
Path('Balkongen.html').write_text(Path('spelare.mall').read_text().replace('__DATA__',json.dumps({k:a[k] for k in ('cuts','names')},ensure_ascii=False)))
