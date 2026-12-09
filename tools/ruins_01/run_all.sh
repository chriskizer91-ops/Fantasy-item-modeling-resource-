#!/bin/sh
# Rebuild the old stone house (about 40 seconds), the manifest, the proof sheet and the phone viewer,
# then walk through the viewer at phone size (it must end with WALK CHECK PASSED).
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
M=../../collections/altar-pieces-and-places/models
python3 u3_old_stone_house.py | grep -E "SCULPT|seconds"
python3 make_manifest.py
python3 -I make_sheet.py $M/models-sheet.jpg u3-the-old-stone-house
python3 build_viewer.py $M/ruins-viewer.html
mkdir -p /home/claude/work/ruins01
python3 -I shoot_viewer.py $M/ruins-viewer.html /home/claude/work/ruins01/viewer
