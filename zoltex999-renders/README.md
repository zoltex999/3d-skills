# zoltex999-renders

Give Claude your 3D file. You get pictures that look like someone printed it and photographed it.

![Close-up with visible layer lines](images/macro.jpg)

No model to describe, no Blender to learn.

| Sunlight | Parts |
|---|---|
| ![](images/sun.jpg) | ![](images/parts.jpg) |

## What you get

Five pictures, 1600 x 1200, in five places:

1. **Sunlight**: the main picture, with window shadows
2. **Cutting mat**: the parts seen from above
3. **Macro**: a detail, with the layer lines
4. **Desk**: the object in use
5. **Night**: a warm lamp in a dark room

You can also ask for 3:4 pictures, other angles or another place.

## Files it reads

STL, 3MF, STEP, OBJ, GLB and PLY. From a Bambu Studio project it also reads the filament colour and the layer height. Painted colours are not read.

## Install

**Claude app**

1. Turn on code execution: Settings, then Capabilities. Its name varies, "Code execution and file creation" or "Create and edit files".
2. Open Customize, then Skills. Click +, Create skill, Upload a skill.
3. Choose `zoltex999-renders.zip`. Do not unzip it.

**Claude Code**

Unzip it into your skills folder:

```bash
mkdir -p ~/.claude/skills && unzip zoltex999-renders.zip -d ~/.claude/skills
```

**Without installing**

Start a new chat, attach `zoltex999-renders-a-coller.md` and your 3D file. The whole skill is in that one file.

## Use it

Attach your file and write, in any language:

> Make realistic pictures of this. Frame in grey, clips in orange.

Then:

1. Claude opens the file and shows you a quick preview.
2. It asks if the object is the right way up, put together correctly and in the right colours. Then it **waits**.
3. Say "go". The five final pictures take about 20 minutes.

## What it runs on

| Where | Works? |
|---|---|
| Claude app, with code execution on | Yes. This is where it was tested |
| Linux, x86_64 | Should work. Same system as the test |
| Mac with Apple Silicon, macOS 13 or later | Should work, not tested |
| Windows | Use WSL. Not tested |
| Mac with an Intel chip, Linux on ARM | No. Blender has no module for them |

On your own computer you need Python 3.13. The setup checks this first and tells you what is missing.

## Good to know

- **Several parts on one plate?** Claude has to work out how they fit together, and it can be wrong. Look at the preview closely, or tell it how they go.
- **These are renders, not photos.** Say so when you publish. MakerWorld also asks for real photos of the print.
- **Someone else's model?** Check its licence before you publish pictures of it, and credit the author.
- It needs a place where Claude can run code and install packages. The first setup downloads Blender and takes a few minutes.

## If something goes wrong

| Problem | What to do |
|---|---|
| "Installing packages is blocked" | Allow network access to package managers in Claude's settings, or use Claude Code |
| The object is tiny or huge | Tell Claude the real size or the unit |
| It lies on its side | "Turn it, it stands on this face" |
| It stops in the middle | Write "continue" |

No 3D file yet? [zoltex999-makerworld](../zoltex999-makerworld) designs the object first.

Made by zoltex999 with Claude. Not affiliated with Anthropic, Bambu Lab or MakerWorld.
