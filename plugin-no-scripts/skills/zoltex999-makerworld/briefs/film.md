# Brief: the film tool

Write a tool that draws a 19 second film of the object: 570 frames at 30 per second, in 4:3 (1920 x 1440) and in 3:4 (1440 x 1920), plus a cover for each. Save it in `tools/` inside the work folder. Read this whole brief before writing.

The look is a flat graphic poster with a real 3D object in it: full areas of one colour, huge type, a clean object with soft shadows. It is not a photoreal scene, so do not use Cycles here: 1140 frames would take days.

## How it is used

- **sheet**: given a format and a list of frames, draws them small on one contact sheet, called `board-film-4x3` or `board-film-3x4`, in `out/`
- **cover**: draws the last frame as a PNG in `out/`, called `<slug>-cover-<format>`
- **film**: draws all frames in pieces, one process per processor core, encodes each piece to its own file, joins them without encoding again, and adds the music if there is one

Any frame can be drawn alone, from its number. Nothing depends on the frame before it. That is what makes sheets and parallel work possible.

## Drawing the object

Write a small triangle renderer in C, compiled as a shared library and called from Python. In plain Python it would be far too slow.

- Scale the assembled object so that the sphere around it has a radius of 62 units, centred on zero.
- Split long triangles until no side is over 1.6 units, then bake ambient occlusion once per corner, with 128 rays up to 60 units long and a tree to find hits fast. Keep the result on disk. Bake it twice: once assembled, once with each part alone, and blend between the two when the object comes apart.
- Perspective camera, depth buffer, 2 x 2 supersampling.
- One key light from the upper left that follows the camera, with a 1536 pixel shadow map and 12 soft samples. A gentle rim light from the right. A faint highlight, since plastic is satin. Most of the light comes from the occlusion term, brighter on faces that look up.
- Colours: sRGB to linear at 0.82 strength, back to sRGB at the end, with a light roll-off near white.
- A cutting height: everything above it is not drawn, and the inside faces that become visible take the flat accent colour. This is the printing scene.
- Motion blur: when the object moves more than about 5 pixels in a frame, average up to 12 positions over half a frame.
- On the last scene, a soft shadow on the ground that shrinks and darkens as the object lands.

## Type

Draw the letters with cairo from the outlines of the font files, read with fontTools. Each letter can then move alone. Letters rise from behind a hidden line, one after the other, about 1.3 frames apart, over 16 frames, and slow down sharply at the end. They leave upwards, faster. Margins: 110 pixels in 4:3, 100 in 3:4. Size each line so the longest one fits between the margins.

## The film, frame by frame

15 frames make half a second, one beat at 120 BPM. Every cut and every hit falls on this grid.

| Frames | Background | What happens |
|---|---|---|
| 0 to 60 | background | the `kicker` word arrives, letter by letter. At 30 the dot of its "i" takes the accent colour with a small pop. From 41 the dot grows until it fills the screen. If the word has no "i", add a full stop and use that |
| 60 to 120 | accent, ink, background, ink | four close-ups of 15 frames each. The camera swings about 26 degrees, fast then slow, alternating direction |
| 120 to 204 | background | the object spins in from a turn and a half, tilted by 26 degrees, large, and settles by 166. The `title` arrives at 128 and leaves at 206 |
| 204 to 300 | background | the camera moves round by about 30 degrees and pulls back. At 212 the parts spring apart along `explode`. The first claim is up from 215 to 250. The parts snap back one after the other between 240 and 255, each with a small shake, the hits of the music. The second claim arrives at 257 |
| 300 to 390 | ink | the parts lie as on the print bed and grow layer by layer from 303 to 360, through the cutting height. The two `facts` count up from zero beside them and stop at 360 |
| 390 to 450 | accent | the `tagline`, one line every 7.5 frames, as large as it fits. The letters of the last line land crooked, then straighten with a spring at 419. At 440 the background colour rises from the bottom and covers all |
| 450 to 570 | background | the object falls in, turning, and hits the ground at 465 with two small bounces. The `title` arrives at 464, the `footer` at 484 and 490. The object keeps turning very slowly. The last frame is the cover |

The object never touches the text. Fit the camera to the free space of each format, with all the angles that the scene goes through.

## Movement

Fast starts and long soft ends, such as 1 - (1 - x)^4. Springs for things that snap. Never linear, except the slow drift. Something always moves a little, even in the last seconds.

## Encoding

H.264, quality 17, yuv420p, BT.709 colours marked as such, same settings for every piece. Write each piece under a temporary name and rename it once it is complete. Music at -15 LUFS with a true peak of -1.5 dB, AAC 192 kb/s, 48 kHz, faded out over the last 0.8 seconds.

## Done when

- the sheets of both formats show every scene, with no text cut and nothing covering the object
- the finished films last exactly 19 seconds and 570 frames
- both films take about ten minutes on two processor cores. If yours takes hours, the renderer is not in C, or the occlusion is baked again for every piece
