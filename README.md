# Proof Sprint

A collection of tools for thinking through complex business and technology problems, by Pragati Sinha.

## Add or update a tool

Add a folder under `tools/` named for the tool (with a URL-friendly slug). Its `README.md` starts with `# Tool name`, followed by an italic one-line question the reader brings. End the question with a question mark. After the question, add a line such as `Categories: Plan`. If the tool serves more than one goal, separate the goals with a vertical bar. Include a short Context: line for appropriate usage where it adds value. For a tool with a detailed canvas, optionally add Detailed prompts: and Lean caption: lines after Context: to customize its preview. The article starts with What is it? and How to use it, followed by an optional Worth remembering and relevant source links. Choose related tools in neighbors.json by the next question someone might ask. Put the tool assets in that same folder, and reference them with relative Markdown links.

The gallery and article headers reuse icon.svg. Each tool folder contains canvas.pdf and the matching 2× PNG files. The first PNG is canvas.png. Additional boards use detailed.png, example.png, example-*.png, canvas-part-2.png, or reference.png. Multi-page tools also include a PDF for each board, named after the PNG with a -sheet.pdf suffix. Older guide.png URLs now show the board with the guide on it.

## Regenerate downloads

Use a full Git checkout and Python 3.11 or later. Install the versions in canvases/requirements.txt and run `python canvases/render.py` for all tools or pass one or more source folder names. The generator uses the approved vector artwork at the pinned Git revision. For a source archive, set CANVAS_BASE to a folder of the old PDFs named by source slug. Edit the current board sources in canvases/. Earlier scripts are retained for their history. Check every board before publishing.

Run `npm run build`. No dependencies to install: the pinned Markdown parser is vendored with its license. The generated static website is in `dist/`. The source folder is the only place to make content changes. Once the repository is in GitHub, GitHub is the authoritative working source for tool content, assets and website builds. Drive or Library copies are reference snapshots, not independent working versions. Preserve older drafts, tool versions and their evidence. Once the current GitHub version has been verified, move superseded pre-Git material into an Old Versions folder within its tool's group. Do not delete historical material. Use GitHub's current source first for future edits or questions; refer to older versions only when reviewing the history. Inter is self-hosted with its SIL Open Font License in fonts/. The three initial printable assets use the reviewed Inter font refresh; original PDFs remain in the prior starter version. Audit typography and design intent for every additional tool. Do not maintain a separate gallery list.

## Hosting

GitHub Pages hosts the static website from the public repository. Set Settings > Pages > Build and deployment > Source to GitHub Actions. The workflow in `.github/workflows/pages.yml` runs `npm run build` and publishes only `dist/` whenever a commit is pushed to `main`. It can also be started manually from Actions. Verify the site at its GitHub Pages URL before connecting the custom domain proofsprint.com through Settings > Pages and the domain registrar's DNS records. Keep domain registration with the registrar. Do not change existing email records.

## Private review

Review the generated website and every PDF and PNG together. Keep the live articles and worked examples in sync. The complete site is in dist/ after the build. Open its index.html to review the local copy.

No content reuse license has been selected. Do not change the repository visibility until the author has reviewed the public-facing files.

## Tool name history

The tool mechanics and reader questions were retained in the December 21, 2026 naming pass. On December 23, 2026, the source folders were renamed to match, so each folder, page address, and tool name agree. Former public addresses are not kept, because the site has not been shared yet. The original generators and historic source versions are retained as part of the design record. The active renderer takes names and questions from the current tool READMEs.

| Former name | Current name |
| --- | --- |
| Adoption Check | Adoption Heatmap |
| Adoption Heat Map | Adoption Heatmap |
| AI Pilot Canvas | AI Pilot |
| AI Safety Card | AI Feedback |
| AI Use Case Brief | AI Use Case |
| Behind the Bottleneck | Bottleneck Analysis |
| Bye Canvas | Handover Notes |
| Evidence Box: AI Edition | AI Fit |
| Hi Canvas | Joining Notes |
| Invisible Work Canvas | Invisible Work |
| Pivot Radar | Change Radar |
| Process Audit Canvas | Process Audit |
| Process Design Explorer | Condition Map |
| Solution Field Map | Solution Map |
| 10-Line Use Case | AI Use Case |
| Glossary on Steroids | Context Glossary |
