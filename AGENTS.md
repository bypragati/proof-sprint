# Proof Sprint: editorial and visual guidelines

A public library of practical frameworks for making complex things easier to think through. It is not a newsletter, content calendar, or publishing business.

## Writing
- Write as an experienced colleague talking with a reader. Warm, curious, reflective, precise, conversational; occasional dry humor. No em dashes, marketing language, consultant-speak or metaphor soup.
- Grade 8 Flesch-Kincaid ceiling for public prose; aim for 7–8. Check each major section as well as the full text. Simplify the language, not the thinking. Preserve nuance, memorable wording, examples and the author's voice.
- Earn every claim through reasoning, experience, evidence or an example. Distinguish lived experience, research, illustrative examples and untested ideas. Never invent results or experience.
- Preserve approved source text and diagrams. Do not rewrite old material for consistency alone.
- Prefer familiar words such as "project" over "initiative." Use a more specific term only if the distinction matters.
- Radical clarity matters as much as radical simplicity. Assume the reader has never seen the tool. Anchor references to a sequence, area or flow in the actual visible canvas.
- A tool and its optional accompanying notes should stand alone. No minimum word count or cadence. A page can be short or long as the topic warrants.
- Do not create content for the sake of filling a page. No marketing, mailing list, analytics dashboard, promotion or separate disclosure workflow.

## Functional tools
- Guide without constraining. Prompts invite thought, rather than prescribe work. A thinking surface is not a form.
- Meaningful geometry matters: preserve axes, boundaries, sequences, relative size and spacing. No arbitrary uniform grid. White space is purposeful.
- A printable tool is accompanied by a one-page guide that adds context and practical help rather than duplicating the tool. Bundle guide first, tool second, in one PDF. Scope Check and AI Pilot Canvas include guide, lean canvas and detailed canvas (three pages). Preserve the original geometry and wording. The reader-facing filename is "[Tool Name] Guide and Tool.pdf".
- Preserve existing approved canvases. Use printable PDFs, high-resolution PNGs and editable SVG source when available. Default printable guide/tool size: US Letter landscape, 792 x 612 pt. Label non-fillable PDFs correctly.

## Visual design
- Original illustrations must be code-drawn, never generative imagery or stock decoration.
- Color: sage #718577 for tools, terracotta #B76A46 for editorial accents, charcoal #303432, white #FFFFFF; supporting neutrals #F6F7F5, #D6D9D5, #808681.
- Typeface: Inter, consistently across the website, tool canvases, guides, diagrams, image labels and any accompanying notes. Use regular (400) for body text and prompts, bold (700) for titles, sections and key labels, and italic sparingly for emphasis. Arial is only a fallback when Inter is unavailable. Bundle and use the licensed font when rendering images; embed Inter in PDF exports and check layout after font substitution. Retain prior approved artwork until its editable source is refreshed. Thin lines, simple geometry, fine alignment, generous white space. No unnecessary icons, shadows, textures, gradients, or ornate illustrations.
- Editorial visuals are small thinking sketches. One insight per sketch. Show meaningful distinctions through position, grouping, size, contrast, shape and selective emphasis. Use minimal labels and only necessary arrows.
- Gold-standard examples: three calendars with progressively occupied cells; chain links ordered, tangled, then knotted; the same tightrope walker above a net, pad, or no protection. Each shows a comparison with minimal words.
- Retain source SVGs and export PNG where useful. Add concise descriptive alt text to every informative image. Verify that actual labels, spacing and hierarchy remain visible at intended sizes.
- On tool pages, the actual tool, guide and detailed canvas previews provide the visuals. Do not add tutorial or explanatory illustrations merely to explain the tool. Field Notes may still use purposeful code-drawn illustrations.
- Existing functional canvases keep their established structure rather than being redesigned to match editorial sketches.

## Repository workflow
- Add one folder per tool under tools/ with README.md and source assets. The build discovers folders automatically.
- README.md begins with the tool name as an H1, then a short italic job-to-be-done description. Write the specific job a reader wants to accomplish, not a list of features, a slogan or the tool’s mechanics. Use a plain action statement that stands alone, with timing/context only when it makes the job clearer. Preserve the original subtitle in existing canvas artwork. Include notes and local asset references as needed.
- Keep canvas.png (the full tool on its own page), guide.png or detailed.png as applicable and canvas.pdf if there is a downloadable original. Keep editable source when available. Add icon.svg as a small, original code-drawn visual that captures the tool’s structure or idea. It is used in the gallery rather than a dense full-canvas thumbnail. No copied illustrations or icons.
- Add a single Categories: line listing one or more of four reader goals, separated by a vertical bar: Understand | Plan | Evaluate | Improve. All is the default view. List tools alphabetically by title in All and every filter, not by publication date or primary category. Only show categories with actual tools and assign goals the tool genuinely supports. The first is the primary goal; the same tool can appear in other relevant filters without duplicate pages. Add a short Context: line where it helps explain when the tool is useful, not as an additional filter. For a detailed canvas, optional Detailed prompts: and Lean caption: metadata after Context: specify its question count and preview caption. No subcategories, mandatory sequence or fixed project phases.
- Use a consistent page structure: title and short job-to-be-done description, download, tool and guide previews, What is it?, How to use it, and an optional Worth remembering for the central idea. Embed useful context in these sections, not in a separate When to use it section. A library of thinking tools, not tutorials: provide just enough help for the reader to adapt or use the tool as a reference. Keep relevant original references. More to explore is generated from up to three other tools with shared goals, and omitted when there are none.
- Review before publishing; the author must see and approve actual tool-page copy, source version, previews and complete PDF before it goes live. No placeholders, private working notes, confidential material or unapproved draft manuscripts in the public website. The homepage has a short About Proof Sprint section with the author’s byline and verified personal LinkedIn contact link; do not create a separate About page or portfolio.
- Build with npm run build and check the gallery, tool page, links and mobile view. Generated dist is not a source. Do not edit generated HTML directly. Once the repository is in GitHub, the repository is authoritative for current tool content and assets; external copies are reference snapshots rather than independent working versions. Preserve the paper trail. Within each tool's group, archive superseded pre-Git drafts, guides, assets and evidence in a clearly named Old Versions folder only after verifying the current GitHub source. Do not delete historical material or mistake an archived draft for the current approved version. Git history preserves future revisions.

Source: the existing December 2026 Field Notes & Tools for Thinking editorial and design guide, adapted to a standalone public library. The original archive remains private; Medium-specific and publishing operations are retired.
