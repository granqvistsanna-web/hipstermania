"""Tunga bildlager skapas lokalt vid byggning och kan återskapas från zip-filen."""
from pathlib import Path
import tempfile
root=Path(tempfile.gettempdir())/'hipstermania-001-finklipp'
def asset(name):
 return str(root/name)
if __name__=='__main__':
 import zipfile
 root.mkdir(exist_ok=True)
 with zipfile.ZipFile('../../tempo-001/Bildlager.zip') as f:
  for obj in f.infolist():
   if obj.filename.startswith(('frames/','tempo/','slut0/')):
    p=root/obj.filename
    if not p.exists() or p.stat().st_size!=obj.file_size:f.extract(obj,root)
 print(root)
