# Dota 2 troll-face thumbnails

How to make YouTube thumbnails in the approved style. Output is 1280x720 PNG, English text only.

## Quick request

In Claude Code, type `/dota-thumbnail` followed by the hero, items and kills. In a chat without the skill, paste:

> Read STYLE.md in the dota-thumbnail-kit folder and make a thumbnail:
> Hero: ___ | Items: ___ | Kills: ___ (video title only) | Troll face: random or ___

## Folders

| Path | What is in it |
|---|---|
| `characters/` | Hero drawings with transparent background, `<hero>.png` |
| `configs/` | One settings file per thumbnail, `<hero>.json` |
| `icons/heroes/`, `icons/items/` | Official portraits and item icons, with Valve's file names |
| `output/` | The newest finished thumbnails only |
| `assets/` | Rock background and inventory slots |
| `references/` | The first sample image (local only, not in the public repo) |
| `build.sh`, `make_thumb.py` | Build command and the builder it runs |

A hero uses the same name everywhere: `characters/axe.png`, `configs/axe.json`, `output/axe.png`.

## The style

- **Right side:** the hero's head and shoulders, huge, facing left, with a funny troll face. Drawn as a flat 2D cartoon: thick black ink lines, flat colors, misshapen features. Not painted, not realistic. Reference: `characters/axe.png`.
- **Top left:** 2 or 3 short words in big white heavy capitals, black outline, tilted 2 degrees.
- **Background:** dark cracked rock in one color. Change the color between videos.
- **Two or more items:** inventory slots under a two-line title.
- **One item:** a tilted strip at the bottom: hero portrait, gold coins, item. Title up to 3 lines. With a two-line title, the lines sit close together, the strip is centered right under the text, and the whole block is centered top to bottom. The script does this by itself.

## Where this style comes from

| Reference | What we took from it |
|---|---|
| https://www.youtube.com/@Rizpol | 2 or 3 huge white words, one funny cartoon face, hero + coins + item strip, video title wording |
| `references/first-sample.jpg` | Inventory slots for builds with two or more items, rock background |
| Official Dota 2 art from Valve | Hero portraits, item icons, and what each hero should look like |

Take the idea, not the artwork: always draw a new face and write new words. Never copy a Rizpol thumbnail.

For a new hero, look at the newest thumbnails on the Rizpol channel first for fresh text and face ideas.

## Rules

1. Never put kill counts on the thumbnail. They go in the video title.
2. Never use Khmer text.
3. Give each newly drawn hero a different troll face. Reusing a hero's saved drawing is fine and free, unless that same hero was in the last batch: then offer a redraw. All drawings in `characters/` are approved.
4. Keep the text and items in the same place every time.
5. Never let the hero cover an item or the title. The long-tongue face covers slots 2 and 3, so use it only with one item.
6. Use the official Dota 2 item icons and hero portraits.
7. Show only the new thumbnails when finished, each with a video title. Do not resend old ones.
8. No clock panel at the top.
9. Clean up after every finished design (see step 5).
10. Do not reuse the last background color or the same words for the same hero. The log below shows what was used.

## Log (newest last)

Add a line for every finished thumbnail.

| Config | Layout | `scale`/`x` | Color | Text |
|---|---|---|---|---|
| queen-of-pain | strip | 0.94/60 | green | BROKEN ITEM |
| phantom-assassin | strip | 0.88/160 | red | FIRST ITEM |
| drow-ranger | 2 slots | 0.86/205 (use 0.80/322 with 3 or more items) | green | BROKEN BUILD |
| bristleback | strip | 0.83/215 | purple | WAIT WRONG ITEM? |
| axe | strip | 0.85/105 | blue | WHO NEEDS BLINK? |
| sniper | 4 slots | 0.76/312 | orange | TRIPLE DIVINE |
| silencer | strip | 0.84/245 | green | SILENT DIVINE |
| earthshaker | strip | 0.86/232 | blue | 8 MIN BLINK |

## Text ideas (short, on the image)

BROKEN BUILD, WAIT WRONG ITEM?, WHO NEEDS BLINK?, BROKEN ITEM, FIRST ITEM, NEW META, WHAT THIS?, OVER POWER

The tone is inspired by youtube.com/@Rizpol. Write new lines rather than copying that channel's text.

## Video title patterns (all caps, kills go here)

With several items, name only the one or two most surprising ones, so the title stays short.

- 30+ KILLS [HERO] WITH [ITEM] IS NOT EVEN A JOKE
- I ACCIDENTALLY BOUGHT [ITEM] ON [HERO] AND GOT 35+ KILLS
- WHEN I BUY [ITEM] FIRST ON [HERO] THEY LAUGH BUT THEN I WIN
- HELLO VALVE [HERO] WITH [ITEM] IS A REAL PROBLEM
- 50+ KILLS [HERO] WITH [ITEM] VALVE PLEASE DELETE THIS

## Troll faces

