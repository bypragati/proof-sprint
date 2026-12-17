# Proof Sprint

A collection of tools for thinking through complex business and technology problems, by Pragati Sinha.

## Add or update a tool

Add a folder under `tools/` named for the tool (with a URL-friendly slug). Its `README.md` starts with `# Tool name`, followed by an italic one-line description of the specific job the reader wants to accomplish. After the description, add a line such as `Categories: Plan`. If the tool serves more than one goal, separate the goals with a vertical bar. Include a short Context: line for appropriate usage where it adds value. For a tool with a detailed canvas, optionally add Detailed prompts: and Lean caption: lines after Context: to customize its preview. The article starts with What is it? and How to use it, followed by an optional Worth remembering and relevant source links. More to explore is generated automatically from related tools. Put the tool assets in that same folder, and reference them with relative Markdown links.

The gallery uses `icon.svg`, a small original diagram; if it is absent, the gallery uses `canvas.png`. The site generates category filters from the categories actually in use. The full canvas appears on its individual page. A PDF named `canvas.pdf` is the internal complete guide-and-tool source. The build gives the public download the readable name "[Tool Name] Guide and Tool.pdf". The guide is first, lean tool second, and a detailed canvas is included as a third page when available (Scope Check and AI Pilot Canvas). The guide and tool are the visuals; no additional tutorial illustrations. Leave unneeded sections out. Preserve editable sources in the tool folder; only linked web-safe files and the preview/PDF are copied to the site.

Run `npm run build`. No dependencies to install: the pinned Markdown parser is vendored with its license. The generated static website is in `dist/`. The source folder is the only place to make content changes. Once the repository is in GitHub, GitHub is the authoritative working source for tool content, assets and website builds. Drive or Library copies are reference snapshots, not independent working versions. Preserve older drafts, tool versions and their evidence. Once the current GitHub version has been verified, move superseded pre-Git material into an Old Versions folder within its tool's group. Do not delete historical material. Use GitHub's current source first for future edits or questions; refer to older versions only when reviewing the history. Inter is self-hosted with its SIL Open Font License in fonts/. The three initial printable assets use the reviewed Inter font refresh; original PDFs remain in the prior starter version. Audit typography and design intent for every additional tool. Do not maintain a separate gallery list.

## Hosting

GitHub Pages hosts the static website from the public repository. Set Settings > Pages > Build and deployment > Source to GitHub Actions. The workflow in `.github/workflows/pages.yml` runs `npm run build` and publishes only `dist/` whenever a commit is pushed to `main`. It can also be started manually from Actions. Verify the site at its GitHub Pages URL before connecting the custom domain proofsprint.com through Settings > Pages and the domain registrar's DNS records. Keep domain registration with the registrar. Do not change existing email records.

## Initial approved tool set

Scope Check, AI Pilot Canvas and AI Safety Card form the first reviewed tool set. Scope Check and AI Pilot Canvas include a guide, lean canvas and detailed canvas; AI Safety Card includes a guide and card. The latest page copy and matching tool packs are in their respective source folders. Build the multi-page website and verify links, PDF downloads and mobile rendering before publishing publicly. Only add a gallery card once its source and complete guide/tool PDF are ready.

The portable review can be generated with `node preview.mjs "../Proof Sprint Homepage Review.html"` after `npm run build`. It is only a review convenience and its embedded file downloads may not work on all mobile devices; the actual multi-page website contains ordinary direct PDF links.

No content reuse license has been selected. Do not change the repository visibility until the author has reviewed the public-facing files.
