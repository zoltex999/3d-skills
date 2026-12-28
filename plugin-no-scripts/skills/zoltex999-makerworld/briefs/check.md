# Brief: the check tool

Write a Python tool that tests the parts in `project.json` and prepares the print files. Save it in `tools/` inside the work folder. Use trimesh, numpy and manifold3d.

## Tests

Turn each part so that its `up` points to +z, and stand it on the bed. Print one line per test. End with `PASS`, or with the number of problems.

| Test | Passes when |
|---|---|
| Closed mesh | watertight, consistent winding, positive volume. Print the volume |
| One body | the part is a single body |
| Bed | the part fits `bed` in all three directions |
| Contact | the faces that touch the bed cover at least 30 mm2 and at least 2 % of the footprint |
| Thin walls | sample 700 points on the surface, shoot a ray inwards from each, take the 2nd percentile of the lengths. At least 0.8 mm |
| Collisions | for every pair of parts, as assembled, the intersection volume is under 0.5 mm3 |

Also print, for information, the area of the faces that hang at more than 45 degrees, not counting the ones on the bed. It is not a failure: a short bridge is fine.

## Files

- `out/print/<part>.stl`, in print orientation, standing on z = 0
- `out/print/<slug>-plate-<n>.3mf`, the parts packed on as few plates as possible, 6 mm apart
- `out/<slug>.glb`, the assembled object in metres, y up, each part with its colour, converted to linear

## Done when

It fails on a part that you break on purpose, for example two parts pushed into each other, and prints `PASS` on the real model.
