# Agent guidance

These instructions apply throughout this repository.

## What this repository is

- The public home of Can Aslan's design principles and visual identity, and the single source of truth for design tokens in code: color, typography and layout.
- Design itself, including components and their guidelines, lives in the Can Aslan design system on Claude (Figma is retired). Keep only tokens and brand guidance here; do not add component documentation.
- The website ([canaslan/canaslan.com](https://github.com/canaslan/canaslan.com)) vendors these tokens and defines none of its own. A token change here reaches the site only when it is synced there, following that repo's AGENTS.md.

## Working with the owner

- Can is a designer, not a developer. Explain progress, decisions and questions in plain language: what changes in the brand and on the site, and what Can needs to do. Keep tooling detail out of the way unless asked.
- Never merge pull requests. Can reviews and merges everything, in this repo and in the website repo.
- Preserve the owner's uncommitted work. If the main checkout has local changes, work in a separate git worktree and branch; do not check out, stash, reset or commit in the main checkout.
- Ask before deleting anything outside the working branch or worktree.

## Workflow

1. Work on a branch, never on `main`. Keep each change focused and preserve unrelated work.
2. Ship through a pull request: push the branch and open a PR (a draft until Can approves). Never push or merge to `main` yourself.
3. After Can merges, the `Update repository diagram` workflow regenerates the diagram in `README.md` and pushes a follow-up commit to `main`. Wait for it before syncing tokens to the website, so the website records a commit on `main`.

## Tokens

- Tokens live in `identity/<area>/<area>.tokens.json` (`color`, `typography`, `layout`). Edit these files directly; they are the source. Keep each area's README in step with its tokens.
- Follow each file's existing format. Every color token needs `$value`, `$type` and `$description` (the validator enforces this); give new tokens in other areas a `$description` too. Semantic color tokens alias primitives (`{color.grey.900}`) rather than repeating hex values, and every theme defines the same names.
- Prefer changing an existing token over adding a near-duplicate. Explain any new token: what it is for and why an existing one does not fit.
- Renaming or removing a token breaks the website. Say so in the PR and note what the website will need to change.
- Any future CSS or other platform exports are generated from the token files, never maintained as separate palettes.

## Accessibility

- Color pairs must meet WCAG 2.2 AA contrast: 4.5:1 for text, 3:1 for large text, icons, borders and other non-text elements. The validator checks only the pairs listed in the `check(...)` calls in `identity/color/validate.py`; when you add a color token meant to sit on another, add its pair there. Its report is not a full accessibility audit.
- Fluid type maximums stay within 2.5× their minimums, so text can still be resized to 200% (WCAG 1.4.4).
- Never weaken contrast or sizing to match a visual preference without telling Can the accessibility cost.

## Conventions

- Design principles go in `principles.md`; visual identity resources go in `identity/`, each with its guidance, source files and supporting tools together, as the color folder does.
- Use lowercase, hyphen-separated filenames and relative Markdown links between documents.
- Do not hand-edit the diagram between the `diagram:start` and `diagram:end` markers in `README.md`; the workflow regenerates it from `scripts/update-repo-diagram.py`.
- Write documentation in plain language, matching the existing tone.

## Verification

- For color changes, run `python3 identity/color/validate.py` from the repository root. Expect 0 failures, and commit the regenerated `identity/color/contrast-report.json` with the token change.
- For any token file, check that it is still valid JSON and that every alias resolves.
- For documentation changes, check referenced paths, links and commands, and review the diff.
- Report what changed, which checks ran, their results, and any remaining verification gaps. There are no other test or lint commands; do not claim they ran.
