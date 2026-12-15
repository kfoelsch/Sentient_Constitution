"""Compare pinned English lines as a rough translation-work proxy. No API usage is measured."""
from pathlib import Path
import subprocess,re,difflib,json,argparse

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--current", default="origin/work", help="Git revision for current English")
args=parser.parse_args()
def blob(rev,path): return subprocess.check_output(['git','show',rev+':'+path],text=True)
def norm(s):
 out=[]
 for line in s.splitlines():
  line=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',line)
  line=re.sub(r'<[^>]+>','',line)
  line=re.sub(r'^\s*#{1,6}\s*\d+(?:\.\d+)*[.)]?\s+','',line)
  line=' '.join(line.strip().split())
  if line:out.append(line)
 return out
files=[
('core_03.000_definitions_home.md','da1576d8d','core_03.000_definitions_home.md'),
('subcore_03.010_definition_structure.md','da1576d8d','subcore_03.010_definition_structure.md'),
('subcore_03.020_definition_integrity.md','da1576d8d','subcore_03.020_definition_integrity.md'),
('subcore_03.030_burden_traceability_verification.md','da1576d8d','subcore_03.030_burden_traceability_verification.md'),
('subcore_10.040_standing_measurement.md','067ac0cdbd0178e154ee55a1d1c908818f4555dd','core_12.000_standing_measurement.md')]
for current,rev,oldpath in files:
 old=blob(rev,oldpath); new=blob(args.current,current)
 a,b=norm(old),norm(new)
 m=difflib.SequenceMatcher(None,a,b,autojunk=False)
 changed=sum(len(' '.join(b[j:k])) for tag,i,h,j,k in m.get_opcodes() if tag!='equal')
 total=sum(map(len,b))
 print(json.dumps(dict(source=current,english_chars=len(new),normalized_chars=total,changed_normalized_chars=changed,changed_pct=round(100*changed/total),lines=len(b))))
