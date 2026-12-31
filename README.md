# ha-christmas

<!-- ha-marketplace:exclude-start -->
[![Marketplace](https://img.shields.io/badge/Marketplace-Custom-41BDF5.svg)](https://www.home-assistant.io/integrations/marketplace/)
[![Marketplace validation](https://github.com/juju35/ha-christmas/actions/workflows/hacs.yml/badge.svg)](https://github.com/juju35/ha-christmas/actions/workflows/hacs.yml)
[![Validate](https://github.com/juju35/ha-christmas/actions/workflows/validate.yml/badge.svg)](https://github.com/juju35/ha-christmas/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/juju35/ha-christmas)](https://github.com/juju35/ha-christmas/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/juju35/ha-christmas/blob/main/LICENSE)
[![jsDelivr](https://data.jsdelivr.com/v1/package/gh/juju35/ha-christmas/badge)](https://www.jsdelivr.com/package/gh/juju35/ha-christmas)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/julienstep9)
<!-- ha-marketplace:exclude-end -->

<p align="center"><img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/images/icon.svg" alt="Christmas" width="120"></p>

<p align="center">💛 <b>Free and open source.</b> Support my work with a coffee or a <a href="https://github.com/juju35/ha-christmas">star on GitHub ⭐</a><br>
<a href="https://buymeacoffee.com/julienstep9"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="36"></a></p>

Animated **Christmas themes** for Home Assistant, in **light and dark**: Santa's sleigh crosses the sky behind every page — dashboards, Settings and side panels — a decorated tree twinkles with baubles, garlands and lights, and snow falls on snowy hills. Three looks — **Starry Night**, **Chalet** and **Frosted Glass** — all designed to match the ha-* cards and their status palette.

[![Open your Home Assistant instance and open a repository inside the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=juju35&repository=ha-christmas&category=theme)

### Christmas Starry Night

A night-blue sky with stars and a full moon (a snowy dawn in light mode), a green tree with colored lights.

| Light | Dark |
|---|---|
| <img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/screenshots/starry-night-light.png" alt="Christmas Starry Night light" width="400"> | <img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/screenshots/starry-night-dark.png" alt="Christmas Starry Night dark" width="400"> |

### Christmas Chalet

Warm cream (light) or wood brown (dark), a tree heavy with snow over its presents, a log chalet and a fence strung with lights.

| Light | Dark |
|---|---|
| <img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/screenshots/chalet-light.png" alt="Christmas Chalet light" width="400"> | <img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/screenshots/chalet-dark.png" alt="Christmas Chalet dark" width="400"> |

### Christmas Frosted Glass

Frosted-glass cards over a wintry gradient, an ice-blue fir with blue and red lights, Santa and his sleigh engraved in tints of glass.

| Light | Dark |
|---|---|
| <img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/screenshots/frosted-glass-light.png" alt="Christmas Frosted Glass light" width="400"> | <img src="https://raw.githubusercontent.com/juju35/ha-christmas/main/screenshots/frosted-glass-dark.png" alt="Christmas Frosted Glass dark" width="400"> |

## Features

- **Animated scenery** behind every page — dashboards, Settings, side panels and add-on pages: Santa's sleigh crossing the sky every 30 seconds, a decorated tree with twinkling lights, falling snow and snowy hills.
- **Three themes, light and dark** in each (`modes:`): Christmas Starry Night, Christmas Chalet, Christmas Frosted Glass.
- **Lite versions** — `Christmas Starry Night Lite`, `Christmas Chalet Lite`, `Christmas Frosted Glass Lite`: the same scenery, still (Santa caught in mid-flight, no twinkling, no falling snow). Pick them on wall panels, old tablets or any device where the animation costs too much.
- **Light to load**: Home Assistant sends every installed theme to every browser each time it opens, so the theme file stays small (43 KiB) and a browser downloads only the scenery it shows, then keeps it in its cache for up to a year. No image to copy to `/local/`.
- **Light on the device**: the twinkling lights live in small layers of their own above the still tree and fence, so the browser only redraws those.
- **Headers untouched**: the app header and side panel keep the calm look of ha-neutral, and ha-dashboard-header banners keep their own scenes (they follow the light / dark mode as usual).
- **Status palette** shared with the ha-* cards, readable on every theme's cards and inner tiles — including where a translucent card sits over the snowy ground, the moon or the tree:

  | Meaning | Color |
  |---|---|
  | OK, presence | green |
  | Active, heat | amber |
  | Open, flow | blue |
  | Cold | cyan |
  | Media | purple |
  | Alert | red |
  | Idle | gray |

- **Christmas red accent** on toggles, selected items and buttons.

## Prerequisites

Home Assistant **2026.12** or later (the scenery uses the page background Home Assistant paints behind every panel since that release). The frosted-glass cards use the CSS `backdrop-filter`; where a browser does not support it, they fall back to a solid translucent color and stay readable.

The scenery images are served by the [jsDelivr](https://www.jsdelivr.com) CDN, straight from the releases of this repository. A device needs **internet access the first time it shows a scene** (another theme or mode, or an update that redraws it); without it, or if the browser has emptied its cache, the theme shows its color gradient instead. jsDelivr therefore sees the IP address of the devices that download the images.

<!-- ha-marketplace:exclude-start -->
## Installation

### Via the Marketplace (recommended)

Click the button below to add the repository directly:

[![Add to the Marketplace](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=juju35&repository=ha-christmas&category=theme)

Then click **Download**, and restart Home Assistant.

Or manually:

1. Open **Settings → Marketplace → Add from link** (top right; this needs a GitHub account connected)
2. Add `https://github.com/juju35/ha-christmas` — Type: **Theme**
3. Open **Christmas** and click **Download**
4. Restart Home Assistant

The Marketplace copies the themes to `/config/themes/`.

### Manual

1. Copy `themes/christmas.yaml` from the [latest release](https://github.com/juju35/ha-christmas/releases/latest) into your `config/themes/` folder.
2. Make sure `configuration.yaml` loads the themes folder:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
3. Restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

## Usage

1. Open your **Profile** (bottom left).
2. Under **Theme**, choose **Christmas Starry Night**, **Christmas Chalet** or **Christmas Frosted Glass**.
3. The **Auto** / **Light** / **Dark** switch next to it selects the mode; **Auto** follows your system.

To use it only during the holidays, switch the theme with an automation:

```yaml
automation:
  - alias: Christmas theme
    triggers:
      - trigger: homeassistant
        event: start
      - trigger: time
        at: "00:00:00"
    actions:
      - action: frontend.set_theme
        data:
          name: >-
            {% set d = now().strftime('%m-%d') %}
            {{ 'Christmas Chalet' if d >= '12-01' or d <= '01-06' else 'default' }}
```

`frontend.set_theme` sets the default theme: it applies to users who left **Theme** on **Use default theme** in their profile, not to those who picked a theme there. The choice can also be set on a dashboard view with `theme:`.

## How it works

The theme ships a single file, `themes/christmas.yaml`, defining three themes and their Lite versions, each with a `modes:` block for `light` and `dark`. It sets Home Assistant's own theme variables:

- `ha-panel-background`: the background Home Assistant paints behind every page, in layers — the tree, the snowy ground, the sky (stars, moon, falling snow and Santa's sleigh) and a gradient. All but the gradient are SVG images (the `scenery/` folder), loaded from the jsDelivr CDN at the release in which each last changed, and animated with SMIL (which browsers run inside background images) except in the Lite versions. `lovelace-background` is transparent, so dashboards show the same layer instead of painting a second one;
- surfaces: `card-background-color`, `ha-card-background`, `secondary-background-color` (inner tiles), `ha-dialog-surface-background`, and `ha-card-backdrop-filter` for the frosted-glass cards;
- shape, text, accent (`primary-color`), `app-header-*` and `sidebar-*` colors;
- the color palette (`green-color`, `amber-color`, `blue-color`…, with their `rgb-*` twins) and `success` / `warning` / `error` / `info`, from which Home Assistant derives its state colors.

`themes/christmas.yaml` and `scenery/` are generated by `scripts/build_themes.py`, which holds the palettes, draws the scenery (`scripts/scenery.py`, `scripts/chalet.py`) and checks that every status color stays readable over it.

## License

[MIT](LICENSE)
