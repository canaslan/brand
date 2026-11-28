# Typography

Use Inter for headings and body text. Use JetBrains Mono for code, captions, metadata, and technical labels.

[Typography tokens](typography.tokens.json) contains the shared type values.

- `font-family` and `font-weight` use typeface and weight names.
- `size` defines named sizes in pixels. `text-size` defines the 1.2 scale in rem.
- `line-height` uses numbers for percentages (100 means 100%). Strings without a unit, such as `"1.6"`, are unitless multipliers.
- `letter-spacing` uses pixels for numbers. Strings include their unit.
- `type-space` defines spacing before headings and between paragraphs in rem.
- `font-weight-numeric` gives the CSS numbers for the named weights, and `font-weight-role` the weight for each use: headings 700, the headline 600, interface text 500, body and metadata 400.
- `fluid-type` holds `clamp()` sizes that grow smoothly with the viewport instead of switching at breakpoints. Use them as `font-size` values. Headings, body and interface text (`ui-s`, `ui-m`, `ui-l`) follow body text from 1768px. Every maximum is at most 2.5× its minimum, so text can still be resized to 200% (WCAG 1.4.4).

Fixed display sizes from the website are kept in `size` for reference; prefer the `fluid-type` tokens.
