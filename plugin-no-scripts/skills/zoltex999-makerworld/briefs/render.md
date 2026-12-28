# Brief: the render tool

Write a Python tool that turns the parts in `project.json` into photoreal pictures with Blender's `bpy` module and the Cycles engine. Save it in `tools/` inside the work folder. Read this whole brief before writing. The numbers were tuned by eye on real objects: keep them unless the object gives you a reason.

## How it is used

It takes a list of shot letters, plus two optional words. `preview` makes small quick pictures and one contact sheet, three per row, called `board-renders`, in `out/`. `tall` swaps width and height. Finals go to `out/` as PNG, called `<slug>-render-<n>`, with A as 1, B as 2 and so on.

| Mode | Size | Samples |
|---|---|---|
| preview | 560 x 420 | 24 |
| final | 1600 x 1200 | 56 |

Start every shot from an empty Blender scene. Print the time each one took.

## Scene basics

- One Blender unit is 10 mm. The model is in millimetres, z up, front towards -y.
- Centre the assembled object on x and y, and stand it on z = 0.
- RAD is the radius of the sphere around the assembled object. S is RAD / 60. Multiply light positions and light sizes by S, and light power by S squared, so a keyring and a shelf are lit alike.
- Apply `turn` around the centre of the part, then `move`. Turn the `up` vector with it.
- Smooth shading, with edges sharper than 28 degrees kept sharp.

## The printed plastic

This material makes or breaks the picture. Build it from nodes, in the object's own coordinates:

- **Side walls**: a bump that repeats once per layer along `up`, shaped like the absolute value of a sine, so each layer is a small rounded bead. Add a slight random height per layer and a very slow wobble of about 0.1 mm. Depth 0.17 mm at a 0.2 mm layer, strength 0.9.
- **Flat tops and bottoms** (normal within about 20 degrees of `up`): replace it with diagonal lines 0.42 mm apart, at 45 degrees, at about half the depth.
- A Bevel node of 0.28 mm radius under the bump, so edges catch the light.
- Roughness between 0.40 and 0.54, driven by a soft noise. No metal, no transparency.

Convert hex colours from sRGB to linear.

## Camera

Azimuth 0 looks from the front, positive looks from the left side. Elevation lifts the camera. Sensor 36 mm wide. Find the distance by projecting the points of the object, and iterate until the object fills the asked share of the frame and is centred. Use depth of field with 7 blades, focused near the front of the object, and scale the f-number down with Blender's units so the blur looks like a real product photo: the object sharp, the background soft.

## The five places

Light positions are in millimetres before scaling by S. Colours are defaults that `shots` can change. "Fill" is the share of the frame.

| | A hero | B laid out | C macro | D in use | E mood |
|---|---|---|---|---|---|
| Ground | plaster #E3DACB | cutting mat #23363A | plaster #2A2D31, smoother | wood #C79C6C to #7E5632 | plaster #3B3F45, a little glossy |
| Wall | none | none | none | plaster #CFC9BE behind | plaster #2B3340 behind |
| Azimuth, elevation | 28, 20 | 9, 74 | 42, 22 | 27, 15 | -31, 14 |
| Lens, f-number | 82 mm, 16 | 66 mm, 14 | 100 mm, 10 | 58 mm, 14 | 74 mm, 12 |
| Fill | 0.68 | 0.76 | detail fills 0.9 | 0.74 | 0.68 |
| Sky and strength | studio, 0.35 | studio, 0.5 | studio, 0.25 | interior, 0.55 | night, 0.12 |
| Brightness target | 0.80 | 0.62 | 0.66 | 0.74 | 0.42 |
| Exposure cap, stops | 1.0 | 1.3 | 1.5 | 1.0 | 2.9 |

- **Sky**: `bpy` ships small EXR skies under its `datafiles/studiolights/world` folder. Use those of the names above. If they are missing, use a pale grey.
- **A**: low warm sun from the left through a window. Put thin black bars between the sun and the object, hidden from the camera, so soft window shadows fall across the scene. Sun angle 1.6 degrees. Add a weak, large, cool fill light from the right.
- **B**: each part lies in its print orientation, side by side, 14 mm apart. The mat has thin lines every 10 mm and stronger ones every 50 mm, slightly worn. Warm key from the back left, soft cool fill from the right.
- **C**: warm, narrow key from the front left, wide cool light from the right. The camera aims at `at` and frames `size` millimetres.
- **D**: large soft window light from the left, weak cool fill from the right. The props appear here. Wood needs stretched grain, not round noise.
- **E**: one small warm lamp above right, one tall blue light from the left, almost nothing from the front. The object must still read.

The ground reaches far past the frame, so no edge shows. All surfaces get a light noise in colour and bump: a perfectly even surface looks fake.

## Exposure

Before each picture, render a tiny version with 16 samples, take the 96th percentile of its luminance, and correct the exposure in stops towards the brightness target. Three passes are enough. Then apply the cap, so that a dark object stays dark. Add the `exposure` of the shot last.

## Speed

Adaptive sampling at 0.03, with a minimum of 12 samples. Open Image Denoise. 4 bounces in total, 2 diffuse, no caustics, indirect light clamped at 6. View transform "Khronos PBR Neutral". On two processor cores a final picture should take about four minutes. If yours takes much longer, look for heavy meshes, too many bevel samples (2 are enough) or missing adaptive sampling.

## Done when

- a preview of A and D runs without error and takes about a minute
- the layer lines run across `up`, and their spacing on C matches the layer height
- the object rests on the ground, neither floating nor sunk into it
- nothing on the board is burnt out or lost in the dark
