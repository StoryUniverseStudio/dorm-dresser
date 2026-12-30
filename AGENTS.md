# Dorm dresser: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Dorm dresser.blend` | The adjustable assembly |
| `Dorm dresser - *.blend`, `Dorm dresser open - *.blend`, `Dorm dresser with grooves - *.blend`, `Dorm dresser with scoops - *.blend`, `Dorm dresser with pulls - *.blend`, `Dorm dresser with knobs - *.blend`, `Dorm dresser tall - *.blend` | Ready-made, as plain meshes |
| `source/dorm_dresser.py` | Where every piece goes. **This is the master** |
| `source/finish.py` | Swaps the colours |
| `source/live.py` | Turns sizes into drivers. The same file is in our other assemblies |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Dorm dresser.blend", link=False) as (src, dst):
    dst.collections = ["Dorm dresser"]
bpy.context.scene.collection.children.link(dst.collections[0])
dresser = bpy.data.objects["Dorm dresser"]
dresser["Drawers"] = 4
dresser["Drawer 1 open"] = 0.3
dresser["Drawer fronts"] = 3
dresser.update_tag()
bpy.context.view_layer.update()
```

- **Call `update_tag()`** after setting values from a script, or nothing moves.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or its parts and materials are missing.
- Units are metres.

## What to rely on

- **Origin:** the **Dorm dresser** empty is under the middle of the dresser, at floor level. The front faces -Y.
- **Collections:** named after the dresser, such as `Dorm dresser open`. The empty inside is always `Dorm dresser`.
- **The top surface** is at Height above the floor.
- **Pieces:** `Dorm dresser, <part>`, such as `Dorm dresser, drawer 1`, `Dorm dresser, left side` and `Dorm dresser, top`.

## Known traps

- **Everything is linked, not copied.** To change a part, change its own repository. Ready-made files here store only the shapes that no other file has.
- **To use it inside something else,** link its collection and make a library override, with `collection.override_hierarchy_create(scene, view_layer, do_fully_editable=True)`. Changed settings are then kept. To hide it, set or drive **Shown** on its control object. Drivers added to its other pieces are lost when the file is saved.
- **Things in a drawer don't move with it.** Parent them to that drawer's object.
- **In the ready-made files** the drawers are fixed. The middle of each slide can't follow, so for another position, use the adjustable file.
- **Unused pieces are hidden, not deleted.** In `Dorm dresser.blend`, drivers set `hide_render` and `hide_viewport`.
- **Two in one scene** need the second one's names, because Blender adds `.001`.
- **Drivers must stay simple,** or they stop working on other computers.

## Change it

1. To change the shape of a part, change that part's repository. To change what goes where, edit `source/dorm_dresser.py`.
2. Get every repository it needs with `asset_tool.py fetch dorm-dresser --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps.
4. Check every kind of front, both kinds of slide, 2 and 6 drawers, and the smallest and largest sizes with everything open.
5. Keep object, collection and setting names the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
