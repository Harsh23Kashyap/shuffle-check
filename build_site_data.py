from pathlib import Path
import json
root=Path(__file__).resolve().parent
(root/'site/data.json').write_text(json.dumps({name:json.loads((root/'results'/file).read_text()) for name,file in [('cases','cases.json'),('summary','summary.json')]},separators=(',',':'))+'\n')
