**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

# Universal footer v1.2.0

Copy `assets/footers/` into your project, then append `FOOTER.md` to every root-level Markdown document. For a nested document, adjust `assets/` relative to that document. For reduced motion use `FOOTER-STATIC.md`. The files in `snippets/` are full starter templates intended to be copied into the repository root, not replacements for existing policy or license content. The existing v1.1 header artwork is unchanged.

## Social configuration

Edit `social-links.json` and provide the actual HTTPS URL for each additional profile. Unconfigured profiles are omitted rather than linked to fabricated destinations. The GitHub organization, developer profile and supplied legal repository are prefilled. `python generate_footer.py` updates all Markdown and web snippets and regenerates footer art. Requires Pillow and the font paths documented in USAGE.md. No fonts distributed. Optional social tiles use generic typographic glyphs, not official platform logos.

## Website integration

Use `web/footer.css` and the footer markup in `web/footer.html`. Adjust image paths relative to your page. `web/footer-demo.html` is a standalone offline preview with embedded images. The CSS supports focus and hover, responsive wrapping and reduced motion. GitHub repository Markdown only supports the linked-image variant, not custom hover CSS. Do not overwrite an existing license or third-party notice when applying snippets.

## Verification

`python -m unittest discover -s tests -v` runs six local checks. Chromium tested hover transform, responsive width, reduced-motion source selection, known href and no page errors using embedded HTML. Live GitHub rendering and destination availability were not tested.

---

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

© 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
