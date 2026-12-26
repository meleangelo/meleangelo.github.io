# Angelo Mele — personal research website

A static, project-led research portfolio. The website-redesign branch proposes an independent research lab visual direction without changing the live site.

## Preview locally

```sh
git clone https://github.com/meleangelo/meleangelo.github.io.git
cd meleangelo.github.io
git switch website-redesign
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000
```

Open http://localhost:8000/. The committed HTML also works directly on GitHub Pages. No framework, package manager or Python dependencies are required for the existing pages.

## Update content

- `content/profile.json`: name, biography, links and homepage statement.
- `content/programs.json`: research programs and links to existing paper records.
- `content/publications.json`: publications, working papers, work in progress, archived projects; overlapping `tags` (shown and matched by the tag filter); optional `doi`, `abstract`, `bibtex` values.
- `content/software.json`: software and replication resources.
- `content/updates.json`: dated announcements.
- `content/notes/`: optional dated Markdown articles. Pandoc is required when a note is present; its HTML5/MathML output supports equations, fenced code blocks and tables. Start each note with `# Title`.
- `teaching.Rmd`: original teaching record.
- `scripts/build.py`, `assets/site.css`, `assets/site.js`: shared layout, appearance and behavior.

Run the build and link check, then commit the generated pages alongside source changes. Original public assets and sources are retained (including legacy HTML copies).

## Browser quality checks

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/browser_check.py
```

This runs the pages at desktop, tablet and mobile sizes, verifies filtering and theme controls, and writes JPEG previews to docs/preview/. CI is configured to upload screenshots as a review artifact when its browser job succeeds.

## Deployment

Do not merge the draft PR until the site owner has reviewed its content, screenshots and current Pages publishing settings. The workflow on this branch validates the static build; it does not publish. If Pages is still configured to publish master, merging will update production automatically. Confirm the deployment configuration and approve the merge before publishing.