| Face | Used on |
|---|---|
| Bulging eyes, screaming, dropped jaw, short tongue | Queen of Pain (cartoon) |
| Same but with a very long wavy tongue | not used in cartoon yet |
| Smug giant grin, sly side-eye | Drow Ranger (cartoon) |
| Derpy mismatched eyes, drool, snot bubble | Bristleback (cartoon) |
| Crying with laughter, missing tooth | Sniper (cartoon) |
| Ugly crying, trembling lip, rivers of tears | Phantom Assassin (cartoon) |
| Frozen fake smile, one eye bulging, snot drip | Axe (cartoon) |
| Squished duck lips, puffed red cheeks, one eyebrow sky high | Silencer (cartoon) |
| One gigantic eye, one twitching, giggling gap-toothed grin | Earthshaker (cartoon) |
| Dead inside, blank stare, eye bags | not used yet |

## How to make one

### 1. Hero drawing

Reuse a file in `characters/` if the hero is already there. Name new ones `<hero>.png`, for example `drow-ranger.png`. For a new drawing, use the Figma connector's `generate_image`:

- Model `gpt-image-2.5-sunburst`, 1536x1024.
- The Figma file key is in `LOCAL.md`, which stays on the Mac and is never committed.
- It uses Figma AI credits, so make one image per hero and say that credits were used.
- It takes text only, so look at the official portrait first and describe it.

Prompt template:

> Isolated character cutout on a fully transparent background. Hand-drawn 2D cartoon meme illustration for a Dota 2 YouTube thumbnail: [HERO] from Dota 2, [short description], as a goofy troll caricature. STYLE: flat 2D adult-animation cartoon, thick wobbly black ink outlines of varying width, flat solid colors with simple two-tone cel shading, hand-inked wrinkle and hatching lines, no painterly rendering, no realistic texture, no 3D look. Head-and-shoulders bust filling the RIGHT 60 percent of the frame, head enormous, filling almost the full height, and comically misshapen [for example giant chin and tiny forehead], three-quarter view facing LEFT, left 35 percent of the frame empty. Must still read clearly as [HERO]: [skin, hair, headgear, armor, colors]. Expression: [DETAILED FUNNY EXPRESSION]. Eyes are the focal point: one gigantic bulging bloodshot eyeball with red veins and a tiny pupil, the other much smaller. NOT angry, NOT scary. Fully clothed, comedic, silly, ugly-funny. Bold saturated colors. Bust cropped by bottom and right edges. No weapon, no scenery, no text, no watermark.

Download the full-size PNG from `image.url` into `characters/`. Check that the background really is transparent.

### 2. Icons

Reuse files in `icons/heroes/` and `icons/items/` when they exist. Save new ones there under their official file name. Official sources:

- Portrait: `https://cdn.cloudflare.steamstatic.com/apps/dota2/images/dota_react/heroes/<name>.png`
- Item: `https://cdn.cloudflare.steamstatic.com/apps/dota2/images/dota_react/items/<name>.png`
- File names differ from display names: Daedalus is `greater_crit`, Sabatons of Mordiggian is `berserkers_sabatons`, Divine Rapier is `rapier`. Look names up at `https://www.dota2.com/datafeed/itemlist?language=english` and drop the `item_` prefix.
- Liquipedia shows a human check, so it cannot be used automatically.

Icons are only 88x64, so they look slightly soft. The script enlarges and sharpens them.

### 3. Build

Name files `<hero>.json` for a hero's first build and `<hero>-<main item>.json` for later ones, so old builds can still be rebuilt. Name the output the same way.

Copy `configs/drow-ranger.json` (two or more items) or `configs/axe.json` (one item), edit it, then run this. It sets up Python by itself the first time and after a restart:

```bash
bash build.sh configs/drow-ranger.json
```

| Setting | Meaning |
|---|---|
| `character` | Transparent PNG of the hero |
| `scale`, `x` | Hero size and left position. It depends on the layout, so see the log for tested values. For a new hero start with 0.85/200 (strip or 2 items) or 0.78/320 (3 or more items). Larger `x` moves the hero right |
| `tint` | `green`, `purple`, `blue`, `red`, `orange`, or `[R, G, B]`. Pick one that contrasts with the hero |
| `text` | List of lines. Up to 2 with slots, up to 3 with the strip |
| `items` | One item gives the strip, two to six give the slots |
| `portrait`, `portrait_focus` | Strip only. Focus 0 to 1 slides the portrait crop left to right |
| `output` | Where to save. Paths are relative to this folder |

### 4. Check

Look at the result before sending. The title, items and face should all be clear and uncovered. With three or more items the third slot is in use: it ends at x=721, so keep the hero right of about 725 beside it by raising `x` or lowering `scale`. Empty slots are fine, as in the sample image.

The font is Avenir Next Heavy, which comes with macOS.

### 5. Clean up

After sending the new thumbnails:

- In `output/`, keep only the newest batch. Move older thumbnails to the Trash (do not permanently delete).
- Remove test images, previews and rejected drawings made along the way.
- Keep `characters/`, `icons/`, `configs/`, `assets/`, `references/`, the script and this guide. They are reused, and redrawing a hero costs Figma credits. Any old thumbnail can be rebuilt from its config for free.
- Only clean inside this kit and your own temporary files. Leave other folders alone.
