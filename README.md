# Dorm dresser

An adjustable university dorm dresser for Blender, in oak with a laminate top, five kinds of drawer front and drawers that open.

![An oak dorm dresser with two of its three drawers open](images/preview.jpg)

- **Every drawer opens** on its own metal slides, with dovetailed corners inside
- **Five kinds of front:** sloped top edge, grooves, scoops, wire pulls or wooden knobs
- **Two kinds of slide:** ball bearings that open all the way, or simpler rollers
- **Adjustable:** size, number of drawers and colours
- **Every piece is separate:** top, edging, sides, rails, back, drawers, slides, handles and feet
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/dorm-dresser
python3 asset-format/asset_tool.py fetch dorm-dresser
```

Then link or append the **Dorm dresser** collection from `Dorm dresser.blend`. It has no scripts inside.

It's 76 cm wide, 51 cm deep and 76 cm high (30 × 20 × 30 in). Move or turn it with the **Dorm dresser** empty, which is at floor level. Made and tested in Blender 5.3. Older versions haven't been tested.

![The five kinds of drawer front](images/fronts.jpg)

![The tall one, with five drawers](images/tall.jpg)

## Changing it

Open `Dorm dresser.blend`, select the **Dorm dresser** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Width, Depth, Height | The size | 0.50 to 1.22 m, 0.40 to 0.80 m, 0.45 to 1.25 m |
| Drawers | All the same size | 2 to 6 |
| Drawer 1 open to Drawer 6 open | How far each one is out, counted from the top | 0 to 0.70 m |
| Drawer fronts | How the drawers are pulled open | 0 finger groove, 1 short grooves, 2 scoop, 3 wire pulls, 4 wooden knobs |
| Slides | Ball bearings open all the way, and rollers most of the way | 0 ball bearings, 1 rollers |
| Wood colour | The stain on the oak | 0 light, 1 honey, 2 brown |
| Top finish | The laminate on top | 0 light oak, 1 brown oak, 2 maple, 3 white, 4 grey, 5 black |
| Wear | Knocks and rubbed edges | 0 to 1 |

- **A low dresser has room for fewer drawers,** so a high number may give you less than you asked for.
- **Drawers stop** before they'd come off. With rollers, that's about 9 cm sooner.

![Close-up of an open drawer and its slides](images/close-up.jpg)

## Where the design comes from

It's a common type of American university dresser. The size and the way it's built follow published university furniture lists and standards. The top's thickness, the handles and other details are estimates, and it isn't a copy of any maker's dresser.

## What it's made from

| Part | Repository |
|---|---|
| Drawers | [Drawer](https://github.com/StoryUniverseStudio/drawer) |
| Slides | [Ball slide](https://github.com/StoryUniverseStudio/ball-slide) and [Drawer slide](https://github.com/StoryUniverseStudio/drawer-slide) |
| Top, edging, sides, rails and back | [Sawn board](https://github.com/StoryUniverseStudio/sawn-board) |
| Wire pulls | [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) |
| Knobs | [Turned part](https://github.com/StoryUniverseStudio/turned-part) |
| Feet | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Wood | [Varnished oak](https://github.com/StoryUniverseStudio/wood-oak-varnished) |
| Laminate and plastic edging | [Laminate](https://github.com/StoryUniverseStudio/laminate) |
| Metal of the ball-bearing slides | [Zinc-plated steel](https://github.com/StoryUniverseStudio/zinc-plated-steel) |
| Coating on the roller slides and pulls, and the plastic parts | [Powder coat](https://github.com/StoryUniverseStudio/powder-coat) |

## Rebuilding it

You only need this if you change the design. The dresser is described in one file, `Dorm dresser.json`, which lists its settings, its parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch dorm-dresser --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "dorm-dresser/Dorm dresser.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Dorm dresser open:Standard"`, or leave out `--make` to build everything.

| Dresser | What's different | Faces: Hero, Standard, Background |
|---|---|---|
| Dorm dresser | Three drawers with sloped top edges | 792,000, 82,000, 1,800 |
| Dorm dresser open | Two drawers part-way out | 792,000, 82,000, 1,800 |
| Dorm dresser with grooves | Grooves that stop short of the ends | 792,000, 82,000, 1,800 |
| Dorm dresser with scoops | Honey oak, maple top | 792,000, 82,000, 1,800 |
| Dorm dresser with pulls | Honey oak, grey top | 838,000, 86,000, 2,300 |
| Dorm dresser with knobs | Brown oak | 895,000, 85,000, 2,300 |
| Dorm dresser tall | 102 cm (40 in) high, five drawers | 1,104,000, 123,000, 2,800 |

They all have ball-bearing slides, and only the tall one differs in size.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.4.0/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

[Dorm desk](https://github.com/StoryUniverseStudio/dorm-desk) and [Dorm chair](https://github.com/StoryUniverseStudio/dorm-chair) are made to go with it.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Dorm dresser.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The adjustable dresser looks and works the same. The old files and scripts are in version 1.1.0
- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
