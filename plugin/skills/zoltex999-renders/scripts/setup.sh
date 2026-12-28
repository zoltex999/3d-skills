#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
stop(){ echo "$1"; exit 1; }
command -v python3 >/dev/null || stop "NO_PYTHON: install Python 3.13."
python3 -c "import sys;sys.exit(sys.version_info<(3,11))" || stop "OLD_PYTHON: these skills need Python 3.13. Create a virtual environment with it (python3.13 -m venv ~/.venvs/3d), activate it, then run this again."
PIP="python3 -m pip install -q"
[ "$(python3 -c "import sys;print(sys.prefix!=sys.base_prefix)")" = True ] || { python3 -m pip install --help 2>/dev/null | grep -q break-system-packages && PIP="$PIP --break-system-packages"; }
$PIP numpy opencv-python-headless trimesh networkx lxml scipy build123d
python3 -c "import bpy" 2>/dev/null || $PIP bpy || stop "NO_BPY: no Blender module for this Python or this computer. It needs Python 3.13 on Windows, Linux x86_64 or a Mac with Apple Silicon and macOS 13 or later."
python3 -c "import bpy" || stop "BPY_BROKEN: Blender is installed but does not start. On Linux, a system library is usually missing: the line above names it."
echo READY
