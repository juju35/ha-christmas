# Changelog

## 2.1.0 - 2026-12-24

### Features
- The scenery is redrawn in fine detail: Santa, his sack of toys and his lacquered sleigh, reindeer with real gaits, a fir drawn bough by bough with tinsel, fairy lights, glass baubles, candy canes, a faceted star and wrapped presents, snowy hills with a distant wood, firs under their snow and footprints.
- The moon has its seas and craters, in a halo that fades out.
- Chalet: a log chalet with its stone base, carved balcony, heart shutters, firewood and skis, a split-log fence with a garland of bulbs, a tree heavy with snow.
- Frosted Glass: the same sleigh engraved in tints of glass (Rudolph's nose stays red) and an ice-blue fir.

### Performance
- The scenery images are no longer embedded in the theme file, which goes from 327 to 43 KiB: Home Assistant sends every theme to every browser each time it opens. They are downloaded from the jsDelivr CDN, only for the theme in use, and kept in the browser's cache for up to a year: a device needs internet access the first time it shows a scene, and shows the theme's gradient until then.
- The twinkling lights are layers of their own: the browser redraws only them, not the tree.

## 2.0.1 - 2026-12-09

### Fixes
- Tiles (`secondary-background-color`) are opaque in Starry Night dark and Frosted Glass (light and dark), with the color they already had on a card: panels that lay tiles straight on the page no longer let the scenery (Santa, the tree, the moon) run under their text. Cards look the same.
- The build check fails if a tile color is translucent.

## 2.0.0 - 2026-12-09

### Breaking changes
- Requires Home Assistant **2026.12** or later: the scenery is now set as `ha-panel-background`, the background Home Assistant paints behind every page since that release.

### Features
- The scenery shows on **every page**: dashboards, Settings, side panels and add-on pages, not only dashboards. Headers and the side panel are unchanged.
- The scenery stays fixed behind the page on iPhone and iPad too.
- Prettier Santa: the reindeer now lead the sleigh, gallop when animated (Rudolph's red nose glows), and pull an ornate sleigh with a gift sack and a sparkle trail; Santa has a proper hat, beard, belt and mittens on the reins.
- Prettier trees: four soft tiers with scalloped branches and shading, tinsel garlands with glowing bulbs, shiny baubles, a glowing star, a wooden tub (presents on the Chalet), snow resting on the branches of the Chalet tree.
- Lite themes: Santa now waits in the free sky above the tree instead of behind the cards.

### Maintenance
- Smaller theme file: the scenery uses single-quoted SVG attributes in its data URIs.

## 1.0.0 - 2026-12-09

### Features
- Three Christmas themes, each in light and dark: **Christmas Starry Night**, **Christmas Chalet** and **Christmas Frosted Glass**.
- Animated scenery behind the dashboard: Santa's sleigh crossing the sky, a decorated tree with baubles, garlands and twinkling lights, falling snow and snowy hills; the Chalet adds a chalet and a fence strung with lights.
- **Lite** version of each theme (`… Lite`): the same scenery, still, for wall panels and low-power devices.
- Self-contained: the scenery is embedded in the theme as SVG, nothing to copy to `/local/`.
- App header and side panel left as in ha-neutral, so ha-dashboard-header banners keep their look.
- Status palette of the ha-* cards, readable on every theme's cards and tiles (4.5:1 as text, 3:1 as an icon), including where a translucent card sits over the snowy ground, the moon or the tree.
- On iPhone and iPad, where backgrounds cannot stay fixed, the scenery is laid out on the first screen instead of being stretched over the whole dashboard.
