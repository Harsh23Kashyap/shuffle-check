from pathlib import Path
import hashlib,json,shutil,subprocess,sys,tempfile
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,'acquire.py'],cwd=root,check=True)
for manifest in ['FROZEN.json','WEBSITE_RELEASE.json']:
 for name,digest in json.loads((root/manifest).read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
subprocess.run([sys.executable,'check.py'],cwd=root,check=True)
with tempfile.TemporaryDirectory()as folder:
 p=Path(folder)
 for name in ['run.py','SOURCE_LEDGER.json']:shutil.copy(root/name,p/name)
 shutil.copytree(root/'sources/upstream',p/'sources/upstream')
 subprocess.run([sys.executable,str(p/'run.py')],check=True,stdout=subprocess.DEVNULL)
 for name in ['cases.json','summary.json']:assert(root/'results'/name).read_bytes()==(p/'results'/name).read_bytes(),name
subprocess.run([sys.executable,'check_preflight.py'],cwd=root,check=True)
subprocess.run(['node','check_browser_math.mjs'],cwd=root,check=True)
print('Fresh source run matches both canonical files; frozen hashes and browser projection pass.')
