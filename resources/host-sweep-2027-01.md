# Canon host sweep — full library (2027-01-02)

**Scope:** all 1,184 links (1,118 expanded index + 34 addendum + 32 book catalogue links).
**Trigger:** InstaBox abuse-host flag on the dock (01:51 UTC), resolved by sweeping every hop rather than trusting final redirects.

## Method

- Every hop resolved with redirects disabled: each URL and its `Location` target recorded.
- Each destination host's **every** resolved address checked: private, loopback, link-local, multicast, reserved → refused (0 hit).
- Hostname term check (pool / miner / mining / proxy / tunnel / onion / tor2web / vpn / parked / sedo / dan.com / afternic) and body-term check (domain-for-sale text, mining pool, stratum+tcp, "you have been hacked") → 0 hit.
- Concurrency capped at 3 with 0.3 s spacing.
- Cross-checked against the 46 redirect pairs from the previous link pass (now 49 with the extra hops the sweep recorded).

## Result

- **Hosts checked:** 1,184 URLs resolving to 222 unique hosts (including redirect targets) (plus redirect destinations).
- **Flagged hosts:** 0. **Quarantined / dropped:** 0.
- **Off-domain hops:** 160 across 49 unique host pairs; every one is a same-site `www`/path canonical move, institutional migration (Open Philanthropy → Coefficient Giving, ITU AI programme, AI Frontiers newsletter, OSF → PsyArXiv), asset CDN (`assets.claude.com`), arXiv mirror, or DOI resolver. Full table in `redirect-host-audit.md`.
- **Transients:** 2 × HTTP 429 (web.archive.org), 1 × timeout (elaw.klri.re.kr), 1 × connection reset (www.unesco.org) — all rechecked sequentially and returned HTTP 200.
- **v1 target vs summary:** 13 v1 links finish on a different registrable domain or path than listed. Each was opened and its final page title checked:
  - system cards moved to `assets.claude.com` (same PDF content);
  - `ar5iv.org/pdf/1805.00899.pdf` → ar5iv HTML of arXiv 1805.00899 ("AI safety via debate");
  - Open Philanthropy RFP → Coefficient Giving (same page);
  - AI Frontiers Substack → newsletter.ai-frontiers.org (same article);
  - `red.anthropic.com/2025/biorisk` → anthropic.com/research/biorisk ("LLMs and biorisk");
  - OSF Preprints → PsyArXiv (same preprint ids `sntva_v3`, `tz6an_v2`);
  - `shallowreview.ai/overview` → `2026.shallowreview.ai` (Shallow Review of Technical AI Safety, 2026);
  - doi.org → Elsevier linkinghub (same article, PII S1364661325002864).
  **No v1 link's current target had drifted to a different work than its summary describes.**

## Files

Per-URL hop chains and states: `host-sweep-log.csv` (repo: `resources/host-sweep-log.csv`).
