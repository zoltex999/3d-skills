# Zoltex999 3D

Two skills for people who 3D print. One designs an object from a sentence. The other makes realistic pictures of a 3D file you already have. Both show you a preview and wait for your approval before the long renders.

![Render of a laptop stand on a desk](images/desk.jpg)

## Skills

| Skill | You give | You get |
|---|---|---|
| zoltex999-makerworld | A sentence, such as "make me a stand for a 14 inch laptop" | STL, STEP, 3MF and GLB files, a 19 second film, five renders and two covers |
| zoltex999-renders | An STL, 3MF, STEP, OBJ, GLB or PLY file | Five realistic pictures of the object |

![Render of a close-up with visible layer lines](images/macro.jpg)

## How to use it

Write what you want, in any language:

- "Make me a stand for a 14 inch laptop. My printer is a Bambu Lab A1."
- "Make realistic pictures of this file. Frame in grey, clips in orange."
- "Design a hook for my headphones that clamps on a 25 mm desk. No screws. Show me the model first."

Look at the preview, ask for changes, then say "go". The film and pictures take 30 to 40 minutes with zoltex999-makerworld. The five pictures take about 20 minutes with zoltex999-renders. Claude writes its tools first, so the first object takes longer.

## What it installs and runs

This plugin contains no program, only written instructions. Claude reads them and writes its own Python tools, and one small C renderer for the film, in the folder of your object. You can read these tools before they run. Two people can get slightly different tools, so results vary a little.

To run them, Claude needs network access to package registries. It installs, in a virtual environment:

- from PyPI, for both skills: numpy, opencv-python-headless, trimesh, networkx, lxml, scipy, build123d and bpy (Blender as a Python module)
- from PyPI, for zoltex999-makerworld only: cairocffi, fonttools, brotli and manifold3d
- from Fontsource, for zoltex999-makerworld only: the open-licence fonts Dela Gothic One and Archivo

The film also needs ffmpeg, the cairo library and a C compiler. Claude asks before it installs system tools.

A version of these skills with ready-made scripts is in the same repository, in the `plugin` folder.

## What it runs on

| Where | Works? |
|---|---|
| Claude app, with code execution on | Should work, if package downloads are allowed |
| Linux x86_64, Windows, Mac with Apple Silicon and macOS 13 or later | Should work, not tested |
| Mac with an Intel chip, Linux on ARM | No. Blender has no module for them |

On your own computer you need Python 3.13.

## Privacy

The plugin has no server and its author receives nothing. It collects, stores and shares no personal data.

- Claude reads the 3D files you give it and writes the results in the working folder. The instructions never ask it to send your files anywhere.
- zoltex999-makerworld may search the web for the published size of a commercial product, such as a laptop. That search holds the product name.
- Package downloads go to the registries listed above.
- What you write to Claude is handled under Anthropic's own privacy policy.

## If something goes wrong

- **Blender does not install**: check that Python is version 3.13, and see the table above.
- **The object lies on its side or in pieces**: say how it stands and how it goes together. Claude shows a new preview.
- **The film or pictures take hours**: ask Claude to check its tool against the brief. The time it should take is written there.
- **Anything else, or a security problem**: open an issue at https://github.com/zoltex999/3d-skills/issues

## Limits

- The pictures are renders, not photographs. Say so when you publish them.
- Nothing is tested in real life. Measure your object and print a test first.
- For someone else's model, check its licence before publishing pictures of it.

## Licence

PolyForm Noncommercial 1.0.0. See the LICENSE file.

Made by zoltex999 with Claude. Not affiliated with Anthropic, Bambu Lab or MakerWorld.
