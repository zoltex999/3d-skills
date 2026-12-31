---
name: zoltex999-makerworld
description: Design a 3D-printable object from a plain request, check it, then after approval produce a full launch kit - a 19 second motion film, five photoreal renders, covers and print files. Use for "make me a laptop stand", "model a holder for X", "modélise un support", or any request to design something to 3D print and show it off, publish it on MakerWorld or Printables, or get a product video of it. If the person already has the 3D file and only wants pictures, zoltex999-renders is the better fit.
---

# zoltex999-makerworld

From one sentence ("a laptop stand") to a printable model and the pictures and film that present it.

The work has two halves with one gate between them. Visuals cost about half an hour of computing. If the shape is wrong, all of it is wasted. So nothing in the second half starts until the person has seen the model and said it is right.

```
1 Understand  ->  2 Model  ->  3 Check  ->  4 Show  ->  GATE  ->  5 Direct  ->  6 Preview  ->  7 Produce  ->  8 Deliver
```

Write to the person in their language, in short plain sentences. They want the object, not a report on the method. Text inside the film stays in English unless they ask otherwise.

## Setup

Run once, before modelling: `bash scripts/setup.sh`. It must end with `READY`. It installs build123d, Blender as a Python module, two open-licence fonts, and compiles the film renderer. It needs Python 3.13. If the computer has another version, create a virtual environment with 3.13 and activate it in every command that uses these scripts. If setup stops, it prints what is missing: tell the person, and ask before installing system tools. Solve it now rather than after the gate.

If this skill was pasted into the chat, there is no `scripts` folder yet. The files are at the end under "Script files". Save each one exactly as given into `scripts/`, then run setup. If the skill arrived as an attached file, extract the blocks from that file with a few lines of Python instead of retyping them.

Work in a folder per object. Every script is run from that folder, reads `project.json` there, and writes to `out/`. The commands below write `scripts/` for the folder where the scripts were saved: use its real path.

## 1. Understand

Look for what decides the shape: what the object holds or touches, the sizes of those things, the load, the printer bed, the filament colours available.

Ask only for what would change the geometry, in one message, four questions at most. Offer a default for each so the person can answer "ok". For a laptop stand: which laptop or which width and depth, fixed or folding, how high, which printer.

Published dimensions of a commercial product can be looked up. State the source. A dimension you could not confirm is an assumption, so say it is one and say how to measure it.

Do not design weapons, weapon parts or replicas of them, or copies of protected characters or logos.

## 2. Model

Write `part.py` with build123d. All numbers at the top as named values, millimetres, z up, front of the object towards -y, standing on z = 0, every part in its assembled position. Export one STL per part to `parts/`, and a STEP beside it so people can modify it.

What makes a printed part good:

- **Choose the print orientation first, then the shape.** Layers are weak when pulled apart, so loads should run along them. Aim for no supports: 45 degree undersides, short bridges, teardrop or flat-topped side holes.
- **Clearance is designed, never hoped for.** 0.15 mm per side for a push fit, 0.3 for a sliding fit, 0.4 for a loose one.
- **Walls** of 1.2 mm at least, 3 mm or more where it carries weight, multiples of 0.4 mm.
- **Soft edges.** Round the 2D outline before extruding (`fillet(sketch.vertices(), r)`), then add a small chamfer on the top and bottom faces. Filleting a finished solid with many short edges tends to fail.
- **Large objects** are split to fit the bed, with joints that locate themselves.
- **Material.** PLA creeps under constant load and softens near 55 °C. Say PETG when the object lives in a car, near heat, or under a permanent spring load.

Design it, do not just satisfy it. A bracket made of boxes is correct and dull. Take away the material that does no work, line edges up with each other, reuse one radius, let one feature be the thing people recognise. Then stop.

If the object holds something, model a plain stand-in for that thing in `props/` in the same coordinates: right size, simple shape, no brand marks. It proves the fit and makes the "in use" picture believable.

