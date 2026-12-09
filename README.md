# K–12 AI Policy Atlas

[**Explore the interactive atlas**](https://devanwaltonai-blip.github.io/k12-ai-policy-atlas/) · [Browse all 50 states](States.md) · [Vendor records](Agreements.md) · [Methods and data dictionary](Methods.md) · [Download ZIP](https://github.com/devanwaltonai-blip/k12-ai-policy-atlas/archive/refs/heads/main.zip)

What can students use? Who decides? What did a school actually buy? This December 9, 2026 snapshot connects **1,183 US K–12 institutions** to school handbooks, district rules, classroom guidance, product lists and procurement documents. It includes **869 public and 314 private institutions**, including 54 rural private schools.

The [Princeton Day School review](evidence/P14_286.md) illustrates why the distinctions matter. Gemini appears on the approved list for ages 13 and up. Students still need teacher permission, documentation and citations. [Stillwater Christian School](evidence/P14_282.md) credits ChatGPT for help drafting a policy that limits students to vetted tools. That credit alone cannot establish student access.

## Download and analyze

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

## Interpretation

Schools were selected deliberately, with a preference for publicly available evidence. This sample cannot establish national prevalence. District guidance can cover several schools, and some evidence applies to just one course. A missing product name leaves access unknown. A signed privacy agreement alone cannot establish a paid purchase or student permission. Check dates and primary sources before relying on a rule.

## Citation and reuse

Suggested citation — *K–12 AI Policy Atlas*. December 9, 2026 snapshot. https://github.com/devanwaltonai-blip/k12-ai-policy-atlas. Include the commit hash for reproducible work and cite the original documents for individual policy claims.

The public edition includes structured records, editorial summaries, short excerpts and links to the original publishers. Full third-party texts and signed PDFs are excluded. Original publishers retain their rights. No blanket license is granted for third-party material.

[Report a correction](https://github.com/devanwaltonai-blip/k12-ai-policy-atlas/issues/new) with a school or evidence ID, the source URL, the effective date and the specific change. Please omit personal student information.
