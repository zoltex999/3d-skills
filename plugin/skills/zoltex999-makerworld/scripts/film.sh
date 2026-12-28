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
