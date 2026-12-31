# Repository guide for agents

## Commits
- Write every commit message in **English**, following **Conventional Commits**:
  `type(scope): subject` — types: `feat`, `fix`, `chore`, `docs`, `style`, `refactor`,
  `perf`, `test`, `build`, `ci`, `revert`. Subject in imperative mood, lower case,
  no trailing period, ≤ 72 chars.
- Author identity must be **juju35** (`juju35 <julienstephan29@gmail.com>`), never an assistant identity.
- Messages are checked by **commitlint** (Conventional Commits) via the pre-commit
  `commit-msg` hook; run `pre-commit install` once so the hook is active locally.
- **External contributions**: add the contributor as a commit **co-author** (their GitHub
  noreply address) **only** when they supplied a patch/PR or a translation — never for a
  mere idea or feature issue.
- Keep history clean and linear: small, focused commits, one logical change each.
- `main` is protected by a ruleset: **squash-merge only**, the commit message is the PR
  **title + description** (not the commit list, so the screenshots bot's `[skip ci]` never
  reaches `main`); tags follow a `v*` ruleset.

## Before opening a PR — run the checks locally
CI mirrors these; running them first avoids round-trips:
```sh
pre-commit run -a
npx --yes jscpd@5.4.2 .
```

## Generated theme
`themes/christmas.yaml` and `scenery/*.svg` are **generated** by `scripts/build_themes.py` (palettes, YAML), with the
drawings of `scripts/scenery.py` (sleigh, moon, tree, snowy country, fence) and `scripts/chalet.py`: never edit them by
hand. Change the scripts, run `python scripts/build_themes.py`, and commit everything. The `build-themes` pre-commit hook
and the Validate workflow (`--check`) fail if a file is not up to date, or if a status color, the secondary text or the
accent falls below 4.5:1 on a translucent card or tile over the large shapes of the scenery (snowy ground, moon, tree).
Every theme also ships a still `… Lite` version (no animation) for wall panels and low-power devices: keep both in sync
through the script. What twinkles is a layer of its own (`tree-motion`, `lights`) over the still drawing.

ha-seasons holds a **copy** of the Starry Night drawings (its `scripts/christmas.py`), on purpose: repos stay
independent. Keep the two in step by hand.

**Never embed an image in the YAML**: Home Assistant sends every theme to every browser each time it opens, so the build
fails above 256 KiB. The theme loads the scenery from jsDelivr,
`…/gh/juju35/ha-christmas@vX.Y.Z/scenery/<theme>-<mode>-<part>.svg`, where X.Y.Z is the release in which that file last
changed (cached for a year by browsers; an unchanged drawing keeps its address). So:
- a change to the scenery always needs a **version bump**: set the version in `CHANGELOG.md` first, then build;
- have the release tags at hand (`git fetch --tags`) when building: the build compares each file with the release its
  address names, and fails if they differ (so does CI);
- **any** bump made while the previous version is still unreleased needs a rebuild too: a skipped version never gets a tag;
- the scenery of a version is only online once that version is **released**: until then `main` shows the gradient for what
  it changed. Do not open those addresses before the release, the CDN could remember the miss.

The theme must not restyle headers: `app-header-*` and `sidebar-*` stay as in ha-neutral, and
ha-dashboard-header banners keep their own look.

## Releasing — how it works here
**No merge publishes a release**, a `feat` or a `fix` included: a release is started by hand only, with the Release
workflow (`gh workflow run release.yml`), when the maintainer asks for it. It publishes the version of `main` if it
has no tag yet. The notes
gather the CHANGELOG sections of every version since the previous tag.
`release-notes.sh` opens them with a call for support (Buy Me a Coffee, a star): never write these in the CHANGELOG.
(a theme repo has no `package.json`). **Never create a tag by hand.**

The `Version consistency` check (validate.yml) requires the top CHANGELOG entry to read
`## X.Y.Z - date`, or the release fails.

## Bumping the version
This is a **THEME** repo. A bump is complete only when **every** file below
carries the new version, updated together in one commit:
1. `CHANGELOG.md` → add a "## X.Y.Z - YYYY-MM-DD" section at the top (`### Features` | `Fixes` | `Performance` | `Maintenance`).
- Bump rule: `fix` → patch, `feat` → minor, breaking change → major.
- **Bump only when what users install changes** (shipped code, translations, assets of the
  release). CI, workflows, tests, screenshots, README, lint config, CLAUDE.md: no bump, no
  CHANGELOG entry, no version in the title (e.g. `ci: …`, `docs: …`, `test: …`, `chore: …`).
- A change that waits for the next version goes under `## Unreleased` at the top of the changelog, without a
  bump; the next bump turns that heading into its own `## X.Y.Z - YYYY-MM-DD` section.
- A bumping PR/commit title carries the version in parentheses, e.g. `feat: new option (X.Y.Z)`.

## README layout
- Header order: H1, then the badge row, then the repo's **own logo** centered under the badges —
  `<p align="center"><img src=".../images/icon.svg" width="120"></p>`.
- Keep the call for support under the logo (the Buy Me a Coffee button and a star, short): the Marketplace hides the badge row.
- **Brand logos**: right after the own logo, a centered `<p align="center">` row of the
  supported brands’ logos
  (`images/*.png|svg`), each linking to the brand site where relevant.
- Keep image `width`/`height` bounded so it doesn't render oversized (HACS/Marketplace).
- The README is consumed by the **homeassistant-projects** showcase site at build — keep its
  structure intact. Keep the **Marketplace** install section (badge/button, "Settings →
  Marketplace → Add from link", `/local/community/` resources) and the **Buy Me a Coffee**
  link; the public description must not mention the author's city.

## Supported integrations
Not applicable — this is a theme repository, it has no `## Supported integrations` section.

## Translations
- English is the source. Keep every language in sync when a user-facing string changes.
- Languages to keep in sync: en, fr, de, es, it, nl, pt, pl, sr, sr-Latn, ro, da, sv, bg, ru, uk, hu, sk, cs, sl, lv, el (no Irish or Maltese).

## Screenshots
Rendered by `scripts/screenshots.py` (Playwright, mock dashboard on the still `Lite` version of each
theme and mode, so captures are reproducible). Re-run it after any visual change and commit the PNGs;
there is no Screenshots workflow in this repo.

No capture that serves no purpose: every file in `screenshots/` is shown in the README, and the README shows only captures the scripts render — `scripts/check_screenshots.py` (pre-commit hook `screenshots-used`, run in CI) fails otherwise. A capture no longer shown is removed from the screenshot list and deleted; a new one is added to the README with its twin. Tests on `screenshots/` flag only orphan files, never a capture just listed and not rendered yet.

## Conventions
- Prefer YAML over UI configuration; keep configurations minimal; test iteratively.
- Keep `ha-*` repos **independent**: no shared/factored code across repos — duplication is fine.
- English-only README; mock/neutral data in any published screenshot.
- Call it the **Marketplace** (Home Assistant 2026.11), not HACS, in docs, issue comments
  and user replies.
- Reply to GitHub issues in the **language of the issue / reporter**, not French by default.
