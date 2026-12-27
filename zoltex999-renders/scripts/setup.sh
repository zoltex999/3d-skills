#!/usr/bin/env bash
set -e
PIP="python3 -m pip install -q"
python3 -m pip install -q --help 2>/dev/null | grep -q break-system-packages && PIP="$PIP --break-system-packages"
$PIP numpy opencv-python-headless trimesh networkx lxml scipy build123d
python3 -c "import bpy" 2>/dev/null || $PIP bpy || { echo "NO_BPY: pip has no bpy for this Python. Install a Python version that bpy supports."; exit 1; }
echo READY
