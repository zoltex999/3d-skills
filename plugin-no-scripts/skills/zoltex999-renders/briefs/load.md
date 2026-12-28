# Brief: the load tool

Write a Python tool that reads one or more 3D files and prepares them for the render tool. Save it in `tools/` inside the work folder. It never changes the original file.

## Result

One STL per part in `parts/`, and `project.json` in the format given in the skill. It prints, for each part: size, number of triangles, number of separate bodies, and colour. Then the size of the whole, and notes about anything doubtful.

The whole object is centred on x and y and stands on z = 0, in millimetres, z up.

## Options

- turn the whole object by three angles around x, y and z
- scale it: 25.4 for inches, 10 for centimetres, 1000 for metres
- split one mesh into its separate bodies, ignoring crumbs of 8 triangles or fewer
- give a colour to parts that have none, default #8E9499

## Formats

| Format | What to watch |
|---|---|
| STL | no unit and no colour. Assume millimetres |
| OBJ, PLY | read with trimesh. Take the material colour if there is one |
| GLB, GLTF | metres and y up: multiply by 1000 and turn 90 degrees around x. Colours are linear, so convert them to sRGB |
| STEP | read with build123d, one part per solid. Tessellate at 0.03 mm and 0.2 rad |
| 3MF | see below |

## 3MF

It is a zip of XML files. Read it directly, because general libraries lose the colours.

- Follow the build items, then the components, multiplying the transforms on the way. A component can point to another model file in the zip through a `path` attribute.
- Respect the unit of each model file.
- Skip items marked not printable, and objects whose type is not "model".
- Standard colours come from `basematerials` and `colorgroup`.
- Bambu Studio and OrcaSlicer add two files. `Metadata/project_settings.config` is JSON, with `filament_colour` and `layer_height`. `Metadata/model_settings.config` is XML. It gives each object and part a name, an extruder number, which starts at 1 and points into the filament colours, and a `subtype`. Keep only the subtype `normal_part`: the others are modifiers and supports.
- Triangles with `paint_color` are painted by hand. Do not read the paint. Give the part one colour and add a note.

## Notes to print

- several parts: they are probably placed as on the print bed, so check the assembly
- largest side under 5 mm or over 1500 mm: the unit is probably wrong

## Done when

The printed size matches what the person or their slicer says, and a first render shows every part once, in the right colour.
