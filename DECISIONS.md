# Decisions

## Independent research lab rather than a conventional academic CV
The homepage organizes substantive research into four programs and highlights papers, code and updates. The design uses warm paper, deep green, restrained terracotta, serif titles, a real archived portrait and a clearly labeled conceptual dependency-network illustration. The design is original; the site does not claim to represent a formal institution or staffed lab.

## Framework
The old site uses R Markdown and Bootstrap 3 with pre-rendered root HTML. Quarto would be a good long-term option for an extensive technical blog, and Astro would offer flexible components; neither was available locally without dependency installation. For this first implementation, a single dependency-free Python generator produces the existing static URL scheme from structured JSON data and the preserved teaching R Markdown. Optional new Markdown notes use installed Pandoc with MathML. Plain HTML/CSS/JS avoids a bundler, NPM dependency updates and migration of many binaries. The generated files are checked into the repository for GitHub Pages.

## Source of truth
The public August 2025 repository is the primary source of facts and publication metadata. The original Rmds, site libraries, photograph, CV and files are not removed. There are legacy copies of replaced HTML pages at root (legacy-*.html). Existing URLs continue to resolve. The website content uses Wayfair in the past tense, based on Angelo's stated departure; no new employer or departure date is asserted. Confirm this before merge. The existing academic CV is intentionally unchanged and may need refreshing.

Research directions in AI and pricing are framed as questions, not claimed completed research, performance results or a formal lab. A verified CRAN package (bigergm) and the verified 2014 Marketing Letters publication date/DOI were added. Unverified abstracts, author order and BibTeX records are not inferred. The publication renderer supports those fields if supplied. Google Scholar points to a search rather than a guessed personal profile URL.

## Deployment
Keep all work on the website-redesign branch; draft PR only. The CI workflow validates and captures renders rather than deploying. The existing Pages publishing configuration should be confirmed by Angelo before merge or enabling a GitHub Actions deploy workflow. Merging to the currently configured publishing branch may automatically change production.

## Focused content review — December 25, 2026
- Headline is exactly “Networks, markets and AI”. The intro uses verified areas of expertise from a prior application resume: econometric modeling, causal inference, machine learning, network science and counterfactual simulation. No private employer projects, metrics, new credentials or current role are added. That resume is older than the departure context already recorded here; it does not establish a current employer. The specific LinkedIn/social-simulation application versions were not located.
- Four programs remain. Software dependencies and systemic risk belong to economics of network formation, now the homepage feature. The existing projects.html#software-networks fragment remains as an alias to that program.
- Every paper has a nonempty tags array, replacing the exclusive topic field. Filtering matches membership in any tag; search/status/year still combine with that selection. Related-paper lists remain curated and may cross-list the same underlying publication.
- All 25 records were reviewed. Homophily/community structure at scale, business-card networks and software networks cross-list formation and large-network econometrics. Spectral SBM/covariate and neural-estimation papers carry Machine learning tags; spectral embeddings and neural estimation are method labels, not claims about AI market agents. Variational inference alone is not labeled AI or ML. Sparse in-progress/archive records receive conservative title-supported tags, with no new method/results assertions. The AI/pricing program remains explicitly an agenda.
- The strategic software dependency paper gains the requested CRAN bigergm resource. Existing venues, authors, status, dates, DOI, paper URLs and resource links are retained.
- Angelo subsequently confirmed his prior Wayfair Pricing Algorithms role and Assistant/Associate Professor of Economics roles at Johns Hopkins Carey Business School. Both homepage and About now include this history in past tense, without employment dates or a current-role claim.
