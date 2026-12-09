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

