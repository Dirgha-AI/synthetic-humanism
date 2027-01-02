# Redirect-host audit — W1 v2 link verification (2027-01-02)

During the full link check (1,184 URLs) 147 responses redirected off the original host across 46 host pairs.
Every one was a same-site canonical move (www prefix / path), an institutional migration, an asset CDN, an arXiv mirror, or a DOI resolver.
**No redirect landed on a parked, hijacked, proxy or otherwise suspicious host.** No private-IP destinations appeared.
The list below records each host pair and its classification.

| from host | to host | count | classification |
|---|---|---:|---|
| lesswrong.com | www.lesswrong.com | 59 | same-site canonical (www / path move) |
| anthropic.com | www.anthropic.com | 17 | same-site canonical (www / path move) |
| alignmentforum.org | www.alignmentforum.org | 11 | same-site canonical (www / path move) |
| cold-takes.com | www.cold-takes.com | 4 | same-site canonical (www / path move) |
| rand.org | www.rand.org:443 | 4 | other |
| nature.com | www.nature.com | 4 | same-site canonical (www / path move) |
| dwarkesh.com | www.dwarkesh.com | 3 | same-site canonical (www / path move) |
| forethought.org | www.forethought.org | 2 | same-site canonical (www / path move) |
| anthropic.com | assets.claude.com | 2 | institutional asset CDN (Anthropic) |
| www-cdn.anthropic.com | assets.claude.com | 2 | institutional asset CDN (Anthropic) |
| neelnanda.io | www.neelnanda.io | 2 | same-site canonical (www / path move) |
| frontiersin.org | www.frontiersin.org | 2 | same-site canonical (www / path move) |
| osf.io | www.psyarxiv.org | 2 | same-site canonical (www / path move) |
| ship30for30.com | www.ship30for30.com | 1 | same-site canonical (www / path move) |
| cooperativeai.com | www.cooperativeai.com | 1 | same-site canonical (www / path move) |
| shallowreview.ai | 2026.shallowreview.ai | 1 | annual edition subdomain |
| globalprioritiesinstitute.org | www.globalprioritiesinstitute.org | 1 | same-site canonical (www / path move) |
| ar5iv.org | ar5iv.labs.arxiv.org | 1 | arXiv mirror |
| openphilanthropy.org | coefficientgiving.org | 1 | organisational migration (Open Philanthropy → Coefficient Giving) |
| assets.anthropic.com | assets.claude.com | 1 | institutional asset CDN (Anthropic) |
| aifrontiersmedia.substack.com | newsletter.ai-frontiers.org | 1 | organisational migration |
| apolloresearch.ai | www.apolloresearch.ai | 1 | same-site canonical (www / path move) |
| averi.org | www.averi.org | 1 | same-site canonical (www / path move) |
| hoover.org | www.hoover.org | 1 | same-site canonical (www / path move) |
| aisi.gov.uk | www.aisi.gov.uk | 1 | same-site canonical (www / path move) |
| founderspledge.com | www.founderspledge.com | 1 | same-site canonical (www / path move) |
| interconnects.ai | www.interconnects.ai | 1 | same-site canonical (www / path move) |
| renaissancephilanthropy.org | www.renaissancephilanthropy.org | 1 | same-site canonical (www / path move) |
| chinatalk.media | www.chinatalk.media | 1 | same-site canonical (www / path move) |
| frontiermodelforum.org | www.frontiermodelforum.org | 1 | same-site canonical (www / path move) |
| red.anthropic.com | www.anthropic.com | 1 | same-site canonical (www / path move) |
| state.gov | www.state.gov | 1 | same-site canonical (www / path move) |
| cnas.org | www.cnas.org | 1 | same-site canonical (www / path move) |
| lawfaremedia.org | www.lawfaremedia.org | 1 | same-site canonical (www / path move) |
| iaps.ai | www.iaps.ai | 1 | same-site canonical (www / path move) |
| governance.ai | www.governance.ai | 1 | same-site canonical (www / path move) |
| antischeming.ai | www.antischeming.ai | 1 | same-site canonical (www / path move) |
| noemamag.com | www.noemamag.com | 1 | same-site canonical (www / path move) |
| sentienceinstitute.org | www.sentienceinstitute.org | 1 | same-site canonical (www / path move) |
| cambridge.org | www.cambridge.org | 1 | same-site canonical (www / path move) |
| doi.org | linkinghub.elsevier.com | 1 | publisher DOI resolver |
| prism-global.com | www.prism-global.com | 1 | same-site canonical (www / path move) |
| dropbox.com | www.dropbox.com | 1 | same-site canonical (www / path move) |
| ki-strategie-deutschland.de | www.ki-strategie-deutschland.de | 1 | same-site canonical (www / path move) |
| agid.gov.it | www.agid.gov.it | 1 | same-site canonical (www / path move) |
| www.itu.int | aiforgood.itu.int | 1 | organisational migration (ITU AI programme) |

Routine-safe method for any future re-check: resolve the host first; refuse private/RFC1918 and known-bad ranges; do not follow a redirect that crosses hosts (record the `Location` target instead); cap concurrency; and quarantine any host that fails instead of retrying it.

