# Quality assurance

## Local checks
- Build: PASS — 10 primary pages, 25 research entries and 20 updates.
- Static source/route check: PASS — all links to existing files/anchors checked against exact original Git tree and generated pages; XML feed and sitemap parse successfully.
- External URLs: structurally checked; individual HTTP availability not verified.
- Local browser unavailable: Chromium executable was absent and cloud browser could not connect to the local HTTP server. Automated Chromium browser QA completed successfully on GitHub Actions instead.

## Automated browser checks
Browser test script and non-deploying CI workflow exercise all ten pages at 1440, 768, and 390 pixels; check horizontal overflow, global controls, theme persistence, filters and JavaScript errors; screenshot homepage and main pages. Initial GitHub Actions run [51864866802](https://github.com/meleangelo/meleangelo.github.io/actions/runs/51864866802) passed all browser checks and uploaded 12 genuine screenshots. Reviewed full homepage at desktop, tablet and mobile plus dark mode and the principal pages. No horizontal overflow, JS errors, or functional-filter failures were detected by the test script. Minor final refinements balance the headline and eliminate an empty research-grid cell and redundant footer copy. Review the final run before merge.