## 3. Check

Write `project.json` (format below), then `python3 scripts/check.py`. It tests closed meshes, single bodies, bed size, contact with the bed, overhangs, thin walls and collisions between parts, and writes oriented STL files, 3MF plates and a GLB. Fix the model until it prints `PASS`.

It cannot judge everything. Work out yourself whether the object tips over, whether it can be assembled in the order you imagine, whether fingers and cables have room, and whether the stand-in touches where it should.

## 4. Show, then stop

Make quick pictures: `python3 scripts/render.py AD preview` (about a minute). Look at them before the person does. Send them with:

- what it is, in one or two sentences, and the overall size
- number of parts, print orientation, supports or not
- the assumptions that remain, and what to measure
- what was not tested. Nothing has been printed, so say so

Then ask, in the person's language, something like: **"Is the model right? Shall I move on to the visuals, or do you want to change something?"**

End the turn there. If they ask for a change, make it, check it, show it and ask again. A question or a vague comment is not approval. "ok", "go", "c'est bon" is.

If the session cannot get an answer (a scheduled run), stop at this point and deliver the model alone.

## 5. Direct

Decide this before touching a script. It is what separates a launch film from generated filler.

- **One idea.** Say in a sentence why someone would want this object. The film exists to land that sentence.
- **Colour from the object.** Background, accent and ink are chosen around the filament colours. The object must stand out on all three, since it appears on each. Avoid the reflex palettes: purple to blue gradients, neon on black, beige with terracotta.
- **Type with a voice.** One heavy display face and one quiet text face. Defaults are Dela Gothic One and Archivo. Change them when another pair suits the object: delete `scripts/display.ttf`, then `DISPLAY_FONT=... DISPLAY_WEIGHT=... bash scripts/setup.sh`, using Fontsource package names.
- **Few words, all true.** The name is one or two short words. Claims and facts are things measured on the model: part count, size, angle, screws. Never print time or weight unless a slicer or the person gave the figure. Never "revolutionary", "elevate", "seamless".
- **A tagline a person could say.** Two or three lines, plain, with a little wit if it comes naturally.
- **Close-ups show decisions.** Pick the joint, the curve, the lip. Not random corners.

Fill in `film`, and `shots` where the defaults do not suit the object.

### Music, then stop

Settle the music now, while the person is still there and before any long render. The film is cut on a beat: 120 BPM, 19 seconds, cuts every half second from second 2 to 4, hits at 8.0 and 8.5, the drums out at 13 while the tagline lands, one last hit at 15.5.

**The sound to aim for.** A product launch by a company with taste: confident, warm, a little restrained. Generated tracks drift towards the stock music of a 2014 tutorial, and that cheapens a good film. Two tracks that work were measured, the one of the C5 Brace film and the one of the Claude Opus 5.5 announcement. They share four things:

- **The bass carries it.** Once the groove is in, more than half of the energy sits below 150 Hz and less than 5 % above 2 kHz. The top stays soft and dark.
- **One short idea.** A muted riff or two chords that repeat, in a minor or undecided key.
- **Few sounds, few hits.** Three to five hits per second, with air between them.
- **A shape.** It starts almost empty, fills up, stops for real once, then lands one last hit.

**The prompt.** Start from this one. It made the C5 Brace track:

> Minimal, confident tech product launch track, modern electronic pop, exactly 120 BPM, A minor, instrumental. Tight punchy kick, crisp finger snaps, round warm synth bass, playful muted marimba and pluck riff, clean spacious modern production. Starts with 2 seconds of sparse plucks alone, then the full groove drops at 0:02 and stays energetic and bouncy until 0:13. At 0:13 the drums cut out abruptly, leaving near silence, then one big final chord hit at 0:15.5 rings out and fades by 0:19.

