**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

# GitHub documentation banners · v1.2.0

GitHub documentation banner pack. Copy `assets/banners/` into your repository. Place the matching Markdown image line near the top of each document. Keep a real Markdown heading for navigation and accessibility.

All GIFs: 1200 × 400 px, 24 frames, 4.8-second seamless loop. Only the small bottom scan marker moves. Static PNG alternatives are in `assets/banners/static/`.

## Root-level Markdown snippets

### README.md

```md
![BareBones — Readme](assets/banners/README.gif)
```

### CHANGELOG.md

```md
![BareBones — Changelog](assets/banners/CHANGELOG.gif)
```

### COLORS.md

```md
![BareBones — Colors](assets/banners/COLORS.gif)
```

### FUNDRAISING.md

```md
![BareBones — Fundraising](assets/banners/FUNDRAISING.gif)
```

### POLICY.md

```md
![BareBones — Policy](assets/banners/POLICY.gif)
```

### INSTALLATION.md

```md
![BareBones — Installation](assets/banners/INSTALLATION.gif)
```

### RELEASE.md

```md
![BareBones — Release](assets/banners/RELEASE.gif)
```

### LICENSE.md

```md
![BareBones — License](assets/banners/LICENSE.gif)
```

### CONTRIBUTING.md

```md
![BareBones — Contributing](assets/banners/CONTRIBUTING.gif)
```

### SECURITY.md

```md
![BareBones — Security](assets/banners/SECURITY.gif)
```

### CODE_OF_CONDUCT.md

```md
![BareBones — Code Of Conduct](assets/banners/CODE_OF_CONDUCT.gif)
```

### ROADMAP.md

```md
![BareBones — Roadmap](assets/banners/ROADMAP.gif)
```

### SUPPORT.md

```md
![BareBones — Support](assets/banners/SUPPORT.gif)
```

### API.md

```md
![BareBones — Api](assets/banners/API.gif)
```

### ARCHITECTURE.md

```md
![BareBones — Architecture](assets/banners/ARCHITECTURE.gif)
```

### FAQ.md

```md
![BareBones — Faq](assets/banners/FAQ.gif)
```

## Notes

- If a document is inside `docs/`, change `assets/` to `../assets/`.
- GitHub convention typically uses `LICENSE` or `LICENSE.md`; GitHub Sponsors funding configuration is `.github/FUNDING.yml`, distinct from a human-readable `FUNDRAISING.md`.
- No JavaScript, CSS, or external hosting is needed.
- For reduced motion, replace the GIF link with `assets/banners/static/NAME.png`.
- To regenerate: install Pillow, set `BAREBONES_BOLD_FONT` and `BAREBONES_MONO_FONT` if necessary, and run `python generate.py`. The source image is included; fonts are not bundled.

## Universal footer

See [FOOTER-USAGE.md](FOOTER-USAGE.md) for linked images, templates, and the interactive website version.

---

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

© 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
