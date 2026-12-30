# Dorm dresser: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the dresser.

## Files

| File | What it is |
|---|---|
| `Dorm dresser.json` | The recipe: every setting, part and position. **This is the master** |
| `Dorm dresser.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Dorm dresser** empty is under the middle of the dresser, at floor level. The front faces -Y.
- **Collections:** `Dorm dresser`. Ready-made versions are named after themselves, such as `Dorm dresser open`. The empty inside is always `Dorm dresser`.
- **The top surface** is at Height above the floor.
- **Pieces:** `Dorm dresser, <part>`, such as `Dorm dresser, drawer 1`, `Dorm dresser, left side` and `Dorm dresser, top`.

## Known traps

- **Things in a drawer don't move with it.** Parent them to that drawer's object.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them. Their drawers are fixed. For another position, use the adjustable file, because the middle of each slide can't follow.
- **Unused pieces are hidden, not deleted.** In `Dorm dresser.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Dorm dresser.json`, then follow the shared guide. Check every kind of front, both kinds of slide, 2 and 6 drawers, and the smallest and largest sizes with everything open.
