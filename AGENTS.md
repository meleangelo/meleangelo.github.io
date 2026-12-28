# Website maintenance instructions

- Read PLAN.md, DECISIONS.md and docs/CONTENT_INVENTORY.md before editing.
- Edit content/*.json, content/notes/*.md, teaching.Rmd, or the shared generator/styles; do not hand-edit generated HTML.
- Run python scripts/build.py and python scripts/check.py after any edits; run scripts/browser_check.py when Chromium/Playwright is available.
- Preserve all original public URLs, PDFs, code, and research files. Never delete research assets without Angelo's explicit approval. Public legacy HTML copies (legacy-*.html, README.html) were removed by owner request.
- Do not invent publications, abstracts, data, affiliations, results, author ordering or exact dates. Mark drafts and research directions as such.
- Use an isolated branch, never push or deploy to production without approval; create a draft PR for review.
