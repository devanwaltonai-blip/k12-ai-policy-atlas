# K–12 AI Policy Atlas

[Explore the Atlas](https://devanwaltonai-blip.github.io/k12-ai-policy-atlas/) · [Download edition 7](docs/edition-7/atlas-edition-7.zip) · [Review the methods](docs/edition-7/methods.txt) · [Cite the dataset](#citation-and-reuse)

How much can a district policy tell us about what students may do with AI? Edition 7 connects 2,486 U.S. K–12 institutions across 50 states to 1,004 source reviews. A companion collection codes 2,060 vendor PDFs for document type, subscriber identity, model-training terms, and pricing.

At [Princeton Day School](evidence/P14_286.md), Gemini is listed for students aged 13 and up, and its use still requires teacher permission and documentation. In the procurement records, a TalkingPoints contract for Ithaca names the purchasing cooperative and specifies a per-student price. These are different kinds of evidence about access to AI. [Explore vendor evidence](https://devanwaltonai-blip.github.io/k12-ai-policy-atlas/#vendor)

## Research edition 7

The [dataset ZIP](docs/edition-7/atlas-edition-7.zip) contains the analysis tables, codebook, independent model decisions, adjudication notes, verification software and documentation. The models agreed on 8,042 of 8,240 field decisions. All 198 disagreements were checked against the source pages. Read the [disagreement table](docs/edition-7/disagreements.csv) for both original answers and the final decision. The directory includes 2,172 public and 314 private institutions. Institutions can share a review. Deliberate selection and document availability limit national prevalence estimates.

## December 9 wiki snapshot

The following standalone tables and profiles preserve the initial 1,183-institution edition. The [live directory](https://devanwaltonai-blip.github.io/k12-ai-policy-atlas/#schools) and edition 7 ZIP contain the expanded collection.

| File | Rows | Unit |
|---|---:|---|
| [records.jsonl](docs/data/records.jsonl) | 1,183 | One institution with location, scope, summary and source link |
| [sources_all.jsonl](docs/data/sources_all.jsonl) | 855 | One linked review with a short excerpt where available |
| [tools.jsonl](docs/data/tools.jsonl) | 782 | A product and evidence label within a review |
| [agreements.jsonl](docs/data/agreements.jsonl) | 83 | A vendor or financial document with party and source |

For balanced state counts, select the IDs in the [600-school](docs/data/sample600.txt) or [700-school](docs/data/sample700.txt) list. The [1,000-school roster](docs/data/sample1000.txt) preserves the earlier expanded selection. These are subsets of the full release.

Run this example from the repository root with Python 3. It prints the rural private school count and the number of distinct reviews those schools share.

```python
import json
from pathlib import Path

def read(name):
    with (Path("docs/data") / name).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]

schools = read("records.jsonl")
reviews = {r["evidence_id"]: r for r in read("sources_all.jsonl")}
rural = [s for s in schools if s["sector"] == "Private" and s["locale"] == "Rural"]
texts = {s["evidence_id"]: reviews[s["evidence_id"]] for s in rural}
print(len(rural), len(texts))
```

Run `python validate.py` to check file counts, identifiers, cross-references and local wiki links.

## Citation and reuse

Walton, D. (2026). K–12 AI Policy Atlas (Version 7.0.0) [Data set]. Zenodo. https://github.com/devanwaltonai-blip/k12-ai-policy-atlas/releases/tag/v7.0.0

[Devan Walton, ORCID 0009-0009-4905-7976](https://orcid.org/0009-0009-4905-7976) · [Citation metadata](CITATION.cff) · [Reuse terms](LICENSE.md)

Devan Walton’s original Atlas data, annotations, and guides are licensed under CC BY 4.0. Third-party policies, excerpts, and vendor materials retain their existing rights.

[Submit a correction](https://github.com/devanwaltonai-blip/k12-ai-policy-atlas/issues/new) with the record ID, public source, page, and effective date when available.
