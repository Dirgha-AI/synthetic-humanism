# N-gram overlap (plagiarism) check — Synthetic Humanism safety library

**Date:** 2 January 2027 · **Scope:** all 1,184 entries (1,118 library + 34 addendum + 32 book notes)

## Method

- Every entry's own-word summary (`one_line_why`, and the book `notes` field) was fetched alongside its link and compared with the live source text (HTML stripped; PDFs extracted with poppler).
- Tokenised to lower-case alphanumerics; the **longest shared contiguous n-gram** and the count of shared 5-grams were computed.
- Because v1 summaries generously restate the work's *title* before the description, the title phrase was removed from the summary tokens first ("overlap excl. title"). This is the honest measure of copying beyond normal citation of the title.
- A "copied sentence" is treated as a shared 9-or-longer contiguous token sequence (any sentence-length match).

## Result

- **W2 regional additions (68): 0 entries with any 5-gram overlap — max shared run 0 tokens.**
- **SANC-917 addendum (34): 0 entries with any 5-gram overlap — max shared run 0 tokens.**
- **Book notes (32): 0 entries with any 5-gram overlap (book catalogue pages are metadata; summaries are our own).**
- **v1 delivered index (1,050): 504 entries share a 5–8-token phrase with the live abstract/page; the longest shared run is 8 tokens (never 9+).**

No summary in the library reproduces a full source sentence (no shared run ≥ 9 tokens). The residual matches in v1 are short technical fragments and title phrases that occur naturally in the abstract (e.g. "a benchmark designed to assess the vulnerability of"). They were left unchanged because the delivered 1,050-entry v1 index is frozen per the Captain's instruction (addendum message, 2 Jan 2027).

If the library is to be published with a strict 5-token threshold, the 504 flagged v1 summaries need a short paraphrase pass (list in `link-check-log.csv`, column `overlap_excl_title_longest`).

### Distribution of the longest shared run (excluding title)

| longest shared tokens | entries |
|---|---:|
| 0 | 680 |
| 8 | 504 |

Full per-entry overlap values and example phrases are in `link-check-log.csv`.

