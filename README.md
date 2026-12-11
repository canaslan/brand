# Can Aslan — Brand

Public documents and resources for my design principles and visual identity.

This repository includes my design principles and the tokens for color, typography and layout. It is the source of truth for tokens in code. Design itself, including components and their guidelines, now lives in my design system on Claude, which replaces Figma; this repository is kept in step with it.

## Start here

- [Design principles](principles.md): beliefs that guide my work.
- [Visual identity](identity/README.md): visual direction and identity resources.
- [Color](identity/color/README.md): palette, semantic tokens, import guidance, and validation.
- [Typography](identity/typography/README.md): typefaces, shared tokens, fluid sizes, and units.
- [Layout](identity/layout/README.md): spacing, radius, borders, icon sizes, viewports, and the page grid.

## Repository structure

<!-- diagram:start -->
```mermaid
flowchart LR
    n0["brand/"]
    n0 --> n1["identity/"]
    n1 --> n2["color/"]
    n2 --> n3["colors.tokens.json"]
    n2 --> n4["contrast-report.json"]
    n2 --> n5["validate.py"]
    n1 --> n6["layout/"]
    n6 --> n7["layout.tokens.json"]
    n1 --> n8["typography/"]
    n8 --> n9["typography.tokens.json"]
    n0 --> n10["AGENTS.md"]
    n0 --> n11["LICENSE"]
    n0 --> n12["principles.md"]
```
<!-- diagram:end -->

## Working with this repo

Keep design principles in `principles.md` and visual identity resources in `identity/`. Keep each identity resource's guidance, source files, and supporting tools together, as the color folder does.

Edit color values in `identity/color/colors.tokens.json`, then run this command from the repository root:

```sh
python3 identity/color/validate.py
```

Commit the regenerated contrast report with token changes. Any future CSS or other platform exports should be generated from the token source rather than maintained as separate palettes.

Add imagery when it exists. Component documentation lives in the design system; keep only tokens and brand guidance here. Use lowercase, hyphen-separated filenames and relative Markdown links between documents.

## License

See [LICENSE](LICENSE).
