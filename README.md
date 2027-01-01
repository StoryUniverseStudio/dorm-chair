# Dorm chair

An adjustable university dorm chair for Blender, in oak with padded or wooden seats, that rocks back on its runners.

![An oak dorm chair with a green padded seat and back](images/preview.jpg)

- **Two positions:** upright, or tipped back onto the sloping ends of its runners
- **Adjustable:** size, seat height, pads and colours
- **Every piece is separate:** runners, legs, posts, rails, seat, back and pads
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/dorm-chair
python3 asset-format/asset_tool.py fetch dorm-chair
```

Then link or append the **Dorm chair** collection from `Dorm chair.blend`. It has no scripts inside.

It's 46 cm wide, 57 cm deep and 81 cm high, with the seat at 46 cm. Move or turn it with the **Dorm chair** empty, which is at floor level. Made and tested in Blender 5.3. Older versions haven't been tested.

![Padded, wooden and leaning back](images/versions.jpg)

![The six fabric colours](images/colours.jpg)

## Changing it

Open `Dorm chair.blend`, select the **Dorm chair** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Width, Depth, Height | The size. Depth is along the runners | 0.38 to 0.62 m, 0.50 to 0.68 m, 0.72 to 1.00 m |
| Seat height | To the front edge of the seat | 0.40 to 0.54 m |
| Lean | 0 is upright, 1 is tipped right back | 0 to 1 |
| Padded seat, Padded back | Off is bare wood | 0 off, 1 on |
| Fabric colour | The padding | 0 green, 1 navy, 2 burgundy, 3 charcoal, 4 grey, 5 brown |
| Wood colour | The stain on the oak | 0 light, 1 honey, 2 brown |
| Wear | Knocks, rubbed edges and a pressed-down seat | 0 to 1 |

- **A very tall back** leans out past the runners.
- **Values of Lean between 0 and 1** are for animation. It wouldn't stay there by itself.

![Close-up of the seat](images/close-up.jpg)

## Where the design comes from

It's a common type of American university chair, often called a two-position chair. The main size follows published furniture lists. The angles, wood thicknesses and other details are estimates, and it isn't a copy of any maker's chair.

## What it's made from

| Part | Repository |
|---|---|
| All the wooden pieces | [Sawn board](https://github.com/StoryUniverseStudio/sawn-board) and [Varnished oak](https://github.com/StoryUniverseStudio/wood-oak-varnished) |
| Pads | [Seat pad](https://github.com/StoryUniverseStudio/seat-pad) |
| Fabric | [Upholstery fabric](https://github.com/StoryUniverseStudio/upholstery-fabric) |

## Rebuilding it

You only need this if you change the design. The chair is described in one file, `Dorm chair.json`, which lists its settings, its parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch dorm-chair --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "dorm-chair/Dorm chair.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Dorm chair wooden:Standard"`, or leave out `--make` to build everything.

| Chair | Faces: Hero, Standard, Background |
|---|---|
| Dorm chair, padded in green | 426,000, 26,000, 530 |
| Dorm chair wooden | 306,000, 19,000, 150 |
| Dorm chair leaning | 426,000, 26,000, 530 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.4.0/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

[Dorm desk](https://github.com/StoryUniverseStudio/dorm-desk) is made to go with it.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.2.0:** [Human figure](https://github.com/StoryUniverseStudio/human-figure) can sit on it. It has two new places, `sitting place` and `seat front`. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Dorm chair.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The adjustable chair looks and works the same. The old files and scripts are in version 1.1.0
- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
