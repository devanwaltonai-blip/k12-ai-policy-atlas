"""Validate the published snapshot without network access."""
from pathlib import Path
import json, re, collections
root=Path(__file__).resolve().parent
data=root/'docs/data'
def load(n):
    return [json.loads(t) for t in (data/(n+'.jsonl')).read_text('utf8').splitlines()]
schools,reviews,tools,docs=map(load,['records','sources_all','tools','agreements'])
R={x['id']:x for x in schools}
S={x['evidence_id']:x for x in reviews}
A={x['id']:x for x in docs}
assert len(R)==len(schools)==1183 and len(S)==len(reviews)==855
assert len(A)==len(docs)==83 and len(tools)==782
assert {x['evidence_id']for x in schools}==set(S)
assert len({x['state']for x in schools})==50
assert sum(x['sector']=='Private'and x['locale']=='Rural' for x in schools)==54
for n in (600,700,1000):
    ids=(data/f'sample{n}.txt').read_text('utf8').splitlines()
    assert len(ids)==len(set(ids))==n and set(ids)<=R.keys()
    if n<1000:
        assert set(collections.Counter(R[i]['state'] for i in ids).values())=={n//50}
for x in schools+reviews+tools:
    assert (root/x['profile']).is_file() and x['evidence_id'] in S
    assert set(x.get('agreement_ids',[]))<=A.keys()
for i,x in S.items():
    assert set(x['school_ids'])=={k for k,v in R.items() if v['evidence_id']==i}
    assert len(x['school_ids'])==x['school_count']
for f in root.rglob('*.md'):
    t=f.read_text('utf8')
    assert not re.search(r'(?i)file:///|[a-z]:\\users\\|@|github_pat_|ghp_|localhost|[?&](token|sig|api_key|access_token)=',t), f
    for url in re.findall(r'\]\((<[^>]+>|[^)]+)\)',t):
        u=url.strip('<>').split('#')[0]
        if not u or u.startswith(('https://','http://')):continue
        assert (f.parent/u).is_file(), (f,u)
print('Verified 1,183 institutions, 855 reviews, 782 tool entries, 83 vendor records and local wiki links.')

# The edition 7 directory and research archive are distinct from the historical wiki snapshot.
import csv, zipfile
edition = root/'docs'/'edition-7'
def parse_jsonl(raw):
    return [json.loads(line) for line in raw.splitlines() if line]
with zipfile.ZipFile(edition/'atlas-edition-7.zip') as archive:
    institutions = parse_jsonl(archive.read('data/institutions.jsonl'))
    decisions = parse_jsonl(archive.read('data/field_decisions.jsonl'))
    assert archive.read('data/disagreements.csv') == (edition/'disagreements.csv').read_bytes()
directory = parse_jsonl((edition/'institutions.jsonl').read_bytes())
assert len(directory) == len(institutions) == len({r['id'] for r in directory}) == 2486
for web, frozen in zip(directory, institutions):
    for key in frozen:
        if key in ('profile','evidence_profile'):
            path = frozen[key]
            assert web[key] == (path if path and (root/path).is_file() else None)
        else:
            assert web[key] == frozen[key]
    assert web['primary_url'].startswith(('https://','http://'))
disputes = json.loads((edition/'decisions.json').read_bytes())
with (edition/'disagreements.csv').open(encoding='utf-8-sig', newline='') as f:
    csv_rows = list(csv.DictReader(f))
assert len(disputes) == len(csv_rows) == 198 and len(decisions) == 8240
assert [(r['case'],r['field']) for r in disputes] == [(r['case'],r['field']) for r in decisions if r['openai'] != r['google']]
for row, source in zip(disputes, csv_rows):
    assert all(value == source[key] for key,value in row.items())
zenodo = json.loads((root/'.zenodo.json').read_bytes())
assert zenodo['upload_type']=='dataset' and zenodo['creators'][0]['orcid']=='0009-0009-4905-7976'
print('Verified the edition 7 directory, 8,240 field decisions and all 198 source-linked disagreements.')
