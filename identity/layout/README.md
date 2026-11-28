# Layout

Spacing, radius, borders, opacity, icon sizes, viewports and the page grid. [Layout tokens](layout.tokens.json) holds the values.

## Units

- Numbers are pixels unless a token says otherwise.
- Strings carry their own unit or are CSS values: `radius.tile` (25%), `grid.content-main-columns` (CSS grid lines), `grid.content-main-width` (`min()`), `grid.content-reading-measure` (em).

## Page grid

The page follows the layout contract approved on 17 October 2026:

- **Below 1024px (`viewport.m`):** one column, 16px outer margins, overlay navigation.
- **From 1024px:** a 12-column grid across the whole page, with no margins or gutters. Main content takes columns 4–9, which is half the viewport, capped at 1280px. Prose inside it keeps to `grid.content-reading-measure` (40em).

## Radius

Use the token for its purpose, not for its number; values are indicative and may change. Buttons, inputs and navigation items use `radius.medium`, cards `radius.large`, tables `radius.xlarge`, and text links `radius.xsmall`.

## Viewports

These are reference widths. The layout changes only at `viewport.m` (1024). Body and interface text start growing at `viewport.l-wide` (1768), and `viewport.xl` (2560) is where the L navigation and the main column's cap apply.
