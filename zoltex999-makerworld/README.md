# zoltex999-makerworld

Tell Claude what you want to 3D print. You get a printable model, then a short film, five realistic renders and two covers to show it off.

![Laptop stand on a desk](images/desk.jpg)

This laptop stand came out of a test run of the skill: model, film and pictures.

![The film](images/film.gif)

## What you get

- STL, STEP and 3MF files, turned the right way for printing
- A 19 second film, in 4:3 and 3:4
- Five renders in five places: sunlight, cutting mat, macro, desk, night
- Two covers, and a GLB file of the model

| Sunlight | Parts | Night |
|---|---|---|
| ![](images/sun.jpg) | ![](images/parts.jpg) | ![](images/night.jpg) |

## Install

**Claude app**

1. Turn on code execution: Settings, then Capabilities. Its name varies, "Code execution and file creation" or "Create and edit files".
2. Open Customize, then Skills. Click +, Create skill, Upload a skill.
3. Choose `zoltex999-makerworld.zip`. Do not unzip it.

**Claude Code**

Unzip it into your skills folder:

```bash
mkdir -p ~/.claude/skills && unzip zoltex999-makerworld.zip -d ~/.claude/skills
```

**Without installing**

Start a new chat, attach `zoltex999-makerworld-a-coller.md` and write your request. The whole skill is in that one file.

## Use it

Write what you need, in any language:

> Make me a stand for a 14 inch laptop. My printer is a Bambu Lab A1.

Then:

1. Claude asks up to four questions, such as sizes or colours.
2. It builds the model and checks it: closed mesh, bed size, thin walls, overhangs, parts that collide.
3. It shows you the model and **waits**. Ask for changes, or say "go".
4. After your "go", it makes the film and the pictures. Allow 30 to 40 minutes.

## What it runs on

| Where | Works? |
|---|---|
| Claude app, with code execution on | Yes. This is where it was tested |
| Linux, x86_64 | Should work. Same system as the test |
| Mac with Apple Silicon, macOS 13 or later | Should work, not tested |
| Windows | Use WSL. Not tested |
| Mac with an Intel chip, Linux on ARM | No. Blender has no module for them |

On your own computer you need Python 3.13, npm, ffmpeg, the cairo library and a C compiler. The setup checks this first and tells you what is missing.

## Good to know

- **Measure your real object.** Claude cannot check a size it was never given.
- **Print a test before you trust it.** Nothing is tested in real life.
- **Pictures are renders, not photos.** Say so when you publish. MakerWorld also asks for real photos of the print.
- **The film is silent** unless you attach a track. With a music tool connected, Claude makes one, then stops and asks you to download it yourself and attach it. Check that your plan with that service lets you download and use it.
- It needs a place where Claude can run code and install packages. The first setup downloads Blender and takes a few minutes.
- It uses a good amount of your Claude usage, since it writes, renders and checks everything.

## If something goes wrong

| Problem | What to do |
|---|---|
| "Installing packages is blocked" | Allow network access to package managers in Claude's settings, or use Claude Code |
| It stops in the middle | Write "continue" |
| A picture is ugly | Say which one and why: "redo the night one, brighter" |
| The model is wrong | Say so before "go". Changing it later means making all the pictures again |

You already have a 3D file and only want pictures? Use [zoltex999-renders](../zoltex999-renders).

Made by zoltex999 with Claude. Not affiliated with Anthropic, Bambu Lab or MakerWorld.
