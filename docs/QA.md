# Quality assurance

## Local checks
- Build: PASS — 10 primary pages, 25 research entries and 20 updates.
- Static source/route check: PASS — all links to existing files/anchors checked against exact original Git tree and generated pages; XML feed and sitemap parse successfully.
- External URLs: structurally checked; individual HTTP availability not verified.
- Browser: unable to run locally because Chromium's executable was not present. Cloud browser could not connect to the local HTTP server. No screenshots were fabricated or claimed.

## Automated browser checks
Browser test script and non-deploying CI workflow exercise all ten pages at 1440, 768, and 390 pixels; check horizontal overflow, global controls, theme persistence, filters and JavaScript errors; screenshot homepage and main pages. Inspect the actual CI outcome and captured images before approving the PR.
