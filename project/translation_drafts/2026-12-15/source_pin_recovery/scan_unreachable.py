import subprocess,hashlib,json
from pathlib import Path
groups=[json.loads(x) for x in open('project/translation_drafts/2026-12-15/published_inventory/source_groups.jsonl')]
wanted={r['source_sha256']:r for r in groups if r['status']=='source-pin-unresolved'}
proc=subprocess.run(['git','fsck','--no-reflogs','--unreachable','--no-progress'],capture_output=True,text=True)
oids=[line.split()[2] for line in proc.stdout.splitlines() if line.startswith('unreachable blob ')]
p=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
found={}
for oid in oids:
 p.stdin.write((oid+'\n').encode());p.stdin.flush()
 h=p.stdout.readline().split()
 if len(h)!=3: continue
 data=p.stdout.read(int(h[2]));p.stdout.read(1)
 sha=hashlib.sha256(data).hexdigest()
 if sha in wanted: found[sha]=oid
p.stdin.close();p.wait()
print(json.dumps({'unresolved_groups':len(wanted),'unreachable_blobs_checked':len(oids),'matches':found},indent=2))
