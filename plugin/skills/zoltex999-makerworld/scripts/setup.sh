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
