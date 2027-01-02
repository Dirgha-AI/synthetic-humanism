# Redirect-host audit — W1 v2 host sweep (2027-01-02)

Scope: all 1,184 library links (1,118 index + 34 addendum + 32 book catalogues), resolved hop by hop.
The sweep observed **160 off-domain hops across 49 unique host pairs**. Every one is a same-site canonical move (www/path),
an institutional migration, an asset CDN, an arXiv mirror or a DOI resolver. **No host was parked, hijacked, private-range, or a proxy/tunnel/mining endpoint.**
The sweep flagged 0 hosts.

| from host | to host | hops | classification |
|---|---|---:|---|
| lesswrong.com | www.lesswrong.com | 59 | same-site canonical (www / path) |
| anthropic.com | www.anthropic.com | 19 | same-site canonical (www / path) |
| alignmentforum.org | www.alignmentforum.org | 11 | same-site canonical (www / path) |
| cold-takes.com | www.cold-takes.com | 4 | same-site canonical (www / path) |
| rand.org | www.rand.org | 4 | same-site canonical (www / path) |
| nature.com | www.nature.com | 4 | same-site canonical (www / path) |
| www.nature.com | idp.nature.com | 4 | Nature identity-proxy login then back to article |
| idp.nature.com | www.nature.com | 4 | Nature identity-proxy login then back to article |
| dwarkesh.com | www.dwarkesh.com | 3 | same-site canonical (www / path) |
| www-cdn.anthropic.com | assets.claude.com | 3 | institutional asset CDN / Anthropic site move |
| forethought.org | www.forethought.org | 2 | same-site canonical (www / path) |
| www.anthropic.com | assets.claude.com | 2 | institutional asset CDN / Anthropic site move |
| neelnanda.io | www.neelnanda.io | 2 | same-site canonical (www / path) |
| frontiersin.org | www.frontiersin.org | 2 | same-site canonical (www / path) |
| osf.io | psyarxiv.org | 2 | OSF Preprints → PsyArXiv canonical preprint |
| psyarxiv.org | www.psyarxiv.org | 2 | same-site canonical (www / path) |
| ship30for30.com | www.ship30for30.com | 1 | same-site canonical (www / path) |
| cooperativeai.com | www.cooperativeai.com | 1 | same-site canonical (www / path) |
| shallowreview.ai | 2026.shallowreview.ai | 1 | annual edition subdomain |
| globalprioritiesinstitute.org | www.globalprioritiesinstitute.org | 1 | same-site canonical (www / path) |
| ar5iv.org | ar5iv.labs.arxiv.org | 1 | arXiv mirror |
| openphilanthropy.org | coefficientgiving.org | 1 | organisational migration (Open Philanthropy → Coefficient Giving) |
| assets.anthropic.com | www-cdn.anthropic.com | 1 | institutional asset CDN / Anthropic site move |
| aifrontiersmedia.substack.com | newsletter.ai-frontiers.org | 1 | organisational newsletter migration |
| apolloresearch.ai | www.apolloresearch.ai | 1 | same-site canonical (www / path) |
| averi.org | www.averi.org | 1 | same-site canonical (www / path) |
| hoover.org | www.hoover.org | 1 | same-site canonical (www / path) |
| aisi.gov.uk | www.aisi.gov.uk | 1 | same-site canonical (www / path) |
| founderspledge.com | www.founderspledge.com | 1 | same-site canonical (www / path) |
| interconnects.ai | www.interconnects.ai | 1 | same-site canonical (www / path) |
| renaissancephilanthropy.org | www.renaissancephilanthropy.org | 1 | same-site canonical (www / path) |
| chinatalk.media | www.chinatalk.media | 1 | same-site canonical (www / path) |
| frontiermodelforum.org | www.frontiermodelforum.org | 1 | same-site canonical (www / path) |
| lawfaremedia.org | www.lawfaremedia.org | 1 | same-site canonical (www / path) |
| red.anthropic.com | www.anthropic.com | 1 | institutional asset CDN / Anthropic site move |
| state.gov | www.state.gov | 1 | same-site canonical (www / path) |
| cnas.org | www.cnas.org | 1 | same-site canonical (www / path) |
| iaps.ai | www.iaps.ai | 1 | same-site canonical (www / path) |
| governance.ai | www.governance.ai | 1 | same-site canonical (www / path) |
| antischeming.ai | www.antischeming.ai | 1 | same-site canonical (www / path) |
| noemamag.com | www.noemamag.com | 1 | same-site canonical (www / path) |
| sentienceinstitute.org | www.sentienceinstitute.org | 1 | same-site canonical (www / path) |
| cambridge.org | www.cambridge.org | 1 | same-site canonical (www / path) |
| doi.org | linkinghub.elsevier.com | 1 | publisher DOI resolver |
| prism-global.com | www.prism-global.com | 1 | same-site canonical (www / path) |
| dropbox.com | www.dropbox.com | 1 | same-site canonical (www / path) |
| ki-strategie-deutschland.de | www.ki-strategie-deutschland.de | 1 | same-site canonical (www / path) |
| agid.gov.it | www.agid.gov.it | 1 | same-site canonical (www / path) |
| www.itu.int | aiforgood.itu.int | 1 | organisational migration (ITU AI programme) |

Note: `nature.com` issues an identity-proxy hop (`idp.nature.com`) and returns to the article on `www.nature.com`; the two `psyarxiv.org` hops land on the same preprint id.
Any future sweep should use `tools/linkcheck_safe.py` (host resolution + private-range refusal + no cross-host auto-follow, capped concurrency).

