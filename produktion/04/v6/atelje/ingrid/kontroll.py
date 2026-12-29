"""Run Ateljé's frame and track checks without replacing its own report."""
from pathlib import Path
import importlib.util
import json

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('atelje_check', here.parent/'kontroll.py')
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
check.tmp = check.tmp.parent/'ingrid-png'
check.tmp.mkdir(exist_ok=True, parents=True)
check.ref = check.movie
movie = here/'Toalettkon-Ingrid-PNG-16x9.mp4'
report = check.scan(movie)
result = json.dumps(report, ensure_ascii=False, indent=2)
(here/'kontroll.json').write_text(result+'\n')
print(result)