Keep the first words, the minor key, the round warm bass, the spacious production and the ending. Change one or two things so that two films do not sound the same: the instrument of the riff (felt piano, palm-muted guitar, soft electric piano, dry wooden knocks) or the feel of the groove.

- **Describe the sound, never the object.** A ski part does not need "sunny mountain holiday": words like that bring the bells and the claps back.
- **Leave out of the prompt:** ukulele, whistling, glockenspiel, bells, a bright marimba in front, hand claps, cheerful piano chords, a happy four-chord loop, risers, a big EDM drop, and the words happy, sunny, uplifting, inspiring, fun, corporate, background music.
- **Four time cues at most.** A prompt that dictates every hit gives a jingle. The exact fit comes from the cut, below.
- **Do not go abstract either.** Without a steady pulse and a riff, the cuts have nothing to land on.

**Then, case by case:**

- **They gave a track:** use it and carry on.
- **A music tool is connected:** check that the generation is covered by their credits, then make one instrumental track with that prompt. Do not download it yourself, through the tool, a script or a browser. As soon as it is ready, **stop** and send one message with:
  - the link to the track on the music service
  - what to do: "Listen to it. If you like it, download it with the button on that page and attach the file here. If it sounds like stock music, tell me what bothers you and I will change the prompt."
  - what the service's current terms say about their plan, in one sentence: downloads, credit to give, allowed uses. Look it up, since a visible button does not prove that the plan includes downloads. ElevenLabs is an example: in December 2026 its music terms listed downloads as not permitted on the Free plan. Say it plainly and let them decide
  - the other two choices: attach any track they have the right to use, or say "silent"

  Then end the turn. Do not start the previews or the renders until they answer.
- **No music tool:** ask whether they want to attach a track, and carry on with a silent film if they do not.

The person downloads the file, because it is their account and their agreement with the service. When the file arrives, check that it plays, lasts at least 19 seconds and sits near 120 BPM. Never make the music with a script: a silent film is better than beeps.

You cannot hear the track, so measure it: the share of energy below 150 Hz and above 2 kHz, the level of each second, the hits per second. If it is bright, busy or flat, say so before the renders and let the person decide. Then make it fit. A track rarely lands on the cues by itself, and the C5 Brace one did not: it was recut. At 120 BPM a bar lasts 2 seconds, so rebuild the 19 seconds from whole beats of the file: a quiet bar at 0, the fullest groove at 2, a lighter bar at 10, the drums out at 13, the last hit at 15.5. Fade each join over about 10 milliseconds and keep the original file.

## 6. Preview

```
F=20,58,65,80,95,110,135,190,230,252,290,320,350,385,410,440,475,569
python3 scripts/film.py 4x3 sheet $F .4
python3 scripts/film.py 3x4 sheet $F .4
python3 scripts/render.py ABCDE preview
```

About five minutes in total. Open `out/board-film-4x3.png`, `out/board-film-3x4.png` and `out/board-renders.png`, and judge them like an art director who did not make them:

- Does the object read at once, at the size of a phone thumbnail?
- Any text cut, crowded, touching the object, or too small?
- Does each close-up show something worth showing, with nothing blocking the lens?
- Do the five renders look like five places, not one place five times?
- Does the object sit on the ground, at a believable scale, in the right orientation?
- Is anything burnt out, muddy, or the same colour as its background?

Fix and preview again until it holds. This is the cheap place to be demanding. Send the boards to the person as a progress note and carry on without waiting, unless they answer.

## 7. Produce

Use the file the person attached in step 5, or none for a silent film. If they send a track after the film is done, add it to the finished files instead of rendering again: `ffmpeg -i film.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5,afade=t=out:st=18.2:d=0.8" -ar 48000 -c:a aac -b:a 192k -t 19 -movflags +faststart film-music.mp4`

```
bash scripts/film.sh music.wav        # leave the file out for a silent film
python3 scripts/render.py ABCDE
```

