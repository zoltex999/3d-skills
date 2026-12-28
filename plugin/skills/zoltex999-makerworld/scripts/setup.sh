#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
PIP="python3 -m pip install -q"
python3 -m pip install -q --help 2>/dev/null | grep -q break-system-packages && PIP="$PIP --break-system-packages"
$PIP numpy opencv-python-headless cairocffi fonttools brotli pillow trimesh manifold3d networkx lxml scipy build123d
python3 -c "import bpy" 2>/dev/null || $PIP bpy || echo "NO_BPY: pip has no bpy for this Python. Install Blender or a matching Python before the photoreal renders."
command -v ffmpeg >/dev/null || echo "NO_FFMPEG: install ffmpeg before the film."
cc -O3 -march=native -ffast-math -shared -fPIC raster.c -o raster.so -lm
font(){ [ -f "$2.ttf" ] && return; t=$(mktemp -d); (cd "$t" && npm pack -s "@fontsource/$1" >/dev/null && tar xzf ./*.tgz); python3 -c "import sys;from fontTools.ttLib import TTFont;f=TTFont(sys.argv[1]);f.flavor=None;f.save(sys.argv[2])" "$t/package/files/$1-latin-$3-normal.woff2" "$2.ttf"; }
font "${DISPLAY_FONT:-dela-gothic-one}" display "${DISPLAY_WEIGHT:-400}"
font "${TEXT_FONT:-archivo}" text "${TEXT_WEIGHT:-600}"
echo READY
