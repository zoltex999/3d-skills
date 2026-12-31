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

## Script files

Save each block under the path in its heading, unchanged. They depend on each other.

### scripts/setup.sh

````bash
#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
stop(){ echo "$1"; exit 1; }
command -v python3 >/dev/null || stop "NO_PYTHON: install Python 3.13."
python3 -c "import sys;sys.exit(sys.version_info<(3,11))" || stop "OLD_PYTHON: these skills need Python 3.13. Create a virtual environment with it (python3.13 -m venv ~/.venvs/3d), activate it, then run this again."
PIP="python3 -m pip install -q"
[ "$(python3 -c "import sys;print(sys.prefix!=sys.base_prefix)")" = True ] || { python3 -m pip install --help 2>/dev/null | grep -q break-system-packages && PIP="$PIP --break-system-packages"; }
for t in npm tar ffmpeg cc; do command -v $t >/dev/null || MISSING="$MISSING $t"; done
[ -z "$MISSING" ] || stop "MISSING:$MISSING. Install them first. On a Mac, cc comes with: xcode-select --install"
$PIP numpy opencv-python-headless cairocffi fonttools brotli pillow trimesh manifold3d networkx lxml scipy build123d
python3 -c "import cairocffi" 2>/dev/null || stop "NO_CAIRO: install the cairo library. Mac: brew install cairo. Debian or Ubuntu: sudo apt install libcairo2."
python3 -c "import bpy" 2>/dev/null || $PIP bpy || stop "NO_BPY: no Blender module for this Python or this computer. It needs Python 3.13 on Windows, Linux x86_64 or a Mac with Apple Silicon and macOS 13 or later."
python3 -c "import bpy" || stop "BPY_BROKEN: Blender is installed but does not start. On Linux, a system library is usually missing: the line above names it."
cc -O3 -march=native -ffast-math -shared -fPIC raster.c -o raster.so -lm 2>/dev/null || cc -O3 -ffast-math -shared -fPIC raster.c -o raster.so -lm
font(){ [ -f "$2.ttf" ] && return; t=$(mktemp -d); (cd "$t" && npm pack -s "@fontsource/$1" >/dev/null && tar xzf ./*.tgz); python3 -c "import sys;from fontTools.ttLib import TTFont;f=TTFont(sys.argv[1]);f.flavor=None;f.save(sys.argv[2])" "$t/package/files/$1-latin-$3-normal.woff2" "$2.ttf"; }
font "${DISPLAY_FONT:-dela-gothic-one}" display "${DISPLAY_WEIGHT:-400}"
font "${TEXT_FONT:-archivo}" text "${TEXT_WEIGHT:-600}"
echo READY
````

### scripts/common.py

````python
import json,os,math,numpy as np,trimesh
HERE=os.path.dirname(os.path.abspath(__file__))
def project(path="project.json"):
    p=json.load(open(path));p["root"]=os.path.dirname(os.path.abspath(path));return p
def mesh(root,f):
    m=trimesh.load(os.path.join(root,f),force="mesh");m.merge_vertices(merge_tex=True,merge_norm=True);return m
def placed(q,m):
    if not("turn" in q or "move" in q):return q,m
    c=m.bounds.mean(0);R=trimesh.transformations.euler_matrix(*[math.radians(a) for a in q.get("turn",[0,0,0])],"sxyz");m=m.copy();m.apply_translation(-c);m.apply_transform(R);m.apply_translation(c+np.array(q.get("move",[0,0,0]),float))
    return dict(q,up=(R[:3,:3]@np.array(q.get("up",[0,0,1]),float)).tolist()),m
def parts(p):return [placed(q,mesh(p["root"],q["file"])) for q in p["parts"]]
def lin(h,k=1.):return [k*(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92) for c in(int(h[i:i+2],16) for i in(1,3,5))]
def to_bed(q,m):
    m=m.copy();m.apply_transform(trimesh.geometry.align_vectors(q.get("up",[0,0,1]),[0,0,1]));m.apply_translation([0,0,-m.bounds[0][2]]);return m
def pack(ms,bed,gap=6):
    todo=sorted(range(len(ms)),key=lambda i:-np.ptp(ms[i].bounds[:,1]));pos=[None]*len(ms);x=y=row=plate=0
    for i in todo:
        w,d=np.ptp(ms[i].bounds[:,0]),np.ptp(ms[i].bounds[:,1])
        if x and x+w>bed[0]:x=0;y+=row+gap;row=0
        if y and y+d>bed[1]:plate+=1;x=y=row=0
        pos[i]=(plate,x-ms[i].bounds[0][0],y-ms[i].bounds[0][1]);x+=w+gap;row=max(row,d)
    out=[]
    for m,(k,a,b) in zip(ms,pos):m=m.copy();m.apply_translation([a,b,0]);out.append((k,m))
    return out
````

### scripts/check.py

````python
import sys,os,itertools,numpy as np,trimesh,manifold3d as mf
from common import *
P=project(sys.argv[1] if len(sys.argv)>1 else "project.json");L=parts(P);bed=P.get("bed",[256,256,256]);bad=0;O=os.path.join(P["root"],"out/print");os.makedirs(O,exist_ok=True)
def say(ok,t):
    global bad;bad+=not ok;print("ok  " if ok else "FAIL",t)
def thick(m,n=700):
    pt,fi=trimesh.sample.sample_surface(m,n,seed=1);d=-m.face_normals[fi];o=pt+d*1e-3;T=m.triangles;e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];r=np.full(n,np.inf)
    for i in range(n):
        p=np.cross(d[i],e2);D=(e1*p).sum(1);D[abs(D)<1e-12]=np.inf;s=o[i]-T[:,0];u=(s*p).sum(1)/D;q=np.cross(s,e1);v=(q@d[i])/D;t=(e2*q).sum(1)/D;h=(u>=0)&(v>=0)&(u+v<=1)&(t>1e-3)
        if h.any():r[i]=t[h].min()
    return np.percentile(r,2)
beds=[]
for q,m in L:
    n=q["name"];say(m.is_watertight and m.is_winding_consistent and m.volume>0,f"{n}: closed mesh, {m.volume/1000:.1f} cm3");say(m.body_count==1,f"{n}: {m.body_count} body")
    b=to_bed(q,m);beds.append(b);e=b.extents;say(all(e[i]<=bed[i] for i in range(3)),f"{n}: {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm on the bed")
    N=b.face_normals;z=b.triangles[...,2].max(1);A=b.area_faces;foot=A[(z<.05)&(N[:,2]<-.99)].sum();over=A[(N[:,2]<-.72)&(z>.05)].sum()
    say(foot>=max(30,.02*e[0]*e[1]),f"{n}: {foot:.0f} mm2 touching the bed");print("info",f"{n}: {over:.0f} mm2 steeper than 45 degrees (bridge it, chamfer it, or turn the part)")
    t=thick(m);say(t>=.8,f"{n}: thinnest wall about {t:.2f} mm")
    b.export(f"{O}/{n}.stl")
man=[mf.Manifold(mf.Mesh64(np.asarray(m.vertices,np.float64),np.asarray(m.faces,np.uint64))) for _,m in L]
for i,j in itertools.combinations(range(len(L)),2):
    v=(man[i]^man[j]).volume();say(v<.5,f"{L[i][0]['name']} / {L[j][0]['name']}: overlap {v:.2f} mm3")
pk=pack(beds,bed);k=max(a for a,_ in pk)+1
for i in range(k):
    s=trimesh.Scene()
    for (q,_),(a,m) in zip(L,pk):
        if a==i:s.add_geometry(m,node_name=q["name"],geom_name=q["name"])
    s.export(f"{O}/{P['slug']}-plate-{i+1}.3mf")
s=trimesh.Scene()
for q,m in L:
    m=m.copy();m.visual=trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(baseColorFactor=lin(q["color"])+[1.],roughnessFactor=.55,metallicFactor=0.));m.apply_scale(.001);m.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2,[1,0,0]));s.add_geometry(m,geom_name=q["name"])
s.export(f"{P['root']}/out/{P['slug']}.glb")
a=trimesh.util.concatenate([m for _,m in L]).extents;print("info",f"assembled {a[0]:.0f} x {a[1]:.0f} x {a[2]:.0f} mm, {k} plate(s)");print("PASS" if not bad else f"{bad} PROBLEM(S)");sys.exit(bad>0)
````

### scripts/render.py

````python
import sys,os,math,time,glob,bpy,mathutils as mu,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
ar=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:];shots=ar[0];prev="preview" in ar;W,H,SPP=(560,420,24) if prev else (1600,1200,56);TALL="tall" in ar;W,H=(H,W) if TALL else (W,H)
P=project();OUT=os.path.join(P["root"],"out");TMP=OUT+"/tmp";os.makedirs(TMP,exist_ok=True);K=.1;V=mu.Vector
L=parts(P);ASM=np.concatenate([m.vertices for _,m in L]);C0=(ASM.min(0)+ASM.max(0))/2;C0[2]=ASM[:,2].min();RAD=np.linalg.norm(ASM-(ASM.min(0)+ASM.max(0))/2,axis=1).max();S=RAD/60
sr=lambda h:lin(h)+[1]
class N:
    def __init__(s,n):s.m=bpy.data.materials.new(n);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes["Principled BSDF"]
    def n(s,t,**k):
        q=s.t.nodes.new("ShaderNode"+t)
        for a,v in k.items():setattr(q,a,v)
        return q
    def l(s,a,b):s.t.links.new(a,b)
    def math(s,op,a,b=None):
        q=s.n("Math",operation=op)
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:s.l(v,q.inputs[i])
        return q.outputs[0]
    def noise(s,sc,det,vec,dist=0):q=s.n("TexNoise");q.inputs["Scale"].default_value=sc;q.inputs["Detail"].default_value=det;q.inputs["Distortion"].default_value=dist;s.l(vec,q.inputs["Vector"]);return q.outputs[0]
    def bump(s,h,st,d,nr=None):
        u=s.n("Bump");u.inputs["Strength"].default_value=st;u.inputs["Distance"].default_value=d;s.l(h,u.inputs["Height"])
        if nr:s.l(nr,u.inputs["Normal"])
        s.l(u.outputs[0],s.b.inputs["Normal"])
    def ramp(s,f,a,b,p0=.3,p1=.7):r=s.n("ValToRGB");e=r.color_ramp.elements;e[0].position=p0;e[0].color=a;e[1].position=p1;e[1].color=b;s.l(f,r.inputs[0]);s.l(r.outputs[0],s.b.inputs["Base Color"])
    def bevel(s,r):v=s.n("Bevel");v.samples=2;v.inputs["Radius"].default_value=r*K;return v.outputs[0]
def plain(n,col,rough=.5,metal=0.,bev=.4):q=N(n);q.b.inputs["Base Color"].default_value=sr(col);q.b.inputs["Roughness"].default_value=rough;q.b.inputs["Metallic"].default_value=metal;q.l(q.bevel(bev),q.b.inputs["Normal"]);return q.m
def printed(n,col,lay,up,glow=False):
    q=N(n);b=q.b;b.inputs["Base Color"].default_value=sr(col);c=q.n("TexCoord").outputs["Object"];up=V(up).normalized();sd=V((up.y+up.z,up.z-up.x,-up.x-up.y))
    if sd.length<.1:sd=V((1,0,0)).cross(up)
    def dot(a,v):d=q.n("VectorMath",operation="DOT_PRODUCT");q.l(a,d.inputs[0]);d.inputs[1].default_value=v;return d.outputs["Value"]
    g=q.n("NewGeometry");vt=q.n("VectorTransform",vector_type="NORMAL",convert_from="WORLD",convert_to="OBJECT");q.l(g.outputs["True Normal"],vt.inputs[0]);flat=q.math("GREATER_THAN",q.math("ABSOLUTE",dot(vt.outputs[0],up)),.93);no=q.noise(.7,2,c);w=q.math("MULTIPLY",no,.012);y=dot(c,up)
    lh=q.math("ABSOLUTE",q.math("SINE",q.math("MULTIPLY",q.math("ADD",y,w),math.pi/(lay*K))));wn=q.n("TexWhiteNoise",noise_dimensions="1D");q.l(q.math("FLOOR",q.math("DIVIDE",y,lay*K)),wn.inputs["W"]);lh=q.math("ADD",q.math("MULTIPLY",lh,.8),q.math("MULTIPLY",wn.outputs[0],.55))
    dh=q.math("ABSOLUTE",q.math("SINE",q.math("MULTIPLY",q.math("ADD",dot(c,sd.normalized()),q.math("MULTIPLY",w,.4)),math.pi/(.42*K))));dh=q.math("MULTIPLY",q.math("POWER",dh,.5),.45);q.bump(q.math("ADD",q.math("MULTIPLY",dh,flat),q.math("MULTIPLY",lh,q.math("SUBTRACT",1.,flat))),.9,.17*K*lay/.2,q.bevel(.28));q.l(q.math("ADD",.4,q.math("MULTIPLY",no,.14)),b.inputs["Roughness"]);return q.m
def wood(a="#C79C6C",b="#7E5632"):
    q=N("wood");c=q.n("TexCoord").outputs["Object"]
    def mp(s):m=q.n("Mapping");m.inputs["Scale"].default_value=s;m.inputs["Rotation"].default_value[2]=.14;q.l(c,m.inputs[0]);return m.outputs[0]
    r=q.math("POWER",q.math("FRACT",q.math("MULTIPLY",q.noise(1.1,5,mp((.035,.55,1)),.9),9.)),1.6);f=q.noise(2.2,7,mp((.5,14,1)));q.ramp(q.math("ADD",q.math("MULTIPLY",r,.36),q.math("MULTIPLY",f,.62)),sr(a),sr(b),.22,.78);q.bump(f,.25,.02);q.l(q.math("ADD",.42,q.math("MULTIPLY",f,.2)),q.b.inputs["Roughness"]);return q.m
def plaster(col,rough=.72,dep=.012,k=.86):q=N("plaster");c=q.n("TexCoord").outputs["Object"];b=sr(col);q.ramp(q.noise(.35,8,c),[v*k for v in b[:3]]+[1],b);q.b.inputs["Roughness"].default_value=rough;q.bump(q.noise(26,6,c),.22,dep);return q.m
def cutmat(a="#23363A",b="#C9D3CF"):
    q=N("mat");c=q.n("TexCoord").outputs["Object"];s=q.n("SeparateXYZ");q.l(c,s.inputs[0]);x,y=s.outputs[0],s.outputs[1];n=q.noise(45,4,c);ln=lambda v,p,w:q.math("LESS_THAN",q.math("PINGPONG",v,p*K/2),w*K/2)
    g=q.math("MAXIMUM",q.math("MULTIPLY",q.math("MAXIMUM",ln(x,10,.22),ln(y,10,.22)),.38),q.math("MULTIPLY",q.math("MAXIMUM",ln(x,50,.55),ln(y,50,.55)),.8));g=q.math("MULTIPLY",g,q.math("ADD",.55,q.math("MULTIPLY",n,.7)));q.ramp(g,sr(a),sr(b),0,1);q.b.inputs["Roughness"].default_value=.62;q.bump(n,.35,.012);return q.m
def add(m,mat,M=None):
    v=m.vertices.copy()
    if M is not None:v=(np.c_[v,np.ones(len(v))]@M.T)[:,:3]
    me=bpy.data.meshes.new("m");me.from_pydata((np.asarray(m.vertices)*K).tolist(),[],np.asarray(m.faces).tolist());me.materials.append(mat);me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(28));o=bpy.data.objects.new("o",me);bpy.context.scene.collection.objects.link(o)
    if M is not None:T=mu.Matrix(M.tolist());T.translation*=K;o.matrix_world=T
    return v
def plane(mat,z=0,rot=(0,0,0),loc=None,size=6000):bpy.ops.mesh.primitive_plane_add(size=size*K,location=V(loc or (0,0,z))*K,rotation=[math.radians(a) for a in rot]);bpy.context.object.data.materials.append(mat)
def area(loc,at,sx,sy,p,col=(1,1,1)):
    l=bpy.data.lights.new("a","AREA");l.shape="RECTANGLE";l.size=sx*S*K;l.size_y=sy*S*K;l.energy=p*30*S*S;l.color=col;o=bpy.data.objects.new("a",l);bpy.context.scene.collection.objects.link(o);o.location=V(loc)*S*K;o.rotation_euler=(V(at)-V(loc)).to_track_quat("-Z","Y").to_euler()
def sun(d,e,ang,col,window=True):
    l=bpy.data.lights.new("s","SUN");l.energy=e;l.angle=math.radians(ang);l.color=col;o=bpy.data.objects.new("s",l);bpy.context.scene.collection.objects.link(o);d=V(d).normalized();q=d.to_track_quat("Z","Y");o.rotation_euler=q.to_euler()
    if window:
        m=plain("black","#000000",1)
        for x,z,w,h in [(x,0,2.2,60) for x in(-15,-1,13)]+[(0,z,60,1.6) for z in(-14,2,18)]+[(0,60,200,60),(0,-52,200,60),(-60,0,86,200),(58,0,86,200)]:
            bpy.ops.mesh.primitive_plane_add(size=1);p=bpy.context.object;p.data.materials.append(m);p.scale=(w*S,h*S,1);p.rotation_euler=q.to_euler();p.location=(d*75+q@V((x+3,z+2,0)))*S;p.visible_camera=p.visible_glossy=p.visible_diffuse=p.visible_transmission=False
def world(name,st,rot):
    w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;b=t.nodes["Background"];f=glob.glob(os.path.join(bpy.utils.resource_path("LOCAL"),"datafiles/studiolights/world",name+".exr"));b.inputs[1].default_value=st
    if not f:b.inputs[0].default_value=(.8,.85,.9,1);return
    e=t.nodes.new("ShaderNodeTexEnvironment");e.image=bpy.data.images.load(f[0]);m=t.nodes.new("ShaderNodeMapping");m.inputs["Rotation"].default_value[2]=math.radians(rot);c=t.nodes.new("ShaderNodeTexCoord");t.links.new(c.outputs["Generated"],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0])
def camera(pts,az,el,lens,fill,fstop,focus=None,yc=.5):
    a,e=math.radians(az),math.radians(el);d=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]);X=np.array([math.cos(a),-math.sin(a),0]);U=np.cross(X,d);at=(pts.min(0)+pts.max(0))/2;dist=8*RAD;tw=18/lens;th=tw*H/W
    for _ in range(40):
        q=pts-(at-d*dist);z=q@d;x=q@X/z;y=q@U/z;at=at+X*(x.max()+x.min())/2*dist+U*(y.max()+y.min())/2*dist;dist*=max((x.max()-x.min())/2/tw,(y.max()-y.min())/2/th)/fill
    at=at-U*(1-2*yc)*th*dist;loc=at-d*dist;c=bpy.data.cameras.new("c");o=bpy.data.objects.new("c",c);sc=bpy.context.scene;sc.collection.objects.link(o);sc.camera=o;o.location=V(loc)*K;o.matrix_world=mu.Matrix.Translation(V(loc)*K)@mu.Matrix([X,U,-d]).transposed().to_4x4();c.lens=lens;c.sensor_width=36;c.sensor_fit="HORIZONTAL";c.clip_end=1e5;c.clip_start=.1
    f=np.array(focus) if focus is not None else pts[(pts@d).argmin()]*.35+at*.65;c.dof.use_dof=True;c.dof.focus_distance=float((f-loc)@d)*K;c.dof.aperture_fstop=fstop*K/3.4*60/max(60,RAD);c.dof.aperture_blades=7
def assembled(rot=0,props=False):
    t=trimesh.transformations;M=t.rotation_matrix(math.radians(rot),[0,0,1])@t.translation_matrix(-C0);v=[add(m,printed(q["name"],q["color"],q.get("layer",.2),q.get("up",[0,0,1])),M) for q,m in L]
    if props:v+=[add(mesh(P["root"],q["file"]),plain("p",q["color"],q.get("rough",.5),q.get("metal",0)),M) for q in P.get("props",[])]
    return np.concatenate(v),M
def base(s):return P.get("shots",{}).get(s,{}).get("from",s)
def scene(s):
    o=P.get("shots",{}).get(s,{});g=lambda k,d:o.get(k,d);s=base(s)
    if s=="A":
        v,_=assembled();plane(plaster(g("floor","#E3DACB")));world("studio",.35,40);sun((-1,-.35,.95),4,1.6,(1,.95,.88));area((260,-260,230),(0,0,0),260,200,16,(.85,.92,1));camera(v,g("az",28),g("el",20),g("lens",82),g("fill",.68),16,yc=.52);return .80
    if s=="B":
        bs=[to_bed(q,m) for q,m in L];side=max(math.sqrt(sum(np.prod(b.extents[:2]) for b in bs)*1.9),max(max(b.extents[:2]) for b in bs));pk=pack(bs,[side,1e9],14);c=trimesh.util.concatenate([m for _,m in pk]);c0=(c.bounds[0]+c.bounds[1])/2;v=[]
        for (q,_),(_,m) in zip(L,pk):m=m.copy();m.apply_translation([-c0[0],-c0[1],.02]);v.append(add(m,printed(q["name"],q["color"],q.get("layer",.2),[0,0,1])))
        plane(cutmat(g("floor","#23363A")));world("studio",.5,120);area((-240,210,260),(0,0,0),120,120,120,(1,.95,.88));area((250,-150,260),(0,0,0),260,200,18,(.86,.93,1));camera(np.concatenate(v),g("az",9),g("el",74),g("lens",66),g("fill",.76),14);return .62
    if s=="C":
        v,M=assembled();at=g("at",None);p=(M@np.r_[at,1])[:3] if at else v[(v@np.array([-1,-.7,.8])).argmax()]*.9;r=g("size",RAD*.55)/2;box=p+np.array([[a,b,c] for a in(-r,r) for b in(-r,r) for c in(-r,r)])*.6;plane(plaster(g("floor","#2A2D31"),.55));world("studio",.25,200);area((-190,-210,210),(-20,-10,0),60,90,95,(1,.94,.86));area((240,120,160),(0,0,0),180,180,34,(.84,.92,1));camera(box,g("az",42),g("el",22),g("lens",100),.9,10,p);return .66
    if s=="D":
        v,_=assembled(g("rot",0),True);plane(wood(*g("wood",["#C79C6C","#7E5632"])));plane(plaster(g("wall","#CFC9BE")),rot=(90,0,-4),loc=(0,v[:,1].max()+RAD*1.1,0));world("interior",.55,g("sky",60));area((-300,-120,260),(0,0,30),120,190,110,(1,.95,.88));area((280,-200,160),(0,0,30),200,240,16,(.85,.92,1));camera(v,g("az",27),g("el",15),g("lens",58),g("fill",.74),14,yc=.53);return .74
    v,_=assembled(g("rot",0),g("props",False));plane(plaster(g("floor","#3B3F45"),.38,.02,.7));plane(plaster(g("wall","#2B3340")),rot=(90,0,6),loc=(0,v[:,1].max()+RAD*1.6,0));world("night",.12,0);area((170,60,250),(0,0,0),34,34,75,(1,.72,.42));area((-300,-40,120),(0,0,20),40,240,34,(.45,.62,1));area((-60,-300,140),(0,0,20),200,120,5,(.8,.88,1));camera(v,g("az",-31),g("el",14),g("lens",74),g("fill",.68),12,yc=.54);return .42
def luma(f):i=bpy.data.images.load(f);a=np.array(i.pixels[:]).reshape(-1,4);bpy.data.images.remove(i);return np.percentile(a[:,:3]@np.array([.21,.72,.07]),96)
for s in shots:
    t=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;goal=scene(s);sc.render.engine="CYCLES";y=sc.cycles;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.adaptive_min_samples=12;y.use_denoising=True;y.denoiser="OPENIMAGEDENOISE";y.max_bounces=4;y.diffuse_bounces=2;y.caustics_refractive=y.caustics_reflective=False;y.sample_clamp_indirect=6;r=sc.render;r.image_settings.file_format="PNG";sc.view_settings.view_transform="Khronos PBR Neutral";ev=0.;y.samples=16;r.resolution_x,r.resolution_y=(200,150) if W>H else (150,200);r.filepath=f"{TMP}/ev{s}.png"
    for _ in range(3):
        sc.view_settings.exposure=ev;bpy.ops.render.render(write_still=True);x=max(luma(r.filepath),.02);ev+=max(-2.,min(2.,2.2*math.log2(goal/x)))
    ev=min(ev,dict(A=1.,B=1.3,C=1.5,D=1.,E=2.9)[base(s)]);sc.view_settings.exposure=ev+P.get("shots",{}).get(s,{}).get("exposure",0);y.samples=SPP;r.resolution_x,r.resolution_y=W,H;r.filepath=f"{TMP}/shot-{s}.png" if prev else f"{OUT}/{P['slug']}-render-{ord(s)-64}{'-tall' if TALL else ''}.png";bpy.ops.render.render(write_still=True);print("shot",s,f"ev {ev:.2f}, {time.time()-t:.0f} s",flush=True)
if prev:
    import cv2
    I=[cv2.imread(f"{TMP}/shot-{s}.png") for s in shots]
    while len(I)%3:I.append(I[0]*0+255)
    cv2.imwrite(f"{OUT}/board-renders.png",np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
````

### scripts/film.py

````python
import sys,os,re,math,subprocess,ctypes as C,numpy as np,cv2,cairocffi as cairo
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from common import *
cv2.setNumThreads(1)
P_=project();F_=P_["film"];OUT=os.path.join(P_["root"],"out");TMP=os.path.join(OUT,"tmp");os.makedirs(TMP,exist_ok=True)
FM=sys.argv[1];LS=FM=="4x3";K=float(sys.argv[4]) if len(sys.argv)>4 else .75
BW,BH=(1920,1440) if LS else (1440,1920);W,H=int(BW*K),int(BH*K);MG=110 if LS else 100;N=570
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));rgb=lambda c:[q/255 for q in c];PX=lambda a,b:a if LS else b
BG,AC,INK=[hx(F_["colors"][k]) for k in("background","accent","ink")]
lib=C.CDLL(os.path.join(HERE,"raster.so"));fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));f32=lambda x:np.ascontiguousarray(x,np.float32)
class Cam(C.Structure):
    _fields_=[(n,C.c_float*3) for n in("eye","F","X","U")]+[("h",C.c_float)]+[(n,C.c_float*3) for n in("L","Lx","Ly","R")]+[("clip",C.c_float),("smr",C.c_float),("ink",C.c_float*3)]
def tess(P,K,m):
    out=[];ok=[]
    while len(P):
        e=np.stack([np.linalg.norm(P[:,(i+1)%3]-P[:,i],axis=1) for i in range(3)],1);i=e.argmax(1);s=e.max(1)>m
        out.append(P[~s]);ok.append(K[~s]);P=P[s];K=K[s];i=i[s];r=np.arange(len(P));a,b,c=P[r,i],P[r,(i+1)%3],P[r,(i+2)%3];h=(a+b)/2
        P=np.concatenate([np.stack([a,h,c],1),np.stack([h,b,c],1)]);K=np.r_[K,K]
    return np.concatenate(out),np.concatenate(ok)
def bake(occ,P,N,k=128):
    occ=f32(occ);cen=P.mean(1,keepdims=True);Q=f32((P+(cen-P)*.03).reshape(-1,3));M=f32(np.repeat(N,3,0));o=np.zeros(len(Q),np.float32);lib.bake(fp(occ),len(occ),fp(Q),fp(M),len(Q),k,fp(o));return o.reshape(-1,3)
def model(name,ms):
    key=abs(hash(tuple(round(float(m.volume),3) for m in ms)+tuple(ms[0].bounds.ravel().round(3))))%10**9;fn=f"{TMP}/{name}-{key}.npz"
    if os.path.exists(fn):return dict(np.load(fn))
    P=np.concatenate([m.triangles for m in ms]).astype(float);K_=np.concatenate([np.full(len(m.faces),i) for i,m in enumerate(ms)])
    c=(P.reshape(-1,3).min(0)+P.reshape(-1,3).max(0))/2;s=62/np.linalg.norm(P.reshape(-1,3)-c,axis=1).max();P=(P-c)*s
    ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1);g=ar>1e-7;P=P[g];K_=K_[g];T,k=tess(P,K_,1.6);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1);g=l>1e-9;T,k,n=T[g],k[g],n[g]/l[g][:,None]
    A1=bake(P,T,n);A0=np.zeros_like(A1)
    for q in range(len(ms)):A0[k==q]=bake(P[K_==q],T[k==q],n[k==q])
    v=T.reshape(-1,3);D=np.random.default_rng(1).normal(size=(500,3));hull=np.unique(v[(D@v.T).argmax(1)],axis=0)
    d=dict(P=f32(T),N=f32(n),K=k,A1=f32(A1),A0=f32(A0),c=c,s=s,raw=f32(P),hull=hull);tmp=f"{fn[:-4]}.{os.getpid()}.npz";np.savez(tmp,**d);os.replace(tmp,fn);return d
L=parts(P_);n_=len(L);M=model("asm",[m for _,m in L]);bed=P_.get("bed",[256,256,256]);side=math.sqrt(sum(np.prod(to_bed(q,m).extents[:2]) for q,m in L)*1.5);side=max([side]+[max(to_bed(q,m).extents[:2]) for q,m in L])
Q=model("bed",[m for _,m in pack([to_bed(q,m) for q,m in L],[side,1e9])])
for m in(M,Q):m["C"]=f32(np.array([lin(q["color"],.82) for q,_ in L])[m["K"]])
EX=np.array([q.get("explode",[0,0,0]) for q,_ in L],float)*M["s"];ZM=M["raw"][...,2].min();ZQ=Q["raw"][...,2]
c01=lambda x:min(1,max(0,x));eo=lambda x,p=4:1-(1-c01(x))**p;ei=lambda x,p=3:c01(x)**p
def io(x):x=c01(x);return 4*x**3 if x<.5 else 1-(2-2*x)**3/2
def spr(t,w=.55,d=.16):return 1 if t>60 else (0 if t<=0 else 1-math.exp(-d*t)*math.cos(w*t))
nz=lambda a:np.asarray(a,float)/np.linalg.norm(a)
def cam(az,el,at=(0,0,0),half=80,dist=299,roll=0,clip=1e9,smr=95):
    a,e=math.radians(az),math.radians(el);d=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]);eye=np.array(at,float)-d*dist
    X=nz(np.cross(d,[0,0,1]));U=np.cross(X,d);r=math.radians(roll);X,U=X*math.cos(r)+U*math.sin(r),U*math.cos(r)-X*math.sin(r)
    b=math.radians(az-18);ro=lambda v:np.array([v[0]*math.cos(b)+v[1]*math.sin(b),v[1]*math.cos(b)-v[0]*math.sin(b),v[2]]);Lt=nz(ro([-.45,-.62,.95]));Lx=nz(np.cross(Lt,[0,0,1]));c=Cam()
    g=dict(eye=eye,F=d,X=X,U=U,L=Lt,Lx=Lx,Ly=np.cross(Lx,Lt),R=nz(ro([.9,.25,.25])))
    for n,q in g.items():setattr(c,n,(C.c_float*3)(*q))
    c.h=half*H/W/dist;c.clip=clip;c.smr=smr;c.ink=(C.c_float*3)(*rgb(AC));return c,dict(g,h=c.h)
def proj(c,P):
    q=np.asarray(P,float)-c["eye"];d=q@c["F"];s=H/(2*c["h"]);return np.stack([W/2+q@c["X"]/d*s,H/2-q@c["U"]/d*s],-1)
def fit(hull,az,el,y0,y1,w,sweep=(0,),dist=299):
    lo=np.array([1e9]*2);hi=-lo
    for a in sweep:
        g=cam(az+a,el,dist=dist)[1];q=hull-g["eye"];d=q@g["F"];p=np.stack([q@g["X"]/d,q@g["U"]/d],1);lo=np.minimum(lo,p.min(0));hi=np.maximum(hi,p.max(0))
    h=max(max(-lo[0],hi[0])/(w*W/H),(hi[1]-lo[1])/2/((y1-y0)/2)/2);s=(hi[1]+lo[1])/2-h*(1-(y0+y1));return dict(at=(0,0,s*dist/math.cos(math.radians(el))),half=h*dist*W/H,dist=dist)
def split(hull):return np.concatenate([hull+e for e in np.vstack([EX,[0,0,0]])]) if EX.any() else hull
el0=F_.get("elevation",16);az0=F_.get("azimuth",24);SW=(-20,-10,0,10,20)
R1=fit(M["hull"],az0,el0,*PX((.27,.95),(.30,.86)),PX(.84,.86),SW);R2=fit(split(M["hull"]),az0+30,el0+8,*PX((.31,.96),(.24,.90)),.88,(-16,0,16));R3=fit(M["hull"],az0,el0,*PX((.27,.87),(.30,.84)),PX(.84,.86),(-8,0,8));R4=fit(Q["hull"],22,33,*PX((.33,.95),(.27,.92)),.86,(-6,8,20),360)
def closeups():
    if F_.get("closeups"):return [(tuple((np.array(q["at"])-M["c"])*M["s"]),q["az"],q["el"],q.get("size",70)*M["s"]/2) for q in F_["closeups"]]
    o=[]
    for d,az,el in(((-1,-.6,.7),50,20),((1,-.6,-.6),-46,16),((.7,-.8,.9),-10,52),((-1,.2,-.8),70,9)):
        v=M["hull"][(M["hull"]@np.array(d)).argmax()];o.append((tuple(v*.82),az,el,25))
    return o
CU=closeups()
def pose(f):
    Z=np.zeros((n_,3))
    if 60<=f<120:
        i=int((f-60)//15);u=eo((f-60-15*i)/15,2.2);at,az,el,h=CU[i%len(CU)];s=1 if i%2 else -1;return M,dict(az=az+s*(13-26*u),el=el+3*u,at=at,half=h*PX(1,.78),dist=190),Z,None
    if 120<=f<300:
        t=f-120;s=eo(t/46,5);m=io((f-204)/30);r=io((f-243)/26);az=az0-6+t*.13-560*(1-s)+34*m-46*r;g={k:(np.array(R1[k])*(1-m)+np.array(R2[k])*m) for k in("at","half","dist")};snap=[240+15*j/max(1,n_-2) if n_>2 else 247 for j in range(n_)]
        k=sum(math.exp(-.28*(f-c))*math.sin(1.5*(f-c)) for c in(240,255) if f>=c and n_>1);pull=spr(f-212,.32,.17);j=np.array([0 if f<212 else pull if f<c-7 else 1-ei((f-c+7)/7,2.6) for c in snap])
        return M,dict(az=az,el=el0+30*(1-s)+8*m-4*r+k,at=g["at"]+np.array([0,0,k*.8]),half=float(g["half"])*(1+3*(1-s))+k,dist=299,roll=-26*(1-s)+k*.7),EX*j[:,None],None
    if 300<=f<390:
        t=f-300;lo,hi=ZQ.min(),ZQ.max();return Q,dict(R4,az=16+t*.2+16*(1-eo(t/22,3)),el=34-t*.05,clip=lo+(hi-lo)*(.01+1.01*c01((t-3)/57)**1.15),smr=95),Z,None
    if f>=440:
        t=f-450
        if t<15:lift=190*(1-ei((t+10)/25,2))
        else:q=t-15;lift=52*(q/11)*(1-q/11) if q<11 else 12*((q-11)/6)*(1-(q-11)/6) if q<17 else 0
        az=az0-235*(1-eo((t+10)/52,3))-6*(1-io((t-30)/88));a=R3["at"];return M,dict(R3,az=az,el=el0,at=(0,0,a[2]-lift)),Z,ZM-.05-lift
def shot(m,c,off,acc,wt):
    P=m["P"];A=m["A1"]
    if off.any():P=f32(P+off[m["K"]][:,None,:]);t=min(1,np.linalg.norm(off,axis=1).max()/18);A=f32(A+(m["A0"]-A)*t)
    b=np.empty((H*2,W*2,4),np.float32);lib.render(fp(P),fp(m["N"]),fp(m["C"]),fp(A),len(P),C.byref(c),W*2,H*2,fp(b));lib.down(fp(b),W,H,2,fp(acc),C.c_float(wt))
def obj(f):
    p=pose(f)
    if p is None:return None
    m,q,off,gz=p;n=1;p2=pose(f+.48)
    if p2 and m is M:n=int(np.clip(max(np.abs(proj(cam(**q)[1],M["hull"])-proj(cam(**p2[1])[1],M["hull"])).max()/(5*K),np.abs(p2[2]-off).max()),1,12))
    acc=np.zeros((H,W,4),np.float32)
    for i in range(n):g=pose(f+.48*i/n);shot(m,cam(**g[1])[0],g[2],acc,1/n)
    return acc,q,gz
def shadow(q,gz):
    c=cam(**q)[1];L=c["L"];R=M["raw"];P=R-L*((R[...,2:]-gz)/L[2]);S=512;k=S/340;uv=np.round((P[...,:2]*k+S/2)*16).astype(np.int32);hi=np.zeros((S,S),np.uint8);lo=hi.copy()
    for a,l in zip(uv,R[...,2].max(1)<gz+16):
        cv2.fillConvexPoly(hi,a,255,cv2.LINE_AA,4)
        if l:cv2.fillConvexPoly(lo,a,255,cv2.LINE_AA,4)
    d=max(0,ZM-gz);g=(cv2.GaussianBlur(hi,(0,0),(5+d*.15)*k).astype(np.float32)*.13+cv2.GaussianBlur(lo,(0,0),(1.8+d*.2)*k)*.12)*math.exp(-d/55)
    X=np.array([[-1,-1],[1,-1],[1,1],[-1,1]])*90.;return cv2.warpPerspective(g,cv2.getPerspectiveTransform((X*k+S/2).astype(np.float32),proj(c,np.c_[X,np.full(4,gz)]).astype(np.float32)),(W,H))/255
class Font:
    def __init__(s,f):s.t=TTFont(os.path.join(HERE,f));s.gs=s.t.getGlyphSet();s.cm=s.t.getBestCmap();s.u=s.t["head"].unitsPerEm;s.c={};s.hm=s.t["hmtx"];s.cap=max(p[1] for q in s.con("H") for o,a in q for p in a)/s.u
    def w(s,t):return sum(s.hm[s.cm.get(ord(c),".notdef")][0] for c in t)/s.u
    def con(s,ch):
        if ch not in s.c:
            p=DecomposingRecordingPen(s.gs);s.gs[s.cm.get(ord(ch),".notdef")].draw(p);o=[]
            for op,a in p.value:
                if op=="moveTo":o.append([])
                o[-1].append((op,a))
            s.c[ch]=o
        return s.c[ch]
    def draw(s,x,ch,sz,only=None):
        k=sz/s.u;x.save();x.scale(k,-k)
        for i,q in enumerate(s.con(ch)):
            if only is not None and i not in only:continue
            for op,a in q:
                if op=="moveTo":x.move_to(*a[0]);cur=a[0]
                elif op=="lineTo":x.line_to(*a[0]);cur=a[0]
                elif op=="curveTo":x.curve_to(*a[0],*a[1],*a[2]);cur=a[2]
                elif op=="qCurveTo":
                    pts=list(a)
                    for j in range(len(pts)-1):
                        c=pts[j];e=pts[j+1] if j==len(pts)-2 else((c[0]+pts[j+1][0])/2,(c[1]+pts[j+1][1])/2);x.curve_to(cur[0]+2/3*(c[0]-cur[0]),cur[1]+2/3*(c[1]-cur[1]),e[0]+2/3*(c[0]-e[0]),e[1]+2/3*(c[1]-e[1]),*e);cur=e
                else:x.close_path()
        x.restore()
D=Font("display.ttf");A=Font("text.ttf")
def text(x,t,px,base,sz,col,f,t0,t1=None,font=None,stag=1.3,dur=16,rot=None):
    font=font or D;h=sz*1.25;x.save();x.rectangle(-99,base-sz*.95,BW+200,h) if rot is None else x.rectangle(-99,0,BW+200,BH);x.clip()
    for i,ch in enumerate(t):
        if ch==" ":continue
        y=(1-eo((f-t0-i*stag)/dur,5))*h
        if t1 is not None:y-=ei((f-t1-i*.5)/8)*h
        x.save();x.translate(px+font.w(t[:i])*sz,base+y)
        if rot:w=font.w(ch)*sz;x.translate(w/2,-sz*.36);x.rotate(math.radians(rot(i)));x.translate(-w/2,sz*.36)
        font.draw(x,ch,sz);x.set_source_rgb(*rgb(col));x.fill();x.restore()
    x.restore()
TL=[" ".join(F_["title"])] if LS else F_["title"];TS=min((BW-2*MG)/max(D.w(t) for t in TL),PX(260,300))
def title(x,f,t0,t1=None):
    i=0
    for j,t in enumerate(TL):text(x,t,MG,110+D.cap*TS+j*TS*(D.cap+.14),TS,INK,f,t0+i*1.3,t1);i+=len(t)
def count(v,u):
    m=re.fullmatch(r"(\d+) ?h ?(\d+)",v)
    if m:q=round((int(m[1])*60+int(m[2]))*u);return f"{q//60} h {q%60:02d}"
    return re.sub(r"\d+(\.\d+)?",lambda m:(f"{float(m[0])*u:.{len(m[1])-1}f}" if m[1] else str(round(int(m[0])*u))),v)
def frame(f):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);x=cairo.Context(s);x.scale(K,K);bg=BG
    if 60<=f<75 or 390<=f<450:bg=AC
    elif 75<=f<90 or 105<=f<120 or 300<=f<390:bg=INK
    x.set_source_rgb(*rgb(bg));x.paint()
    if f<60:
        t=F_.get("kicker","Introducing");t=t if "i" in t else t+".";sz=min(BW*PX(.74,.82)/D.w(t),PX(420,320));px=(BW-D.w(t)*sz)/2;b=BH/2+sz*.33;text(x,t,px,b,sz,INK,f,4,None,D,1.4,18);ch="i" if "i" in t else ".";i=t.rindex(ch) if ch=="." else t.index(ch)
        cs=D.con(ch);d=int(np.argmax([np.mean([p[1] for o,a in q for p in a]) for q in cs]));V=np.array([p for o,a in cs[d] for p in a],float);cx,cy=(V.min(0)+V.max(0))/2*sz/D.u;y=(1-eo((f-4-i*1.4)/18,5))*sz*1.25;g=1+260*ei((f-41)/18,4);pop=1+.35*math.exp(-.3*(f-30))*math.sin((f-30)*.9) if f>=30 else 1
        x.save();x.rectangle(-99,b-sz*.95 if f<41 else -99,BW+200,sz*1.25 if f<41 else BH+200);x.clip();x.translate(px+D.w(t[:i])*sz+cx,b+y-cy);x.scale(g*pop,g*pop);x.translate(-cx,cy);D.draw(x,ch,sz,[d]);x.set_source_rgb(*rgb(AC if f>=30 else INK));x.fill();x.restore()
    if 120<=f<222:title(x,f,128,206)
    a,b=F_["claims"];s2=min((BW-2*MG)/max(D.w(a),D.w(b)),PX(300,260));y2=110+D.cap*s2
    if 214<=f<264:text(x,a,MG,y2,s2,INK,f,215,250,stag=.9,dur=13)
    if 255<=f<300:text(x,b,MG,y2,s2,INK,f,257,None,stag=.7,dur=13)
    if 300<=f<390:
        u=eo((f-302)/58,2.2);(v1,l1),(v2,l2)=F_["facts"];gap=90;sz=min((BW-2*MG-gap)/(D.w(v1)+D.w(v2)),PX(218,170));y=110+D.cap*sz;rx=BW-MG-D.w(v2)*sz;ls=PX(50,48)
        text(x,count(v1,u),MG,y,sz,BG,f,300,None,stag=0,dur=10);text(x,count(v2,u),rx,y,sz,BG,f,303,None,stag=0,dur=10);text(x,l1,MG,y+ls*1.6,ls,BG,f,306,None,A,.5,12);text(x,l2,min(rx,BW-MG-A.w(l2)*ls),y+ls*1.6,ls,BG,f,309,None,A,.5,12)
    if 390<=f<450:
        ws=F_["tagline"];sz=min((BW-2*MG)/max(D.w(w) for w in ws)*PX(.93,1),(BH-2*MG)/(len(ws)*1.06));lh=sz*1.06;y0=(BH-lh*(len(ws)-1)-D.cap*sz)/2+D.cap*sz;an=[-15,19,-11,23,-20,13,-17,21,16,-12,18]
        for i,w in enumerate(ws):
            if f>=390+7.5*i:text(x,w,MG,y0+i*lh,sz,INK,f+4,390+7.5*i,None,stag=0,dur=9,rot=(lambda j:an[j%11]*(1-spr(f-419-j*.4,.75,.3))) if i==len(ws)-1 else None)
        if f>=440:h=BH*eo((f-440)/10,3);x.rectangle(0,BH-h,BW,h);x.set_source_rgb(*rgb(BG));x.fill()
    if f>=450:
        title(x,f,464);a,b=F_["footer"];ss=PX(50,54)
        if LS and (A.w(a)+A.w(b))*ss<BW-2*MG-80:text(x,a,MG,1345,ss,INK,f,484,None,A,.4,14);text(x,b,BW-MG-A.w(b)*ss,1345,ss,INK,f,490,None,A,.4,14)
        else:text(x,a,MG,BH-160,ss,INK,f,484,None,A,.4,14);text(x,b,MG,BH-92,ss,INK,f,490,None,A,.4,14)
    s.flush();im=np.frombuffer(s.get_data(),np.uint8).reshape(H,s.get_stride()//4,4)[:,:W,:3];r=obj(f)
    if r is None:return im.copy()
    o,q,gz=r;im=im.astype(np.float32)
    if gz is not None and f>=450:im*=1-shadow(q,gz)[...,None]*np.array([.9,.85,.78],np.float32)
    return np.clip(im*(1-o[...,3:])+o[...,2::-1]*255+.5,0,255).astype(np.uint8)
if __name__=="__main__":
    slug=P_["slug"]
    if sys.argv[2]=="sheet":
        fs=[int(q) for q in sys.argv[3].split(",")];I=[cv2.resize(frame(f),None,fx=PX(480,330)/W,fy=PX(480,330)/W,interpolation=cv2.INTER_AREA) for f in fs];n=PX(4,6)
        while len(I)%n:I.append(I[0]*0)
        cv2.imwrite(f"{OUT}/board-film-{FM}.png",np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
    elif sys.argv[2]=="cover":cv2.imwrite(f"{OUT}/{slug}-cover-{FM}.png",frame(569))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=f"{TMP}/{FM}_{a:03d}.mp4";t=o[:-4]+".part.mp4"
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-threads","1","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",t],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close()
        if p.wait():sys.exit(1)
        os.replace(t,o)
````

### scripts/film.sh

````bash
#!/usr/bin/env bash
set -e
S="$(cd "$(dirname "$0")" && pwd)"; SLUG=$(python3 -c "import json;print(json.load(open('project.json'))['slug'])"); T=out/tmp
CPU=$(nproc 2>/dev/null || sysctl -n hw.ncpu); export S
python3 "$S/film.py" 4x3 sheet 0 .2
for f in 4x3 3x4; do for r in "0 120" "120 210" "210 300" "300 390" "390 480" "480 570"; do echo "$f $r"; done; done | xargs -P "$CPU" -L 1 sh -c 'python3 "$S/film.py" $0 $1 $2 1 && echo "done $0 $1"'
for f in 4x3 3x4; do for a in 000 120 210 300 390 480; do echo "file ${f}_$a.mp4"; done > $T/$f.txt
 if [ -n "$1" ]; then ffmpeg -v error -y -f concat -i $T/$f.txt -i "$1" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5,afade=t=out:st=18.2:d=0.8" -ar 48000 -c:a aac -b:a 192k -t 19 -movflags +faststart out/$SLUG-film-$f.mp4
 else ffmpeg -v error -y -f concat -i $T/$f.txt -c copy -movflags +faststart out/$SLUG-film-$f.mp4; fi; python3 "$S/film.py" $f cover - 1; done
ls -l out/$SLUG-film-*.mp4
````

### scripts/raster.c

````c
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V v(float a,float b,float c){V r={a,b,c};return r;}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}static inline V nrm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-20f));}
typedef struct{float lo[3],hi[3];int l,r,s,n;}Nd;static Nd*nd;static int nn;static int*ix;static const float*BT;static int ax;
static int cmp(const void*a,const void*b){const float*p=BT+9**(int*)a+ax,*q=BT+9**(int*)b+ax;float x=p[0]+p[3]+p[6],y=q[0]+q[3]+q[6];return x<y?-1:x>y;}
static int build(int s,int n){int i=nn++;Nd q;for(int k=0;k<3;k++){q.lo[k]=1e9;q.hi[k]=-1e9;for(int j=s;j<s+n;j++)for(int h=0;h<3;h++){float f=BT[9*ix[j]+3*h+k];if(f<q.lo[k])q.lo[k]=f;if(f>q.hi[k])q.hi[k]=f;}}
 q.s=s;q.n=n;q.l=q.r=-1;if(n>4){ax=0;for(int k=1;k<3;k++)if(q.hi[k]-q.lo[k]>q.hi[ax]-q.lo[ax])ax=k;qsort(ix+s,n,4,cmp);q.l=build(s,n/2);q.r=build(s+n/2,n-n/2);}nd[i]=q;return i;}
static int occ(V o,V d){int st[64],sp=0;st[sp++]=0;float O[3]={o.x,o.y,o.z},I[3]={1/(d.x+1e-9f),1/(d.y+1e-9f),1/(d.z+1e-9f)};
 while(sp){Nd*q=nd+st[--sp];float a=0,z=60;for(int k=0;k<3;k++){float p=(q->lo[k]-O[k])*I[k],r=(q->hi[k]-O[k])*I[k];if(p>r){float w=p;p=r;r=w;}if(p>a)a=p;if(r<z)z=r;}if(a>z+1e-3f)continue;if(q->l>=0){st[sp++]=q->l;st[sp++]=q->r;continue;}
 for(int j=q->s;j<q->s+q->n;j++){const float*g=BT+9*ix[j];V a=v(g[0],g[1],g[2]),e1=sub(v(g[3],g[4],g[5]),a),e2=sub(v(g[6],g[7],g[8]),a);V p=cr(d,e2);float D=dot(e1,p);if(fabsf(D)<1e-9f)continue;D=1/D;V s=sub(o,a);float u=dot(s,p)*D;if(u<0||u>1)continue;V w=cr(s,e1);float y=dot(d,w)*D;if(y<0||u+y>1)continue;float t=dot(e2,w)*D;if(t>.02f&&t<60)return 1;}}return 0;}
void bake(const float*T,int n,const float*P,const float*N,int m,int k,float*out){BT=T;nn=0;nd=malloc(sizeof(Nd)*(2*n+9));ix=malloc(4*n);for(int i=0;i<n;i++)ix[i]=i;build(0,n);
 for(int i=0;i<m;i++){V o=v(P[3*i],P[3*i+1],P[3*i+2]),nn=v(N[3*i],N[3*i+1],N[3*i+2]);o=add(o,mul(nn,.03f));V u=nrm(fabsf(nn.x)>.5f?cr(nn,v(0,1,0)):cr(nn,v(1,0,0))),w=cr(nn,u);int h=0;
  for(int s=0;s<k;s++){float r=(s+.5f)/k,a=2.399963f*s,q=sqrtf(r);V d=add(add(mul(u,q*cosf(a)),mul(w,q*sinf(a))),mul(nn,sqrtf(1-r)));h+=occ(o,d);}
  out[i]=1-(float)h/k;}}
#define SM 1536
static float sm[SM*SM];static float *zb;static size_t zn;
typedef struct{float eye[3],F[3],X[3],U[3],h,L[3],Lx[3],Ly[3],R[3];float clip,smr;float ink[3];}Cam;
static V A(const float*f){return v(f[0],f[1],f[2]);}
void render(const float*P,const float*N,const float*C,const float*ao,int n,const Cam*c,int W,int H,float*rgba){
 V L=A(c->L),Lx=A(c->Lx),Ly=A(c->Ly),E=A(c->eye),F=A(c->F),X=A(c->X),U=A(c->U),R=A(c->R);float ms=SM/(2*c->smr);
 for(int i=0;i<SM*SM;i++)sm[i]=-1e9;
 for(int j=0;j<n;j++){float x[3],y[3],z[3];for(int k=0;k<3;k++){V p=A(P+9*j+3*k);x[k]=dot(p,Lx)*ms+SM/2;y[k]=dot(p,Ly)*ms+SM/2;z[k]=dot(p,L);}
  float D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(D)<1e-6f)continue;D=1/D;
  int x0=fmaxf(0,floorf(fminf(x[0],fminf(x[1],x[2])))),x1=fminf(SM-1,ceilf(fmaxf(x[0],fmaxf(x[1],x[2])))),y0=fmaxf(0,floorf(fminf(y[0],fminf(y[1],y[2])))),y1=fminf(SM-1,ceilf(fmaxf(y[0],fmaxf(y[1],y[2]))));
  for(int a=y0;a<=y1;a++)for(int b=x0;b<=x1;b++){float px=b+.5f,py=a+.5f,u=((px-x[0])*(y[2]-y[0])-(x[2]-x[0])*(py-y[0]))*D,w=((x[1]-x[0])*(py-y[0])-(px-x[0])*(y[1]-y[0]))*D;if(u<0||w<0||u+w>1)continue;float d=z[0]+u*(z[1]-z[0])+w*(z[2]-z[0]);if(d>sm[a*SM+b]){ if(c->clip<1e8f){V q=add(A(P+9*j),add(mul(sub(A(P+9*j+3),A(P+9*j)),u),mul(sub(A(P+9*j+6),A(P+9*j)),w)));if(q.z>c->clip)continue;}sm[a*SM+b]=d;}}}
 if(zn<(size_t)W*H){free(zb);zn=(size_t)W*H;zb=malloc(zn*4);}for(int i=0;i<W*H;i++)zb[i]=0;
 int*id=malloc(4*(size_t)W*H);memset(id,255,4*(size_t)W*H);float s=H/(2*c->h);
 for(int pass=0;pass<1;pass++)for(int j=0;j<n;j++){float x[3],y[3],z[3];int bad=0;for(int k=0;k<3;k++){V p=sub(A(P+9*j+3*k),E);float d=dot(p,F);if(d<1)bad=1;z[k]=1/d;x[k]=W*.5f+dot(p,X)*z[k]*s;y[k]=H*.5f-dot(p,U)*z[k]*s;}if(bad)continue;
  float D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(D)<1e-6f)continue;D=1/D;
  int x0=fmaxf(0,floorf(fminf(x[0],fminf(x[1],x[2])))),x1=fminf(W-1,ceilf(fmaxf(x[0],fmaxf(x[1],x[2])))),y0=fmaxf(0,floorf(fminf(y[0],fminf(y[1],y[2])))),y1=fminf(H-1,ceilf(fmaxf(y[0],fmaxf(y[1],y[2]))));
  for(int a=y0;a<=y1;a++)for(int b=x0;b<=x1;b++){float px=b+.5f,py=a+.5f,u=((px-x[0])*(y[2]-y[0])-(x[2]-x[0])*(py-y[0]))*D,w=((x[1]-x[0])*(py-y[0])-(px-x[0])*(y[1]-y[0]))*D;if(u<0||w<0||u+w>1)continue;float d=z[0]+u*(z[1]-z[0])+w*(z[2]-z[0]);int i=a*W+b;if(d<=zb[i])continue;
   if(c->clip<1e8f){V q=add(E,mul(add(F,add(mul(X,(px-W*.5f)/s),mul(U,(H*.5f-py)/s))),1/d));if(q.z>c->clip)continue;}
   zb[i]=d;id[i]=j;}}
 static const float tx[12]={-.33,.44,-.7,.95,-.1,.18,-.85,.62,-.42,.75,-.2,.3},ty[12]={-.4,-.77,.02,.1,.9,-.2,-.5,.7,.75,-.3,-.95,.4};
 float sr=1.1f*ms;
 for(int a=0;a<H;a++)for(int b=0;b<W;b++){int i=a*W+b,j=id[i];float*o=rgba+4*i;if(j<0){o[0]=o[1]=o[2]=o[3]=0;continue;}
  V dir=add(F,add(mul(X,(b+.5f-W*.5f)/s),mul(U,(H*.5f-a-.5f)/s))),q=add(E,mul(dir,1/zb[i]));V n_=A(N+3*j),al=A(C+3*j);V vd=nrm(mul(dir,-1));
  if(dot(n_,vd)<0){ if(c->clip<1e8f){o[0]=c->ink[0];o[1]=c->ink[1];o[2]=c->ink[2];o[3]=1;continue;} n_=mul(n_,-1);}
  V p0=A(P+9*j),e1=sub(A(P+9*j+3),p0),e2=sub(A(P+9*j+6),p0),r=sub(q,p0);float d11=dot(e1,e1),d12=dot(e1,e2),d22=dot(e2,e2),r1=dot(r,e1),r2=dot(r,e2),de=d11*d22-d12*d12+1e-20f;float u=(d22*r1-d12*r2)/de,w=(d11*r2-d12*r1)/de;
  float o_=ao[3*j]*(1-u-w)+ao[3*j+1]*u+ao[3*j+2]*w;if(o_<0)o_=0;if(o_>1)o_=1;
  float nl=dot(n_,L),sh=0;if(nl>0){V qq=add(q,mul(n_,.35f));float sx=dot(qq,Lx)*ms+SM/2,sy=dot(qq,Ly)*ms+SM/2,sz=dot(qq,L)+.15f;for(int k=0;k<12;k++){int ix=sx+tx[k]*sr,iy=sy+ty[k]*sr;if(ix<0||iy<0||ix>=SM||iy>=SM||sm[iy*SM+ix]<=sz)sh+=1/12.f;}}else nl=0;
  float amb=o_*(.62f+.3f*n_.z+.16f*dot(n_,vd))+.10f*(1-o_);
  float rim=dot(n_,R);if(rim<0)rim=0;rim*=o_*.35f;
  V hv=nrm(add(L,vd));float hs=dot(n_,hv);hs=hs>0?powf(hs,38)*.10f*sh:0;float fr=1-dot(n_,vd);fr=fr*fr*fr*.05f*o_;
  float li=amb+nl*sh*.82f+rim;float col[3]={al.x*li+hs+fr,al.y*li+hs+fr,al.z*li+hs+fr};
  for(int k=0;k<3;k++){float z=col[k];z=z/(1+z*.12f);if(z>1)z=1;o[k]=powf(z,1/2.2f);}o[3]=1;}
 free(id);}
void down(const float*in,int W,int H,int S,float*acc,float wt){float k=wt/(S*S);for(int y=0;y<H*S;y++)for(int x=0;x<W*S;x++){const float*p=in+4*(y*(size_t)W*S+x);if(p[3]>0){float*q=acc+4*((y/S)*(size_t)W+x/S);for(int c=0;c<4;c++)q[c]+=p[c]*k;}}}
````