On two processor cores, expect around 10 minutes for the film in both formats and 18 for the renders. That is longer than one command is usually allowed, so start them in the background, one after the other, and wait for them before replying.

Then check the results themselves, not the previews: 19 seconds and 570 frames, a frame from each scene, audio present, each render opened at full size. Redo the ones that are not good enough. `render.py D` redoes one picture. After a change to the film, `film.sh` rebuilds it.

## 8. Deliver

```
print/    STL per part in print orientation, 3MF plates, STEP
film/     4:3 and 3:4 MP4, the two covers
renders/  five PNG
model/    GLB
README.txt   print settings, assembly, what was not tested
```

Send the files with a few lines: what to print and how, what has not been tested, and the credit or limits that come with the music.

Be straight about the pictures. They are renders, not photographs. MakerWorld and similar sites ask for real photos of the printed object, and their rules change, so check the current ones before advising. Models made mostly by AI may also need a label there. Never upload or publish anything unless the person asks for it.

## project.json

```json
{
 "slug": "lean-stand",
 "bed": [256, 256, 256],
 "parts": [
  {"name": "left", "file": "parts/left.stl", "color": "#E4572E", "up": [-1, 0, 0], "layer": 0.2, "explode": [-55, 0, 0]},
  {"name": "bar",  "file": "parts/bar.stl",  "color": "#D9DAD4", "up": [0, 0, 1],  "layer": 0.2, "explode": [0, -25, 0]}
 ],
 "props": [{"file": "props/laptop.stl", "color": "#A9ACB0", "rough": 0.35, "metal": 0.9}],
 "film": {
  "colors": {"background": "#E9EDE4", "accent": "#F0B429", "ink": "#1F2A2E"},
  "kicker": "Introducing",
  "title": ["LEAN", "STAND"],
  "claims": ["4 parts.", "0 screws."],
  "facts": [["250 mm", "wide"], ["19°", "tilt"]],
  "tagline": ["Chin up,", "laptop."],
  "footer": ["Laptop stand", "Prints without supports"],
  "azimuth": 24, "elevation": 16,
  "closeups": [{"at": [-120, -117, 30], "az": 50, "el": 20, "size": 90}]
 },
 "shots": {"C": {"at": [-120, -117, 30], "size": 80}, "E": {"props": true}}
}
```

- `up`: the direction, in assembled coordinates, that points up while printing. It drives the print files, the layer lines and the printing scene.
- `explode`: where the part goes when the object opens, in millimetres. For a single part leave it out and write claims that suit, such as "One piece." and "No supports."
- `az`: 0 looks from the front, positive looks from the left side. `el`: height of the view in degrees.
- `closeups`: four, in millimetres in assembled coordinates. Left out, the script picks outer corners, which is rarely the best choice.
- `shots`: optional changes per render: `az`, `el`, `lens`, `fill`, `exposure`, `floor`, `wall`, `wood`, `rot`, `props`, and `at` and `size` for C. An extra view reuses a place under a new letter: `"F": {"from": "A", "az": -60}`, then `render.py F`. Add `tall` to a command for 3:4.

## What the scripts make

Film, 570 frames at 30 per second. The word opens and its dot swallows the screen, four close-ups on the beat, the object spins in with its name, it comes apart and snaps together, it prints layer by layer while the facts count up, the tagline lands, the object drops in for the last frame.

Renders, 1600 x 1200:

| Shot | Place | Purpose |
|---|---|---|
| A | sunlit plaster, window shadows | the hero picture |
| B | cutting mat from above | the parts laid out |
| C | dark surface, macro lens | the detail, layer lines visible |
| D | wooden desk by a window, with the stand-in | in use |
| E | dark room, warm lamp and blue night | mood |

These are a starting point, not a formula. When an object calls for something else, such as a plant hanger on a wall or a bike part on concrete, edit `scene()` in `render.py`. When the film needs another scene, edit `pose()` and `frame()`. Keep the beat grid.
