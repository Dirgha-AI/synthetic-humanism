# Resources — Synthetic Humanism safety library

A link-verified reading library for AI safety, governance and ethics. Each row is a short, original
one-line characterisation plus a link to the original work — no source text is reproduced.

## Files

| File | What it is |
|---|---|
| `safety-library-index.csv` | The expanded library: 1,118 entries (1,050 v1 + 68 W2 regional additions), 20 columns |
| `safety-library-index.md` | Human-readable index, regional before/after tables, method and the full entry list |
| `safety-library-index-v1.csv` | The frozen 1,050-entry v1 index delivered by SANC-905 (unchanged) |
| `canon-addendum-2027-01.csv` | SANC-917 addendum: 34 probe/control papers (same schema) |
| `book-isbn-supplement.csv` | 32 books with ISBN-13, publisher, year and a legitimate catalogue link |
| `link-check-log.csv` | Per-link HTTP status, final URL, attempt count and n-gram overlap values (2027-01-02) |
| `ngram-overlap-report.md` | Plagiarism/overlap report against fetched source text |
| `regional-gap-report.md` | Regional distribution before/after and remaining gaps |
| `bluedot-curriculum-audit.csv` | The BlueDot Impact curriculum audit rows from v1 |
| `schema.json` | JSON Schema for the index and the addendum |
| `safety-reading-companion-public.epub` | Public-safe companion EPUB (own summaries + links only) |
| `redirect-host-audit.md` | The 46 off-domain redirect host pairs from the link pass, all benign |
| `quarantine-list.txt` | Hosts that failed / needed replacement during the pass |
| `tools/linkcheck_safe.py` | Safe re-checker: resolves hosts, refuses private ranges, never follows a cross-host redirect, caps concurrency |
| `host-sweep-2027-01.md` / `host-sweep-log.csv` | Per-hop host sweep of all 1,184 links (0 flagged hosts, 0 drops) |

The internal BlueDot full-text EPUB (`bluedot-complete-internal.epub`) is **not** in this repository
and must never be committed: the repo is public and the BlueDot text is © BlueDot Impact.

## Headline numbers (2027-01-02)

- **1,118** library entries, **34** addendum papers, **32** books.
- **1,184/1,184** links returned **HTTP 200** on 2 January 2027.
- Regional distribution before: 1,043 Western / Anglophone (US–UK-led), 4 UK, 2 EU, 1 US; zero China/India/Japan/Korea.
  After: + China 23, India 11, Japan 7, South Korea 5, EU 8, other European national 4, Council of Europe 1,
  international/multilateral 6, Africa 1, Southeast Asia 1.
- N-gram check: the 68 W2 additions, 34 addendum entries and 32 book notes share **no** 5-token sequence with the
  fetched source text; the frozen v1 summaries share at most an 8-token technical fragment (no full sentence).
  See `ngram-overlap-report.md`.

## How to regenerate

The repository carries the data, not the crawler. To rebuild:

1. Re-fetch each link in a CSV (browser user-agent, rate-limited), record status and date.
2. Re-run the n-gram comparison of `one_line_why` against the fetched text.
3. Rebuild the Markdown and EPUB from the CSV.

## Notes

- Summaries are our own words; links go to the originals, sometimes behind publisher paywalls (abstracts open).
- Classical Chinese and Indian texts point to public-domain editions (Chinese Text Project, Archive.org, Project Madurai, sacred-texts).
- Government and standards links point to official sites; two Japanese METI pages use Internet Archive snapshots
  because METI now serves a bot challenge.
