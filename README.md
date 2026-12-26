# dera8.github.io

Personal site of Debora Russo. Static, no framework: GitHub Pages serves this folder as it is.

- `index.html` is generated. Edit `tools/template.html` (text) or `tools/build.py` (papers, materials, visitor counter), then run `python tools/build.py`. Needs `fonttools` and `brotli`.
- To add a project, copy one `<article class="flyer ...">` in `tools/template.html`. The grid makes room for it.
- `tools/city.py` draws the panorama and `tools/art.py` the flyers. `tools/doodle.py` holds the pen: one pattern per UR-MAT material class.
- `tools/synth.py` draws the SynthCity flyer: one street in Genoa on a normal day and in the three simulated scenarios.
- `tools/urmat.py` models the Louvre courtyard in 3D and draws the UR-MAT flyer from it: colour, labels, depth and points come from the same geometry.

LiDAR reflectance (dry, 903.9 nm) comes from `data/properties/lidar_reflectance_903nm.json` in [TraceMat](https://github.com/dera8/TraceMat); permittivity from ITU-R P.2040-4, Table 3, at 3.5 GHz.

Fonts: Mattone (Bold, Black) for titles and Apfel Grotezk (Regular, Fett) for text, by [Collletttivo](https://www.collletttivo.it/), SIL Open Font License (text in `assets/fonts`).
