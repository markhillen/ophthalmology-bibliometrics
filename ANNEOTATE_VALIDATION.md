# External validation vs Anne O'Tate (July 2026)

Anne O'Tate (arrowsmith.psych.uic.edu) is an independent, open PubMed
term-frequency tool. We ran each therapy area's exact PubMed query in Anne
O'Tate and compared its journal and author rankings with our pipeline.
Raw captures: `<repo>/validation/anneotate_<topic>.json`.

| Topic | Anne O'Tate job | AO records | our corpus |
|---|---|--:|--:|
| CXL | 486677 | 2,887 | 2,853 |
| Keratoconus | 486740 | 11,354 | 10,664 |
| Refractive surgery | 487399 | 9,844 | 9,483 |

(AO counts are slightly higher because it does not apply our post-fetch
non-ophthalmic relevance filter.)

## Journals — near-perfect concordance (validates our base counts)

| Topic | top-10 overlap | Spearman ρ (top-20) | #1 journal (both) |
|---|:--:|:--:|---|
| CXL | 10/10 | 0.99–1.00 | Cornea (307 / 307) |
| Keratoconus | 10/10 | 0.99 | Cornea (1096 / —) |
| Refractive surgery | 10/10 | 0.99 | J Refract Surg (1663 / 1655) |

Journal counts match almost exactly (e.g. RS: J Refract Surg 1663 vs 1655;
J Cataract Refract Surg 1500 vs 1453). This confirms our corpus and journal
tabulation against an independent tool.

## Authors — concordant at the top, and the differences ARE our value-add

Anne O'Tate counts raw author name-strings with **no disambiguation**, so its
author rankings are contaminated by lumped common surnames — and the
contamination scales with each field's East-Asian authorship:

| Topic | top-10 author overlap | AO top-20 that are common-surname lumps | notes |
|---|:--:|:--:|---|
| CXL | 9/10 | 3 | AO ranks "Seiler T" #3 by merging the two Theo Seilers; we split them (Seiler T → #13). Author ρ = 0.97 over shared. |
| Keratoconus | 7/10 | 6 | AO #2 is a raw "Wang Y"; we resolve it by institution. |
| Refractive surgery | 6/10 | 11 | Over half of AO's top-20 (Wang Y, Zhang Y, Li Y, Chen Y, Zhang J, Wang X, Wang Z, Kim J/E …) are undisambiguated lumps; even AO's #1 "Zhou X" (230) merges Xingtao Zhou (Fudan, our 188) with other Zhou X. |

## What our pipeline does BEYOND Anne O'Tate

Anne O'Tate = raw PubMed term-frequency counts. On top of the same corpus,
our pipeline adds:

- **Author disambiguation** — ORCID + curated heuristics + OpenAlex author-ID
  cross-check (Anne O'Tate has none; hence its common-surname lumping).
- **Country & institution resolution via OpenAlex/ROR** — fixes affiliation-
  string errors; enables country, per-capita, and institutional analysis.
- **Citation metrics** — OpenAlex citation counts, citation efficiency
  (cites/paper), and efficiency ranks (Anne O'Tate reports none of these).
- **Per-capita normalization** (publications per million population).
- **Bradford analysis** and journal concentration ratios.
- **Multi-period time windows** (all-time … last-5yr) revealing shifts such as
  China overtaking the USA.
- **Collaboration networks** (author- and country-level).
- **A reproducible, interactive local interface** with downloadable data.

**Suggested manuscript framing:** Anne O'Tate independently validates our base
journal counts (ρ ≈ 0.99) and the top authors of the field; the points where
they diverge — author disambiguation and everything downstream of it — are
precisely the value this pipeline adds.
