from pathlib import Path
import hashlib, json, re
import pymupdf

P = Path(__file__).resolve().parent
R = P.parents[2]
paths = [f for f in R.rglob('*') if f.is_file() and '.git' not in f.parts and 'PPT_终版交付' not in f.parts]
baseline = {str(f.relative_to(R)): hashlib.sha256(f.read_bytes()).hexdigest() for f in paths}
dest = P / 'validation/baseline_hashes.json'
if not dest.exists():
    dest.write_text(json.dumps(baseline, ensure_ascii=False, indent=2), encoding='utf8')
else:
    original = json.loads(dest.read_text(encoding='utf8'))
    print('Original files unchanged:', original == baseline)
print('Baseline files:', len(baseline), 'gitattributes:', baseline.get('.gitattributes'))
for name, pages in [('SANS_Ukraine2015.pdf', [3,4,8,13,14]), ('R03_source.pdf', [14])]:
    doc = pymupdf.open(R/'sources'/name)
    for i in pages:
        print(name, 'PDF', i+1)
        print(doc[i].get_text())
