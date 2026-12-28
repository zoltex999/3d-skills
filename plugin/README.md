# Zoltex999 3D

Two skills for people who 3D print. One designs an object from a sentence. The other makes realistic pictures of a 3D file you already have. Both show you a preview and wait for your approval before the long renders.

![Render of a laptop stand on a desk](images/desk.jpg)

## Skills

| Skill | You give | You get |
|---|---|---|
| zoltex999-makerworld | A sentence, such as "make me a stand for a 14 inch laptop" | STL, STEP, 3MF and GLB files, a 19 second film, five renders and two covers |
| zoltex999-renders | An STL, 3MF, STEP, OBJ, GLB or PLY file | Five realistic pictures of the object |

![Render of a close-up with visible layer lines](images/macro.jpg)

## Install in Claude Code

```bash
claude plugin marketplace add zoltex999/3d-skills && claude plugin install zoltex999-3d@zoltex999
```

## How to use it

Write what you want, in any language:

- "Make me a stand for a 14 inch laptop. My printer is a Bambu Lab A1."
- "Make realistic pictures of this file. Frame in grey, clips in orange."

Look at the preview, ask for changes, then say "go". The film and pictures take 30 to 40 minutes with zoltex999-makerworld. The five pictures take about 20 minutes with zoltex999-renders.

## What it installs and runs

The first use runs the `setup.sh` script of the skill. It needs network access to package registries and downloads:

- from PyPI, for both skills: numpy, opencv-python-headless, trimesh, networkx, lxml, scipy, build123d and bpy (Blender as a Python module)
- from PyPI, for zoltex999-makerworld only: cairocffi, fonttools, brotli, pillow and manifold3d
- from npm, for zoltex999-makerworld only: the open-licence fonts Dela Gothic One and Archivo, from Fontsource

With zoltex999-makerworld, the setup also compiles `raster.c`, the film renderer included in the plugin. That skill needs bash, npm, a C compiler, ffmpeg and the cairo library.

Outside a virtual environment, the setup uses pip's `--break-system-packages` option. Use a virtual environment if you do not want packages added to your system Python.

## What it runs on

| Where | Works? |
|---|---|
| Claude app, with code execution on | Yes. This is where it was tested |
| Linux, x86_64 | Should work. Same system as the test |
| Mac with Apple Silicon, macOS 13 or later | Should work, not tested |
| Windows | Use WSL. Not tested |
| Mac with an Intel chip, Linux on ARM | No. Blender has no module for them |

On your own computer you need Python 3.13. zoltex999-makerworld also needs npm, ffmpeg, the cairo library and a C compiler. The setup checks this first and tells you what is missing.

## Data

The scripts run where Claude runs its commands. They read the files you give and write the results in the working folder. They do not upload your files and contain no tracking. zoltex999-makerworld may look up the published size of a commercial product, and may use a music tool if you have connected one. It never downloads the track: it asks you to do it.

## Limits

- The pictures are renders, not photographs. Say so when you publish them.
- Nothing is tested in real life. Measure your object and print a test first.
- For someone else's model, check its licence before publishing pictures of it.

## Licence

PolyForm Noncommercial 1.0.0. See the LICENSE file.

Made by zoltex999 with Claude. Not affiliated with Anthropic, Bambu Lab or MakerWorld.
