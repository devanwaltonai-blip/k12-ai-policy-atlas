[Overview](README.md) · [State directory](States.md)

# Methods and data dictionary

For the 2,486-institution research edition, see the [edition 7 methods](docs/edition-7/methods.txt) and [research dataset](docs/edition-7/atlas-edition-7.zip). The material below documents the original wiki snapshot.

The December 9, 2026 snapshot includes an initial 500 schools with ten per state. The 600 and 700 comparison groups each add two schools per state to the previous balanced group. Other expansions prioritized available vendor documents, school policies, independent schools and rural locations. The 1,000-school list preserves an earlier selection. These lists contain IDs that resolve to the current records. Equal state counts do not correct selection bias.

Searches targeted local handbooks, approved application lists, board policies, technology pages, classroom guidance, procurement files and private school materials. Search leads included school directories, district sites and K12 AI Policy. Searches favored larger systems with publicly searchable material and private institutions serving upper grades. The selection favors distinct sources, a private school in every state and variety in locale. Within district rosters, conventional school names and secondary grades were preferred, with grade-specific matching where identified. Some online programs, charter schools and private school networks are included. The choices are purposive and unweighted. Older handbooks and drafts may have been superseded.

## School identity and geography

Public rosters use the [NCES EDGE school and agency files](https://nces.ed.gov/programs/edge/Geographic/SchoolLocations) for 2024–25. Twelve-digit school IDs usually join to an agency through the first seven digits. The Alabama School of Mathematics and Science uses its agency record. The combined Charlo and Belgrade systems each span separate elementary and secondary agency IDs. The New York City source covers a citywide system, with schools selected from Geographic District 1. Hawaiʻi uses the state district.

Private matches use the [NCES Private School Universe Survey](https://nces.ed.gov/surveys/pss/pssdata.asp), mostly 2023–24. Tower Hill uses 2019–20 and Parkersburg Catholic uses 2021–22. The Holy Family and Rapid City Catholic roster entries are network proxies for Mazzuchelli and St. Thomas More. GRACE is represented at network level. St. Johnsbury Academy, The Potomac School, Riverdale Country School, Mid-Pacific Institute and St. George’s School use direct institutional identification without a matched locale. Private and public roster years precede this review. School openings, closures and name changes may affect these matches.

[NCES locale codes](https://nces.ed.gov/programs/edge/Geographic/LocaleBoundaries) 11–13 are shown as Urban, 21–23 as Suburban, 31–33 as Town and 41–43 as Rural. This describes the location of the campus or roster proxy. It cannot describe an online school’s student population. All states include both sectors. Every state includes at least one urban, one suburban and one rural institution. Towns are kept separate from rural communities.

## Reading the evidence

The review label is the main topic of the record. **Teacher** and **Teacher direction** describe assignment-level controls. **Tiered** indicates variation by grade, role or access level. **Exclusive** refers only to the stated product category, grades and devices. **Restriction** and **Restricted** include partial limits. **Integrity** and **Integrity or safety** can address misconduct or data handling without answering which tools are available. **Tool list or review** includes approval procedures as well as product lists.

Keep **Staff evidence**, **Agreement only**, **Financial record**, **Reporting**, **Context only**, **Draft or meeting** and **Unresolved** separate when estimating student permissions. Missing tool names are unknown. A school may explicitly deny access to one product while permitting another. Avoid inferring an OpenAI, Google or Anthropic contract from an application’s underlying model. A privacy agreement documents terms. A quote supplies a proposed price. A signed order supplies commercial terms. Payment and renewal require separate evidence.

## How the files fit together

All four exports use UTF-8 JSON Lines. Preserve IDs as strings, including leading zeroes. Null means unavailable or inapplicable. An empty product list leaves access unknown.

- **records.jsonl** has one row per institution. The key is `id`. Use `state`, `sector`, `locale` and `cohort` to select schools. Check `scope` for the level at which the evidence applies. The field `source_sample_n` counts schools tied to this review. The `profile` path opens a wiki page.
- **sources_all.jsonl** has one row per linked `evidence_id`. Join on that field. The `summary` is editorial. The `excerpt` is a short quotation where available. Inspect `url`, `page` and `additional_links` for context. The `capture` field describes how evidence was reviewed. Internal `source_ids` identify supporting materials and may differ from the review ID.
- **tools.jsonl** links a product to an `evidence_id` and an evidence label. A product can have several roles. Filter by `evidence` before counting approvals. Check the review for age limits and exceptions.
- **agreements.jsonl** uses `id` for each document. Match it to entries in `agreement_ids`. Some documents concern entities outside the roster. Read `party`, `type`, `note`, `url` and `page` together. A recorded amount alone cannot establish payment. The SHA-256 refers to the reviewed file.

Deduplicate by evidence ID for textual analysis. A single review can reference several documents, and distinct reviews may reuse boilerplate. Older handbooks may have been replaced. The public edition omits raw caches, extended contexts and third-party PDFs. Follow the original links to verify wording.
