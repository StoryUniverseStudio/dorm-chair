# Dorm chair: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the chair.

## Files

| File | What it is |
|---|---|
| `Dorm chair.json` | The recipe: every setting, part and position. **This is the master** |
| `Dorm chair.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Dorm chair** empty is under the middle of the chair, at floor level. The front faces -Y.
- **Places for a person:** `sitting place` is where the back of the hips goes, on top of the seat, and `seat front` is its front edge. Both follow the seat height. In a recipe, put a person on `sitting place`.
- **Collections:** `Dorm chair`. Ready-made versions are named after themselves, such as `Dorm chair leaning`. The empty inside is always `Dorm chair`.
- **Leaning:** the pieces hang from `Dorm chair, rocker`, which turns on the bend in the runners. Full lean is 0.19 radians.
- **Pieces:** `Dorm chair, <part>`, such as `Dorm chair, seat` and `Dorm chair, left back post`.

## Known traps

- **Lean is a decimal number.** Set `1.0`, not `1`.
- **The seat board is inside the pad** on a padded chair.
- **Seat height is to the edge.** The middle of a pad is about 1 cm higher.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.
- **Unused pieces are hidden, not deleted.** In `Dorm chair.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Dorm chair.json`, then follow the shared guide. Check both seats and backs, upright and leaning, at the smallest and largest sizes.
